"""Check that every in-text citation in the working paper has a reference entry,
and that every reference entry is cited. Exits with an error if not.

Usage: python scripts/check_references.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "docs" / "working-paper.md").read_text(encoding="utf-8")
body, refs = text.split("## References", 1)

# Reference keys: first surname or organisation abbreviation + year label.
ref_keys = set()
for entry in [e for e in refs.strip().split("\n\n") if e.strip()]:
    m = re.match(r"(.+?)\s\((n\.d\.|\d{4}[a-z]?)\)", entry.strip())
    if not m:
        continue
    who, year = m.groups()
    abbrev = re.search(r"\(([A-Za-z ]+)\)\s*$", who)
    name = abbrev.group(1) if abbrev else who.split(",")[0]
    ref_keys.add((name.strip(), year))

# In-text citations: "(Name, 2021a, para. 6; Other and Other, 2014)" and "Name (2014)".
cited = set()
for group in re.findall(r"\(([^()]*?(?:n\.d\.|\b\d{4}[a-z]?\b)[^()]*)\)", body):
    for part in group.split(";"):
        m = re.match(r"\s*([A-Z][A-Za-z .,&-]*?),\s*((?:n\.d\.|\d{4}[a-z]?)(?:,\s*\d{4}[a-z]?)*)", part)
        if m:
            name = m.group(1).split(" and ")[0].split(",")[0].strip()
            for y in re.findall(r"n\.d\.|\d{4}[a-z]?", m.group(2)):
                cited.add((name, y))
for name, year in re.findall(r"([A-Z][A-Za-z-]+)(?:, [A-Z][A-Za-z-]+)*(?: and [A-Z][A-Za-z-]+| et al\.)?(?:'s)? \((\d{4}[a-z]?)\)", body):
    cited.add((name, year))
for name, yrs in re.findall(r"([A-Z][A-Za-z-]+)'s \((\d{4}[a-z]?(?:; \d{4}[a-z]?)*)\)", body):
    for y in re.findall(r"\d{4}[a-z]?", yrs):
        cited.add((name, y))

ref_names = {(n.split(" ")[-1] if n not in {"PIB", "CBIC", "RBI", "TaxGuru", "Texprocil", "UN Comtrade", "Ministry of MSME", "WTO"} else n, y) for n, y in ref_keys}
def norm(k):
    n, y = k
    return (n.split(" ")[0] if n in {"UN Comtrade"} else n, y)
ref_set = {norm(k) for k in ref_keys} | ref_names
missing = sorted(c for c in cited if c not in ref_set and c[0] not in {"March", "February", "April", "September"})
cited_names = {c[0] for c in cited}
unused = sorted(k for k in ref_keys if (k not in cited) and (k[0].split(" ")[-1], k[1]) not in cited and (k[0], k[1]) not in cited)

if missing:
    print("Cited but not in references:", missing)
if unused:
    print("In references but never cited:", unused)
if missing or unused:
    sys.exit(1)
print(f"References OK: {len(ref_keys)} entries, all cited; every citation has an entry.")
