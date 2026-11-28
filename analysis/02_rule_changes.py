"""Measure the stability of RoDTEP and RoSCTL rules from the rule-change dataset.

Input:  data/rule_changes.csv (one row per verified rule change, 2019-2026)
Output: data/processed/rule_change_measures.csv  (one row per event, with measures)
        data/processed/rule_change_summary.json   (headline figures used in the paper)
        analysis/figures/04_extension_horizon.png
        analysis/figures/05_extension_lead_time.png

Measures (computed only where the needed dates exist):
  notice_days   effective_from minus date_issued. Negative = the rule applied
                retrospectively, before it was issued.
  lead_days     previous_valid_until minus date_issued. How many days before the
                old end date the extension was issued. 0 = on the expiry day;
                negative = after the scheme had already lapsed.
  horizon_months valid_until minus date_issued, in months. How far ahead the
                scheme's life was guaranteed when the change was issued.

Usage: python analysis/02_rule_changes.py
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "rule_changes.csv", dtype=str).fillna("")
for col in ["date_issued", "effective_from", "valid_until", "previous_valid_until"]:
    df[col] = pd.to_datetime(df[col], errors="coerce")

df["notice_days"] = (df["effective_from"] - df["date_issued"]).dt.days
df["lead_days"] = (df["previous_valid_until"] - df["date_issued"]).dt.days
df["horizon_months"] = ((df["valid_until"] - df["date_issued"]).dt.days / 30.44).round(1)

out = ROOT / "data" / "processed"
out.mkdir(parents=True, exist_ok=True)
df.to_csv(out / "rule_change_measures.csv", index=False, date_format="%Y-%m-%d")

# Extensions of the scheme as a whole: these are the events that set its life span.
ext = df[df["change_type"].str.startswith("extension")
         & df["date_issued"].notna() & df["valid_until"].notna()].copy()
main = ext[~ext["applies_to"].str.startswith("AA holders")]   # whole-scheme extensions
# Count each decision once: drop a Cabinet approval when a notification with the same end date exists.
notified = set(zip(main.loc[main["change_type"] == "extension", "scheme"],
                   main.loc[main["change_type"] == "extension", "valid_until"]))
main = main[~((main["change_type"] == "extension (approval)")
              & pd.Series([(a, b) in notified for a, b in zip(main["scheme"], main["valid_until"])], index=main.index))]

def rows(frame):
    return [{"event_id": r.event_id, "scheme": r.scheme, "issued": r.date_issued.date().isoformat(),
             "valid_until": r.valid_until.date().isoformat(), "horizon_months": r.horizon_months,
             "lead_days": None if pd.isna(r.lead_days) else int(r.lead_days)}
            for r in frame.itertuples()]

retro = df[df["notice_days"] < 0]
summary = {
    "events_total": int(len(df)),
    "events_by_scheme": df["scheme"].value_counts().to_dict(),
    "events_2026": int((df["date_issued"].dt.year == 2026).sum()),
    "whole_scheme_extensions": rows(main.sort_values("date_issued")),
    "retrospective_events": [{"event_id": r.event_id, "scheme": r.scheme,
                              "issued": r.date_issued.date().isoformat(),
                              "applied_from": r.effective_from.date().isoformat(),
                              "days_retrospective": int(-r.notice_days)} for r in retro.itertuples()],
    "extensions_issued_on_or_after_expiry": [r.event_id for r in main.itertuples()
                                             if not pd.isna(r.lead_days) and r.lead_days <= 0],
}
(out / "rule_change_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

# ---------- charts ----------
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
COLOURS = {"RoDTEP": "#257de0", "RoSCTL": "#f47230"}   # validated categorical slots 1-2
plt.rcParams.update({"figure.facecolor": "white", "axes.facecolor": "white", "axes.edgecolor": GRID,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.grid": True, "grid.color": GRID, "axes.spines.top": False,
                     "axes.spines.right": False, "font.size": 10})
SOURCE = "Source: author's dataset of official notifications and releases (data/rule_changes.csv)."

fig, ax = plt.subplots(figsize=(8.5, 4.4))
for scheme, g in main.sort_values("date_issued").groupby("scheme"):
    ax.plot(g["date_issued"], g["horizon_months"], color=COLOURS[scheme], lw=2, marker="o", ms=6,
            label=scheme)
    last = g.iloc[-1]
    ax.annotate(f"{scheme}: {last.horizon_months:g} months", (last.date_issued, last.horizon_months),
                xytext=(8, 0), textcoords="offset points", va="center", fontsize=9, color=INK)
ax.set_ylim(0, max(main["horizon_months"].max() * 1.15, 6))
ax.set_ylabel("Months of scheme life guaranteed at issue")
ax.set_title("How far ahead each extension guaranteed the scheme, 2021–2026",
             loc="left", fontsize=11)
ax.legend(loc="upper right", frameon=False, fontsize=9)
ax.set_xlim(right=main["date_issued"].max() + pd.Timedelta(days=420))
fig.text(0.01, -0.03, SOURCE, fontsize=8, color=INK2)
fig.tight_layout()
fig.savefig(ROOT / "analysis" / "figures" / "04_extension_horizon.png", dpi=200, bbox_inches="tight")
plt.close(fig)

lead = main.dropna(subset=["lead_days"]).sort_values("date_issued")
fig, ax = plt.subplots(figsize=(8.5, 4.2))
labels = [f"{r.scheme}\n{r.date_issued:%b %Y}" for r in lead.itertuples()]
bars = ax.bar(range(len(lead)), lead["lead_days"], color=[COLOURS[s] for s in lead["scheme"]], width=0.6)
for i, v in enumerate(lead["lead_days"]):
    ax.text(i, max(v, 0) + 3, f"{int(v):+d}" if v < 0 else f"{int(v)}", ha="center", va="bottom",
            fontsize=9, color=INK)
ax.set_axisbelow(True)
ax.set_ylim(min(lead["lead_days"].min() - 5, -5), lead["lead_days"].max() * 1.18)
ax.axhline(0, color=INK2, lw=1)
ax.set_xticks(range(len(lead)), labels, fontsize=8)
ax.grid(axis="x", visible=False)
ax.set_ylabel("Days before the old end date")
ax.set_title("How early each extension was issued (0 = on the expiry day; below 0 = after it)",
             loc="left", fontsize=11)
fig.text(0.01, -0.06, SOURCE, fontsize=8, color=INK2)
fig.tight_layout()
fig.savefig(ROOT / "analysis" / "figures" / "05_extension_lead_time.png", dpi=200, bbox_inches="tight")
plt.close(fig)

print(json.dumps(summary, indent=2))
