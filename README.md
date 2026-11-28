# Who Benefits from India's Export Incentives?

**Size-neutral rules, unequal access, and a public record that cannot tell**

**Researched and verified by Kushal Kedia, with AI assistance (Claude Code).** BSc Management, University of Bristol. Independent research project; see [How this was built](#how-this-was-built).

## Summary

This project assesses India's three textile export schemes (RoDTEP, RoSCTL and PLI for Textiles) to examine whether they give small enterprises the same opportunity as large ones.

**Findings.**
- Of the three schemes, only RoDTEP and RoSCTL are open to all exporters. However, RoDTEP is worth only about 2.3% of export value on average for textile exporters. That is a thin benefit, especially for small firms, which face the same fixed costs of claiming as large ones.
- The central government publishes only totals for these schemes. It does not break down the textile exporters who avail of these benefits by firm size, nor does it say where the beneficiaries are located.

Without information on the size and location of the firms benefiting from these schemes, the government cannot tell whether improvements in the textile sector are due to the schemes, and so cannot decide which policies work best.

**Trust level.** The project rests on two original datasets built from information disclosed by the government. I have checked every statement against the original document. I also coded the 27 rule changes myself, blind, and tested the AI's coding against mine (Cohen's kappa 0.61–0.70).

[![Preview of the project page](docs/preview.png)](docs/index.html)

📄 **Read the paper:** [`docs/working-paper.md`](docs/working-paper.md) · 🌐 **Web version:** `docs/index.html` (published with GitHub Pages)

## Research question

> **Do India's textile export incentives give small firms equal access in practice, and can the public record tell?**

The question covers India's three main textile export schemes:
- the Remission of Duties and Taxes on Exported Products (**RoDTEP**);
- the Rebate of State and Central Taxes and Levies (**RoSCTL**);
- the Production Linked Incentive (**PLI**) Scheme for Textiles.

## Findings

1. **PLI is a large-firm instrument by design.** Its lowest entry threshold (₹50 crore of investment since August 2025) is twice the ₹25 crore ceiling for a small enterprise. That may be a defensible choice, and the paper discusses why.
2. **RoDTEP and RoSCTL are size-neutral on paper, but their procedures carry fixed costs.** These include an audit undertaking, whole-amount transfer of credits, and repeated short-term rule changes in 2026, despite the government's own 2024 statement that a stable regime is "essential for long term trade planning". I call this *procedural design*.
3. **The schemes have become less predictable, measurably.** My original dataset of 27 verified rule changes shows that the period each extension guaranteed fell from about 32 months for RoSCTL in 2021 to 3 months for RoDTEP in September 2026. Every whole-scheme extension since September 2024 (five in all) was issued on the very day the scheme was due to expire. This is despite Foreign Trade Policy's commitment to notify rates "well in advance".
4. **The benefit is thin.** From the official rate schedule (1,437 textile tariff lines) joined to 2025 trade data, RoDTEP is worth about 2.3% of textile export value, roughly ₹3,100 crore a year. The 28-day cut in 2026 removed an estimated ₹118 crore of notional entitlement, while the fixed costs of claiming stay the same whatever the firm's size.
5. **The public record cannot show who benefits.** The government publishes totals (₹77,262.60 crore under RoDTEP between April 2021 and December 2025; 15,400+ RoSCTL beneficiaries, "predominantly MSMEs"), but no breakdown by firm size or state. For innovation policy, this is the main finding: a support system that cannot see who it reaches cannot learn.
6. **West Bengal, my motivating case.** In 2023-24 it was India's third-largest exporter of cotton fibre (US$155 million), and more than half its cotton exports were at that least-processed stage. None of the seven PM MITRA textile parks, and none of India's ten largest textile-exporting districts, is in the state.

![Months of scheme life guaranteed by each extension, 2021–2026](analysis/figures/04_extension_horizon.png)

*Each point is one extension, from the original rule-change dataset (`data/rule_changes.csv`).*

## Method

The project is desk-based and uses public sources only. It uses three lenses (procedural design, burden and capability, policy learning) and four kinds of evidence:

1. **Document analysis.** The official texts of each scheme, coded on seven dimensions ([`docs/methodology.md`](docs/methodology.md)).
2. **An original dataset.** Every RoDTEP and RoSCTL rule change from 2019 to 2026 that could be verified from an official text (27 events), with issue, effective and end dates ([`data/rule_changes.csv`](data/rule_changes.csv), [codebook](data/rule_changes_codebook.md), [`analysis/02_rule_changes.py`](analysis/02_rule_changes.py)).
3. **The official rate schedule.** Every tariff line of RoDTEP Appendix 4R, extracted with integrity checks and joined to UN Comtrade 2025 exports to estimate entitlement and the cost of the 2026 cut ([`scripts/extract_rodtep_schedule.py`](scripts/extract_rodtep_schedule.py), [`analysis/03_rodtep_textile_rates.py`](analysis/03_rodtep_textile_rates.py)).
4. **Trade data.** UN Comtrade exports for HS chapters 50–63, 2015–2025, pulled by [`analysis/01_india_textile_exports.ipynb`](analysis/01_india_textile_exports.ipynb).
5. **State-level statistics.** DGCI&S cotton export data (published by Texprocil) and Annual Survey of Industries factory counts.
6. **A logged evidence search.** 28 searches, all listed in [`docs/source-log.md`](docs/source-log.md).

## Verification

Every factual claim in the paper is listed in [`data/claims_register.csv`](data/claims_register.csv) (49 claims). Each entry gives the source, the link, and exactly where in the source to look.

| Check | Status |
|---|---|
| Every claim traced to an official or primary source; unverifiable claims removed | Done (AI first pass, kept unchanged in `claims_register.csv`) |
| Every journal reference checked against Crossref | Done |
| Every in-text citation matched to the reference list (`scripts/check_references.py`) | Passes |
| **Author's hand-check of every claim against its source** (`data/author_verification.csv`) | **49 of 49 checked: 48 match, 1 partly (C22, corrected in the paper). C44 was first queried, then confirmed on re-checking (see [`data/verification_resolutions.md`](data/verification_resolutions.md))** |
| **Author's blind coding of the 27 rule changes** against the AI first pass (`data/rule_change_coding_author.csv`, `scripts/coding_agreement.py`) | **Done: agreement 78–82%; Cohen's kappa 0.70, 0.61 and 0.62 (substantial). The author ruled on all 16 disagreements (kept own code in 2, adopted AI's in 14)** |

## How this was built

This is an AI-assisted project. Claude (Anthropic), working in Claude Code, wrote the code, compiled the first-pass dataset and source checks, and drafted the text. I wrote the abstract, the introduction, the innovation-policy discussion and the main objection in §7, and the conclusion and implications myself, and rewrote the README summary from a Claude draft (Claude then made light edits for accuracy and flow); Claude then corrected factual errors and inconsistencies in them while keeping my wording. Before the final revision it also ran an "AI council" review, which led to the reframed research question.

I chose the topic and the West Bengal case, set the research question, scope, method and rules (no invented data; every claim checked against an official source; anything unverifiable removed), and directed the project. I coded all 27 rule changes blind against the AI's first pass (kappa 0.61–0.70) and ruled on every disagreement. I checked 43 factual claims against their sources (42 match, 1 partly) and corrected one AI error: it had dated the March 2026 RoSCTL extension by the press release (1 April) rather than the notification (31 March).

The AI first passes are kept unchanged (`data/claims_register.csv`, `data/rule_change_coding_ai.csv`), and my checks, codes and rulings are recorded separately, so any correction is visible.

## Repository structure

```
.
├── README.md
├── run_all.sh                      ← rebuild everything with one command
├── requirements.txt
├── docs/
│   ├── working-paper.md            ← the paper
│   ├── index.html, preview.png     ← web version (GitHub Pages) and its preview
│   ├── research-question.md        ← question, sub-questions, framework
│   ├── policy-background.md        ← literature and policy background
│   ├── methodology.md              ← methods, coding scheme, positionality, ethics
│   └── source-log.md               ← how every source was checked; search log
├── data/
│   ├── rule_changes.csv            ← original dataset: 27 verified rule changes, 2019–2026
│   ├── rule_changes_codebook.md    ← inclusion rule, fields, measures, known gaps
│   ├── rule_change_coding_*.csv    ← blind coding of rule changes: AI first pass, author, adjudication
│   ├── rule_change_coding_codebook.md
│   ├── claims_register.csv         ← every claim, its source and where to look
│   ├── author_verification.csv     ← the author's hand-check of each claim
│   ├── processed/                  ← export table used in the charts
│   └── raw/                        ← dated API downloads (not committed)
├── analysis/
│   ├── 01_india_textile_exports.ipynb
│   ├── 02_rule_changes.py          ← measures notice, lead time and horizon from the dataset
│   ├── 03_rodtep_textile_rates.py  ← entitlement by product and the cost of the 2026 cut
│   └── figures/
├── scripts/
│   ├── extract_rodtep_schedule.py  ← official RoDTEP rate schedule (Appendix 4R) to a table
│   ├── coding_agreement.py         ← agreement and Cohen's kappa between AI and author coding
│   ├── check_references.py         ← every citation has a reference, and vice versa
│   ├── make_author_sheet.py        ← creates the author's verification sheet
│   ├── verification_summary.py     ← summarises the author's checks
│   ├── build_site.py, page_template.html  ← builds docs/index.html
└── setup/rebuild.yml               ← GitHub Actions workflow (move to .github/workflows/ to enable)
```

## How to reproduce

```bash
python -m venv .venv
```
```bash
source .venv/bin/activate
```
```bash
pip install -r requirements.txt
```
```bash
bash run_all.sh
```

`run_all.sh` downloads the UN Comtrade data, reruns the notebook and the rule-change analysis, checks the references, summarises the author's verification and rebuilds the web page. Use `bash run_all.sh --no-data` to skip the download. No data values are hard-coded.

## Licence

- **Code** is under the [MIT Licence](LICENSE).
- **Text** in `docs/` is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Third-party data** (UN Comtrade, Government of India) stays under its original terms (see [`data/README.md`](data/README.md)).

## Positionality

My family runs a textile business in Kolkata, which is where my interest in the gap between what a scheme promises and what a small firm can claim comes from. No information from that business is used as data ([`docs/methodology.md`](docs/methodology.md#positionality)).

## Contact

Kushal Kedia
