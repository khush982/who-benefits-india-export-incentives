# Codebook: judgement coding of rule changes

This codebook is for coding each of the 27 rule changes in `rule_changes.csv` on three judgement-based dimensions. Two coders code independently:
- the AI first pass, in `rule_change_coding_ai.csv`, kept unchanged;
- the author, coding blind in `rule_change_coding_author.csv`.

`scripts/coding_agreement.py` reports percentage agreement and Cohen's kappa for each dimension, and lists the disagreements. The author then rules on each disagreement in `rule_change_coding_adjudication.csv`.

**Code from the `summary` and the source text only.** Do not look at the other coder's codes until both are complete.

## Dimension 1: `benefit_direction`

What does the change do to the benefit available to an eligible textile exporter?

| Code | Use when |
|---|---|
| `expands` | The scheme starts, coverage widens, rates rise or are restored, or credit rules become more generous |
| `continues` | The scheme is extended at existing rates and coverage, with nothing else changed |
| `restricts` | Rates or caps are cut, coverage ends or is withdrawn, or a change takes benefit away |
| `procedural` | The change alters how claims work, not what is paid |

If a change does two things, code the one with the larger effect on what an exporter receives.

## Dimension 2: `exporter_action`

Would a small exporter need to do or check something new because of this change?

| Code | Use when |
|---|---|
| `yes` | New rates must be looked up, new procedures followed, past claims revisited, or eligibility re-checked |
| `no` | Business can carry on exactly as before |

## Dimension 3: `main_burden`

Which administrative-burden cost (Moynihan, Herd and Harvey, 2015) does the change mainly create for a small exporter?

| Code | Use when |
|---|---|
| `learning` | The exporter must find out about and understand something new: rates, dates, coverage |
| `compliance` | The exporter must complete new paperwork, declarations or system steps |
| `none` | No meaningful new cost |

## Agreement

Cohen's kappa is calculated for each dimension. As a rough guide (Landis and Koch's conventional bands): below 0.40 is weak, 0.41–0.60 moderate, 0.61–0.80 substantial, and above 0.80 almost perfect.
