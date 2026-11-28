"""Create the author's verification sheet from the claims register.

The sheet lists every factual claim in the working paper with its source.
The author opens each source, checks the claim by hand and records the result.
An existing sheet is never overwritten: new claims are appended, so recorded checks cannot be lost.

Usage: python scripts/make_author_sheet.py
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "data" / "claims_register.csv"
SHEET = ROOT / "data" / "author_verification.csv"

with REGISTER.open(encoding="utf-8") as f:
    claims = list(csv.DictReader(f))

if SHEET.exists():
    # Never overwrite recorded checks: only append claims that are not yet on the sheet.
    with SHEET.open(encoding="utf-8") as f:
        existing = list(csv.DictReader(f))
    have = {r["claim_id"] for r in existing}
    added = [c for c in claims if c["claim_id"] not in have]
    with SHEET.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(existing[0].keys()))
        for c in added:
            w.writerow({k: c.get(k, "") for k in ["claim_id", "claim", "source", "source_url", "where_to_look"]}
                       | {"author_result": "", "author_note": "", "checked_on": ""})
    raise SystemExit(f"{SHEET.name} kept; added {len(added)} new claim(s).")

fields = ["claim_id", "claim", "source", "source_url", "where_to_look",
          "author_result", "author_note", "checked_on"]
with SHEET.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for c in claims:
        w.writerow({k: c.get(k, "") for k in fields[:5]} |
                   {"author_result": "", "author_note": "", "checked_on": ""})

print(f"Wrote {SHEET.relative_to(ROOT)} with {len(claims)} claims.")
print("For each row, open the source and set author_result to: match, partly, or mismatch.")
