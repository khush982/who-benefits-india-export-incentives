"""Summarise the author's hand-check of every claim against its source.

Reads data/author_verification.csv (filled in by the author) and writes
data/verification_summary.json. Prints any claim marked partly or mismatch,
so it can be corrected in the paper.

Usage: python scripts/verification_summary.py
"""
import csv
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHEET = ROOT / "data" / "author_verification.csv"
OUT = ROOT / "data" / "verification_summary.json"
VALID = {"match", "partly", "mismatch"}

if not SHEET.exists():
    raise SystemExit("No author_verification.csv yet. Run scripts/make_author_sheet.py first.")

with SHEET.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

results = [r["author_result"].strip().lower() for r in rows]
bad = [r for r in rows if r["author_result"].strip() and r["author_result"].strip().lower() not in VALID]
if bad:
    raise SystemExit("Unrecognised author_result in: " + ", ".join(r["claim_id"] for r in bad))

checked = [r for r, res in zip(rows, results) if res]
summary = {
    "claims_total": len(rows),
    "claims_checked_by_author": len(checked),
    "match": results.count("match"),
    "partly": results.count("partly"),
    "mismatch": results.count("mismatch"),
    "issues": [{"claim_id": r["claim_id"], "result": r["author_result"], "note": r["author_note"]}
               for r in checked if r["author_result"].strip().lower() != "match"],
    "summary_written": date.today().isoformat(),
}
OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Checked by author: {summary['claims_checked_by_author']} of {summary['claims_total']}")
print(f"match {summary['match']} · partly {summary['partly']} · mismatch {summary['mismatch']}")
for i in summary["issues"]:
    print(f"  {i['claim_id']}: {i['result']} - {i['note']}")
