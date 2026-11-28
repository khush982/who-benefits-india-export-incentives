"""What RoDTEP is worth to textile exporters, and what the 2026 cut took away.

Inputs
  data/processed/rodtep_appendix4r_textiles.csv  official rates and caps, HS chapters 50-60
                                                 (scripts/extract_rodtep_schedule.py)
  UN Comtrade: India's 2025 exports by HS6, value (US$) and quantity     -> data/raw (cached)
  RBI reference rates, Table 223 of the Handbook of Statistics          -> data/raw (cached)

Method
  1. Rates and caps are set at 8-digit level; trade data are at 6-digit level. For each HS6
     code I take the simple mean of its 8-digit rates (and caps), and report the min-max range.
  2. Notional annual entitlement per HS6 = rate x FOB value (in rupees), limited by the value
     cap x quantity where the cap's unit can be matched to the Comtrade quantity
     (kg caps: net weight; m2 caps: quantity reported in m2). Where it cannot be matched the
     cap is not applied, so the estimate is an upper bound for those lines.
  3. Notification 60/2025-26 restricted rates AND caps to 50%, which halves each line's
     entitlement. It applied to exports from 23 Feb 2026 until rates were restored from
     23 Mar 2026 (Notification 66/2025-26 and corrigendum): 28 days. The estimate of the
     reduction assumes 2025 export flows and spreads them evenly over the year.
  4. Rupee values use the mean RBI reference rate over 23 Feb - 22 Mar 2026.

This is a notional estimate of entitlement, not of benefits actually claimed or paid.

Outputs
  data/processed/rodtep_textile_entitlement_hs6.csv
  data/processed/rodtep_textile_summary.json
  analysis/figures/06_rodtep_effective_rate_by_chapter.png
"""
import json
import re
import time
import urllib.parse
import urllib.request
from datetime import date, datetime
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, PROC, FIG = ROOT / "data" / "raw", ROOT / "data" / "processed", ROOT / "analysis" / "figures"
CUT_START, CUT_END = date(2026, 2, 23), date(2026, 3, 22)          # inclusive
CUT_DAYS = (CUT_END - CUT_START).days + 1


def get(url, path, binary=False):
    if not path.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=120).read()
        path.write_bytes(data)
    return path.read_bytes() if binary else path.read_text(encoding="utf-8", errors="ignore")


# ---- 1. rates and caps, aggregated to HS6 ---------------------------------------------
lines = pd.read_csv(PROC / "rodtep_appendix4r_textiles.csv", dtype={"hs8": str, "hs6": str, "chapter": str})
hs6 = (lines.groupby("hs6")
       .agg(chapter=("chapter", "first"), n_lines=("hs8", "size"),
            rate_mean=("rate_pct_fob", "mean"), rate_min=("rate_pct_fob", "min"), rate_max=("rate_pct_fob", "max"),
            cap_mean=("cap_rs_per_uqc", "mean"), share_lines_capped=("cap_rs_per_uqc", lambda s: s.notna().mean()),
            cap_unit=("uqc", lambda s: s[lines.loc[s.index, "cap_rs_per_uqc"].notna()].mode().iat[0]
                      if lines.loc[s.index, "cap_rs_per_uqc"].notna().any() else ""))
       .reset_index())

# ---- 2. UN Comtrade 2025 exports by HS6 -----------------------------------------------
cache = RAW / "comtrade_india_textiles_hs6_X_2025.json"
if not cache.exists():
    rows = []
    codes = hs6["hs6"].tolist()
    for i in range(0, len(codes), 60):
        q = urllib.parse.urlencode(dict(reporterCode=699, partnerCode=0, partner2Code=0, period=2025,
                                        cmdCode=",".join(codes[i:i + 60]), flowCode="X",
                                        customsCode="C00", motCode=0))
        js = json.loads(get("https://comtradeapi.un.org/public/v1/preview/C/A/HS?" + q,
                            RAW / f"_tmp_comtrade_{i}.json"))
        rows += js.get("data") or []
        (RAW / f"_tmp_comtrade_{i}.json").unlink()
        time.sleep(1.5)
    cache.write_text(json.dumps(rows), encoding="utf-8")
trade = pd.DataFrame(json.loads(cache.read_text(encoding="utf-8")))
trade = trade.rename(columns={"cmdCode": "hs6", "primaryValue": "value_usd", "netWgt": "net_kg"})
trade["qty_m2"] = trade["qty"].where(trade["qtyUnitCode"] == 2)
trade = trade[["hs6", "value_usd", "net_kg", "qty_m2"]]

# ---- 3. RBI reference rate over the cut period ----------------------------------------
html = get("https://rbi.org.in/scripts/PublicationsView.aspx?id=24048", RAW / "rbi_handbook_table223.html")
pairs = re.findall(r"(\d{2}-[A-Za-z]{3}-\d{2})\s*</td>\s*<td[^>]*>\s*([\d.]+)", html)
fx = {datetime.strptime(d, "%d-%b-%y").date(): float(v) for d, v in pairs}
cut_fx = [v for d, v in fx.items() if CUT_START <= d <= CUT_END]
assert len(cut_fx) >= 15, "Too few RBI reference rates found for the cut period."
usd_inr = sum(cut_fx) / len(cut_fx)

# ---- 4. entitlement --------------------------------------------------------------------
df = hs6.merge(trade, on="hs6", how="left")
df["value_inr"] = df["value_usd"] * usd_inr
df["uncapped_inr"] = df["rate_mean"] / 100 * df["value_inr"]
qty_for_cap = df["net_kg"].where(df["cap_unit"].str.lower() == "kg").fillna(
    df["qty_m2"].where(df["cap_unit"].str.lower() == "m2"))
df["cap_total_inr"] = df["cap_mean"] * qty_for_cap
df["cap_applied"] = df["cap_total_inr"].notna()
df["entitlement_inr"] = df[["uncapped_inr", "cap_total_inr"]].min(axis=1, skipna=True)
df["cap_unmatched"] = (df["share_lines_capped"] > 0) & ~df["cap_applied"]
df.to_csv(PROC / "rodtep_textile_entitlement_hs6.csv", index=False)

traded = df[df["value_usd"].notna()]
crore = 1e7
E = traded["entitlement_inr"].sum()
V = traded["value_inr"].sum()
by_ch = (traded.groupby("chapter")
         .agg(value_inr=("value_inr", "sum"), entitlement_inr=("entitlement_inr", "sum"))
         .assign(effective_rate_pct=lambda t: 100 * t.entitlement_inr / t.value_inr))
summary = {
    "schedule": "Appendix 4R w.e.f. 10.10.2024 (Notification 32/2024-25)",
    "tariff_lines_ch50_60": int(len(lines)),
    "lines_with_value_cap": int(lines["cap_rs_per_uqc"].notna().sum()),
    "rate_pct_median_line": float(lines["rate_pct_fob"].median()),
    "rate_pct_range_lines": [float(lines["rate_pct_fob"].min()), float(lines["rate_pct_fob"].max())],
    "hs6_codes": int(len(df)), "hs6_codes_with_2025_exports": int(len(traded)),
    "exports_2025_usd_bn": round(traded["value_usd"].sum() / 1e9, 2),
    "usd_inr_mean_cut_period": round(usd_inr, 4), "rbi_rates_used": len(cut_fx),
    "annual_entitlement_inr_crore": round(E / crore, 0),
    "effective_rate_pct": round(100 * E / V, 2),
    "share_of_export_value_where_cap_could_not_be_applied_pct":
        round(100 * traded.loc[traded["cap_unmatched"], "value_inr"].sum() / V, 1),
    "cut_days": CUT_DAYS,
    "reduction_during_cut_inr_crore": round(0.5 * E * CUT_DAYS / 365 / crore, 0),
    "effective_rate_by_chapter_pct": by_ch["effective_rate_pct"].round(2).to_dict(),
}
(PROC / "rodtep_textile_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

# ---- 5. chart --------------------------------------------------------------------------
NAMES = {"50": "Silk", "51": "Wool", "52": "Cotton", "53": "Other veg. fibres", "54": "MMF filaments",
         "55": "MMF staple fibres", "56": "Wadding, nonwovens", "57": "Carpets", "58": "Special fabrics",
         "59": "Coated fabrics", "60": "Knitted fabrics"}
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "axes.edgecolor": GRID,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
                     "grid.color": GRID, "axes.spines.top": False, "axes.spines.right": False, "font.size": 10})
plot = by_ch.sort_values("effective_rate_pct")
fig, ax = plt.subplots(figsize=(8, 4.8))
ax.barh([f"{c}  {NAMES.get(c, '')}" for c in plot.index], plot["effective_rate_pct"], color="#257de0", height=0.65)
for y, v in enumerate(plot["effective_rate_pct"]):
    ax.text(v, y, f" {v:.2f}%", va="center", fontsize=9, color=INK)
ax.set_axisbelow(True); ax.grid(axis="y", visible=False)
ax.set_xlabel("Notional RoDTEP entitlement as % of 2025 export value")
ax.set_title("RoDTEP is worth about 1–3% of export value for textiles (chapters 50–60)", loc="left", fontsize=11)
fig.text(0.01, -0.03, "Source: author's calculation from DGFT Appendix 4R (w.e.f. 10.10.2024), UN Comtrade 2025 "
         "and RBI reference rates. Upper bound where caps could not be applied.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(FIG / "06_rodtep_effective_rate_by_chapter.png", dpi=200, bbox_inches="tight")
plt.close(fig)

print(json.dumps(summary, indent=2))
