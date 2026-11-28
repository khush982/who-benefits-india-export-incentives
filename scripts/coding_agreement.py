"""Agreement between the AI first pass and the author's blind coding of rule changes.

Inputs:  data/rule_change_coding_ai.csv      (AI first pass, kept unchanged)
         data/rule_change_coding_author.csv  (author, coded blind)
Outputs: data/coding_agreement.json
         data/rule_change_coding_adjudication.csv  (one row per disagreement, for the author to rule on;
                                                    existing rulings are kept)
Usage:   python scripts/coding_agreement.py
"""
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIMS = ["benefit_direction", "exporter_action", "main_burden"]
ai = {r["event_id"]: r for r in csv.DictReader(open(ROOT / "data" / "rule_change_coding_ai.csv", encoding="utf-8"))}
au = {r["event_id"]: r for r in csv.DictReader(open(ROOT / "data" / "rule_change_coding_author.csv", encoding="utf-8"))}


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


coded = [e for e in ai if all(au.get(e, {}).get(d, "").strip() for d in DIMS)]
result = {"events_total": len(ai), "events_coded_by_author": len(coded), "dimensions": {}}
disagreements = []
for d in DIMS:
    a = [ai[e][d].strip().lower() for e in coded]
    b = [au[e][d].strip().lower() for e in coded]
    if coded:
        k = kappa(a, b)
        result["dimensions"][d] = {"agreement_pct": round(100 * sum(x == y for x, y in zip(a, b)) / len(coded), 1),
                                   "cohens_kappa": None if k is None else round(k, 2)}
    disagreements += [{"event_id": e, "dimension": d, "ai_code": x, "author_code": y}
                      for e, x, y in zip(coded, a, b) if x != y]
result["disagreements"] = len(disagreements)
(ROOT / "data" / "coding_agreement.json").write_text(json.dumps(result, indent=2), encoding="utf-8")

adj_path = ROOT / "data" / "rule_change_coding_adjudication.csv"
old = {}
if adj_path.exists():
    old = {(r["event_id"], r["dimension"]): r for r in csv.DictReader(open(adj_path, encoding="utf-8"))}
with open(adj_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["event_id", "dimension", "ai_code", "author_code", "final_code", "reason"])
    w.writeheader()
    for r in disagreements:
        prev = old.get((r["event_id"], r["dimension"]), {})
        w.writerow(r | {"final_code": prev.get("final_code", ""), "reason": prev.get("reason", "")})

print(json.dumps(result, indent=2))
