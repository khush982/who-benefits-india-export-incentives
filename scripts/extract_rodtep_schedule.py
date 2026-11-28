"""Extract the official RoDTEP rate schedule (Appendix 4R, DTA exports) into a table.

Source: DGFT, "Appendix 4R - RoDTEP Schedule for DTA Exports w.e.f. 10.10.2024",
notified vide Notification No. 32/2024-25 (30.09.2024). The DGFT RoDTEP page still
lists this as the full schedule; later changes (May 2025, May 2026) re-coded tariff
items in other chapters only and did not touch textile chapters 50-60.

Output: data/processed/rodtep_appendix4r_all.csv       (every tariff line)
        data/processed/rodtep_appendix4r_textiles.csv  (HS chapters 50-60)

Requires the poppler `pdftotext` tool.
Usage: python scripts/extract_rodtep_schedule.py
"""
import csv
import re
import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
URL = "https://content.dgft.gov.in/Website/Appendix+4R+wef+10th+October+2024.pdf"
RAW = ROOT / "data" / "raw" / "rodtep_appendix4r_wef_2024-10-10.pdf"
OUT = ROOT / "data" / "processed"

if not RAW.exists():
    RAW.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    RAW.write_bytes(urllib.request.urlopen(req, timeout=180).read())

text = subprocess.run(["pdftotext", "-layout", str(RAW), "-"], capture_output=True,
                      text=True, check=True).stdout.split("\n")

START = re.compile(r"^\s*(\d{1,5})\s+(\d{8})\s+(.*)$")
RATE_ANY = re.compile(r"(\d+(?:\.\d+)?)\s*%")
RATE_COL = 78   # the rate column starts around character 80; percentages further left are in descriptions


class _Rate:
    """Find a percentage only in the rate column, ignoring percentages inside descriptions."""
    @staticmethod
    def search(line):
        for m in RATE_ANY.finditer(line):
            if m.start() >= RATE_COL:
                return m
        return None


RATE = _Rate()
UQC = re.compile(r"^(kg|m2|u|l|m|1000 u|pa|cm3|g|t|kwh|m3|2u|12u|c/k|ct)$", re.I)

records, cur = [], None
for line in text:
    m = START.match(line)
    if m:
        if cur:
            records.append(cur)
        cur = {"entry": int(m.group(1)), "hs8": m.group(2), "lines": [line]}
    elif cur is not None and line.strip() and not line.lstrip().startswith("Appendix 4R"):
        cur["lines"].append(line)
if cur:
    records.append(cur)

rows = []
for r in records:
    rate = cap = uqc = fixed = None
    rate_col = None
    for line in r["lines"]:
        fx = re.search(r"Rs\.?\s*(\d+(?:\.\d+)?)", line)
        if fx and not RATE.search(line) and not re.search(r"\bNIL\b", line):
            fixed, rate_col = float(fx.group(1)), fx.start()   # fixed rupee amount per unit
            break
        m = RATE.search(line)
        nil = re.search(r"\bNIL\b", line)
        if nil and not m:          # rate printed as "NIL" in the schedule = 0%
            rate, rate_col = 0.0, nil.start()
            break
        if m:
            rate, rate_col = float(m.group(1)), m.start()
            tail = line[m.end():].strip()
            c = re.match(r"^(\d+(?:\.\d+)?)\b", tail)
            if c:
                cap = float(c.group(1))
            break
    if cap is None:   # cap printed on its own line, far right
        for line in r["lines"]:
            c = re.match(r"^\s{90,}(\d+(?:\.\d+)?)\s*$", line.rstrip())
            if c:
                cap = float(c.group(1))
                break
    if rate_col is not None:  # unit of quantity sits in the column just left of the rate
        for line in r["lines"]:
            window = line[max(0, rate_col - 22):rate_col].strip()
            tok = window.split()[-1] if window.split() else ""
            if UQC.match(tok):
                uqc = tok
                break
    first = re.sub(r"^\s*\d+\s+\d{8}\s+", "", r["lines"][0]).strip()
    rows.append({"entry": r["entry"], "hs8": r["hs8"], "hs6": r["hs8"][:6], "chapter": r["hs8"][:2],
                 "description": re.split(r"\s{3,}", first)[0], "uqc": uqc or "",
                 "rate_pct_fob": rate, "cap_rs_per_uqc": cap, "fixed_rs_per_uqc": fixed})

# Integrity checks: entries numbered 1..N without gaps, no duplicate tariff items, every line has a rate.
entries = [r["entry"] for r in rows]
assert entries == list(range(1, len(rows) + 1)), "Entry numbers are not continuous: parsing missed rows."
assert len({r["hs8"] for r in rows}) == len(rows), "Duplicate tariff items."
assert all(r["rate_pct_fob"] is not None or r["fixed_rs_per_uqc"] is not None for r in rows), "Some lines have no rate."

OUT.mkdir(parents=True, exist_ok=True)
fields = list(rows[0].keys())
for name, subset in [("rodtep_appendix4r_all.csv", rows),
                     ("rodtep_appendix4r_textiles.csv", [r for r in rows if 50 <= int(r["chapter"]) <= 60])]:
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(subset)
textiles = [r for r in rows if 50 <= int(r["chapter"]) <= 60]
print(f"{len(rows)} tariff lines; {len(textiles)} in HS chapters 50-60; "
      f"{sum(1 for r in textiles if r['cap_rs_per_uqc'] is not None)} textile lines carry a value cap; "
      f"lines in chapters 61-63 (RoSCTL): {sum(1 for r in rows if 61 <= int(r['chapter']) <= 63)}")
