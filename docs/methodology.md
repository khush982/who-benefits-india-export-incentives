# Methodology

> **Status: applied in working paper v1.2.**

The project is **desk-based** and uses public sources only. It combines three strands so that each one can check the others. Rules show what a scheme *intends*, data show what can be observed about *reach*, and published evaluations show what others have already *found*.

## Strand 1: Document analysis of scheme rules

**Sources.** Primary texts only: DGFT notifications, the Foreign Trade Policy 2023 and Handbook of Procedures (RoDTEP chapter and Appendices 4R/4RE), Ministry of Textiles notifications and guidelines (RoSCTL, PLI), CBIC circulars on how scheme claims are processed at customs, and Ministry of MSME notifications on firm classification.

**Procedure.**
1. Record each document (title, issuing body, number, date, URL, how it was accessed) in [`source-log.md`](source-log.md).
2. Code each scheme against a fixed framework taken from the administrative-burden and design literature:

| Code | Question asked of the text | Linked lens |
|---|---|---|
| ELIG-SIZE | Is there an explicit size, investment or turnover threshold? | Design |
| ELIG-PROD | Does eligibility depend on product or tariff-line classification? | Design / learning cost |
| DOC | Which documents, registrations and declarations are required? | Compliance cost |
| DIGI | Which online systems must the firm use (DGFT portal, ICEGATE, etc.)? | Compliance cost / absorptive capacity |
| TIME | How long between export and usable benefit? Is the benefit transferable? | Compliance cost / finance |
| INFO | How is the scheme publicised and how often do its rules change? | Learning cost / information barriers |
| DISC | Where do officials have discretion? | Implementation |

3. For each code, record the exact clause, so that any reader can check every coding decision against the source.

**Output.** A comparative table of the three schemes against the codes, with clause references: see [`working-paper.md`](working-paper.md) §4.1.

## Strand 2: Public data

| Source | What it gives | Use in this project | Status |
|---|---|---|---|
| **UN Comtrade** (via public API) | India's annual exports by HS chapter, USD | National trend in textile and apparel exports, 2015 onwards. Composition: fibres and yarn, fabrics, apparel, made-ups | Done; see `analysis/` |
| **DGCI&S (via Texprocil)** | Cotton textile exports by state and district, 2023-24 | West Bengal's cotton export profile | Done |
| **Udyam portal; Annual Survey of Industries (via PIB)** | MSME size limits; registered textile factories by state | Defining "small"; West Bengal's factory base | Done |
| **PIB releases and parliamentary answers** | Scheme performance and beneficiaries | Any breakdown by firm size or state | Done (none found) |

**Limits of the data.**
- Trade data are product-level, not firm-level. They cannot show which *firms* used a scheme.
- Comtrade values are in current US dollars, so they move with exchange rates and prices as well as volumes.
- Udyam counts registrations, not active firms. Registration is voluntary and changed sharply after 2020.
- The MSME definition changed in 2020 and 2025, so counts across those years are not like-for-like.
- **Correlation with scheme dates is not evidence of scheme effects.** Policy dates are shown on charts only as reference lines.

## Strand 2b: An original dataset of rule changes

I compiled every change to RoDTEP and RoSCTL between 2019 and 2026 that could be verified from an official text into [`data/rule_changes.csv`](../data/rule_changes.csv) (27 events). The inclusion rule, fields and known gaps are set out in [`data/rule_changes_codebook.md`](../data/rule_changes_codebook.md). [`analysis/02_rule_changes.py`](../analysis/02_rule_changes.py) derives three measures from the dates:
- **notice**: issue date to effective date;
- **lead time**: issue date to the old end date;
- **horizon**: months of scheme life guaranteed at issue.

## Strand 3: Search for published evidence

On 28 November 2026 I ran 28 searches using a general web search engine. They combined scheme names (RoDTEP, RoSCTL, PLI textiles) with terms such as "MSME", "take-up", "awareness", "evaluation", "survey", "Standing Committee" and "Rajya Sabha", and they included searches for specific notifications and circulars. The full list of searches is in [`source-log.md`](source-log.md#search-log). Every item I found is logged there with what it does and does not show, including the two sources I excluded.

**What I did not do.** I did not search bibliographic databases (Scopus, Web of Science, Google Scholar, RePEc, SSRN). My conclusion that no published evidence on take-up by firm size exists is therefore limited to the sources a general search reaches. A structured database search is the first item in my plan for the next version.

## Bringing the strands together

The analysis will compare, scheme by scheme: (a) what the rules imply about who can realistically benefit (Strand 1), (b) what data show about the sector's firm-size structure and export composition (Strand 2), and (c) what evaluations report about actual take-up (Strand 3). Where all three point the same way, the conclusion is stronger. Where they disagree, the disagreement will be reported.

## Limitations

- No primary data. Mechanisms such as information barriers can be inferred from scheme design and published evidence, but not observed directly.
- Public evidence on take-up by firm size is likely to be thin. If so, that gap is itself a result worth reporting, and the project will say so rather than fill it with assumptions.
- Scheme rules are changing during the project (RoDTEP and RoSCTL extensions in 2026). The analysis is pinned to dated notifications.

## Positionality

My family runs a textile business in Kolkata. This shaped my interest in the question and gives me some practical sense of how export paperwork works. It may also bias me towards expecting that schemes fail small firms. To reduce that risk: (1) no information from the family business is used as data; (2) the research question treats non-reach as a premise to test, not a conclusion; and (3) every claim is tied to a public, checkable source.

## Ethics

The project uses published documents and aggregate public statistics only. It involves no human participants and no personal data.
