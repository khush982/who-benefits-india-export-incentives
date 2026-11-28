# Who Benefits from India's Export Incentives?

## Size-neutral rules, unequal access, and a public record that cannot tell

**Kushal Kedia** · Researched and verified by Kushal Kedia, with AI assistance (Claude Code).

> **About this paper.** This paper uses only claims that could be checked against a primary source or an official publication; anything that could not be verified has been left out. It uses no interviews, surveys or private data. It is an AI-assisted project: see [How this was built](../README.md#how-this-was-built) in the README. How each source was checked is recorded in [`source-log.md`](source-log.md).

---

## Abstract

India offers three schemes to promote textile exports. These are the Remission of Duties and Taxes on Exported Products (RoDTEP), the Rebate of State and Central Taxes and Levies (RoSCTL), and the Production Linked Incentive (PLI) Scheme for Textiles.

Indian manufacturing has a large number of very small firms (Hsieh and Olken, 2014). In this study I have assessed whether the three schemes mentioned above provide equal access to small firms as well as large ones, and whether such information is publicly available. I have conducted a document review of the scheme texts notified by the government. I have also compiled 27 changes to the rules of RoDTEP and RoSCTL, compiled the full list of RoDTEP rates notified for textile exports, and used export data for textiles from UN Comtrade for the years 2015 to 2025. I have also used state level data, and conducted a search of published literature on benefits received under each of the schemes.

From the information collected, I have found that the minimum investment of ₹50 crore for availing benefits under the PLI scheme indicates that micro and small enterprises would not be eligible for the scheme, since it is twice the ₹25 crore investment ceiling for a small enterprise.

Procedures defined in both RoDTEP and RoSCTL schemes to claim benefits involve fixed costs that do not shrink with firm size. Further, although the government itself stated in 2024 that a stable regime is "essential for long term trade planning", both schemes were extended only in short steps between 2024 and 2026. Hence, for a prolonged period, certainty and stability in trade policy have been lacking. Therefore, in the absence of flexible procedures and continuity of these schemes, it will be difficult for small firms to plan their international trade activities in an effective manner.

The public record doesn't identify who receives the benefits. The Indian government published totals for RoDTEP of ₹77,262.60 crore from April 2021 to December 2025, and for RoSCTL of 15,400+ exporters in 2025-26, 'predominantly' MSMEs. I could not locate any public data on a firm size breakdown for any of these schemes.

To assess the instability caused by frequent changes to RoDTEP and RoSCTL rules, I created an original dataset of 27 rule changes from official documents for the period 2019 to 2026. Based on this dataset I calculated that the period for which RoSCTL was guaranteed was about 32 months when it was extended in August 2021, and that this fell to 3 months for RoDTEP when it was extended in September 2026. Since September 2024, every whole-scheme extension has been issued on the very day the scheme was due to expire. Using the official rate schedule for the RoDTEP scheme I calculated that textile exporters are entitled to a notional remission of about 2.3% of export value, of which an estimated ₹118 crore was removed during the 28-day rate cut from 23 February to 22 March 2026.

Given the uncertainty regarding who ultimately benefits from these policies, and the short duration of the scheme extensions, meaningful improvements in the policy will require better data and more stability.

I believe this has most relevance to innovation policy, because a support system that cannot see who it reaches cannot learn.

### Key terms

| Term | Meaning |
|---|---|
| **crore / lakh** | Indian number units: 1 crore = 10 million; 1 lakh = 100,000 |
| **MSME** | Micro, small and medium enterprise, defined by investment and turnover (§4.4) |
| **Udyam** | India's online MSME registration portal |
| **HS chapters 50–63** | The Harmonized System product codes for textiles and textile articles |
| **MMF** | Man-made fibre |
| **IEC** | Importer-Exporter Code; RoDTEP credits are held in an electronic ledger linked to it |
| **Shipping bill** | The customs export declaration |
| **Scroll / e-scrip** | Under RoDTEP, a scroll records the credits allowed against shipping bills; an e-scrip is the transferable duty credit created from it |
| **DGFT / CBIC** | Directorate General of Foreign Trade / Central Board of Indirect Taxes and Customs |
| **PIB** | Press Information Bureau, the government's official press office |
| **PM MITRA** | A scheme for large integrated textile parks |

---

## 1. Introduction

Assessing support schemes based on publicly disclosed information is easy. More difficult is determining how suitable the scheme is for the end users. A scheme may have been badly implemented or designed to miss its target beneficiaries. This has long been the focus of implementation research (Pressman and Wildavsky, 1973). Increasingly this lack of fit is applicable to innovation policies as the same instrument can benefit some firms in the market and adversely impact others (Flanagan, Uyarra and Laranja, 2011; Edler and Fagerberg, 2017).

My interest in this stems from my family business in the textile industry in Kolkata. I am dubious as to whether India's export schemes achieve their intended impact, particularly for small firms like the one operated by my family. I have not used any information from that business as evidence. To test this I have relied on official documents, government data and two datasets I built, with academic sources providing the framework I refer to throughout this paper. I will attempt to remain neutral to the extent that any negative perceptions I may have regarding support schemes for small firms will be assessed empirically.

I originally asked why small firms weren't benefiting from India's textile export schemes. After reviewing the documents I changed the framing of my question. None of the schemes are aimed at small businesses. The PLI scheme in particular is geared toward large firms. The RoDTEP and RoSCTL schemes refund embedded taxes on exports for firms of any size. Assuming that the schemes 'fail' small firms would therefore assume an intention the schemes do not have. My question is instead:

> **Do India's textile export incentives give small firms equal access in practice, and can the public record tell?**

Failing to locate information on small firms' use of export incentives should not be read as proof that the government does not want to help them. It is, however, a weakness in the design of the schemes, because without that information no one can tell who they reach.

The remainder of the paper sets out the framework (§2) and methodology (§3) devised to analyse each of the three textile export schemes. Next it analyses the structure and details of the schemes (§4). This is followed by a presentation of national level data and evidence from West Bengal (§5), and published evidence on use of these schemes by firms (§6). The discussion (§7) and conclusions (§8) cover the scope and potential of these schemes to assist small firms.

## 2. Framework

I use three lenses, each of which asks a different question of the evidence.

**Procedural design (design versus implementation).** Classic implementation research separates what a policy says from what happens when it is delivered (Pressman and Wildavsky, 1973; Lipsky, 1980). The policy-design literature treats the choice and calibration of instruments as a design problem in its own right (Howlett, 2011). In practice, I found the line between the two harder to draw than this literature suggests. Many burdens that a small firm would experience as "implementation" are written into the rules themselves: what must be declared, how credits are issued, how often the rules change. I call these features **procedural design**. This concept is my main analytical move in the paper.

**Burden and capability.** Moynihan, Herd and Harvey (2015) divide the costs of dealing with the state into learning, compliance and psychological costs. Herd and Moynihan (2018) argue that these costs are often a policy choice. Their work concerns citizens. I apply it to firms, where a fixed procedural cost weighs more heavily on a firm with small export turnover. I pair this with absorptive capacity, a firm's ability to recognise, assimilate and apply external knowledge (Cohen and Levinthal, 1990; Zahra and George, 2002). Using a scheme requires such knowledge: interpreting notifications, classifying products, managing digital credits. I use the concept as a working hypothesis, not an established application.

**Policy learning.** Rodrik (2004) argues that industrial policy works best as a process of discovery, with monitoring and the willingness to withdraw support that is not working. This requires the state to *see* what its instruments are doing. I use this lens to ask whether the public record makes India's textile export schemes evaluable.

## 3. Method

The study is desk-based and uses public sources only. My position is pragmatic. I read the scheme documents interpretively, for what they require and imply, and I use the statistics descriptively. I make no causal claims.

### 3.1 Document analysis

I coded official scheme texts against seven dimensions from the burden and design literature: size eligibility, product eligibility, documentation, digital systems, timing and transfer, rule stability, and official discretion (see [`methodology.md`](methodology.md)). My sources were PIB releases, the WTO dispute record, the Udyam portal, and CBIC and DGFT texts. Where I could reach a CBIC or DGFT text only through a verbatim reproduction by a professional publisher (TaxGuru), I say so.

### 3.2 Statistics

I used three sources:
1. **UN Comtrade:** India-reported annual exports for HS chapters 50–63, 2015–2025, downloaded on 28 November 2026 and processed in [`analysis/01_india_textile_exports.ipynb`](../analysis/01_india_textile_exports.ipynb). Values are in current US dollars.
2. **Texprocil's analysis of DGCI&S data:** state-level cotton textile exports for West Bengal in 2023-24.
3. **The Annual Survey of Industries (ASI):** state-level counts of textile and apparel factories, as published by the Ministry of Textiles through PIB.

### 3.3 An original dataset of rule changes

To measure rule instability rather than describe it, I built a dataset of every change to RoDTEP and RoSCTL between 2019 and 2026 that I could verify from an official text ([`data/rule_changes.csv`](../data/rule_changes.csv)). Each row is one change. It records:
- the instrument, the date it was issued and the date it took effect;
- the new end date of the scheme and the end date it replaced;
- the source.

From these dates I calculate three measures:
- **notice**: days between issue and effect; negative if the rule applied retrospectively;
- **lead time**: days between issue and the old end date; zero if issued on the expiry day;
- **horizon**: months of scheme life guaranteed at the moment of issue.

The dataset, its codebook and the code ([`analysis/02_rule_changes.py`](../analysis/02_rule_changes.py)) are published so that anyone can check or extend it. Two limits apply. Changes I could not verify from an official text are excluded, so the dataset is complete only as far as the public record allowed. Tariff-line rate revisions for other sectors are out of scope.

### 3.4 Evidence search

On 28 November 2026 I ran 28 searches using a general web search engine. They combined scheme names with terms such as "MSME", "take-up", "awareness", "evaluation", "survey" and "Rajya Sabha", and they included searches for specific notifications. The full list is in [`source-log.md`](source-log.md#search-log). I did not search bibliographic databases such as Scopus or Web of Science. This limits how far my "no evidence found" result can be trusted (§8).

### 3.5 The rate schedule and a blind coding exercise

I extracted every tariff line from the official RoDTEP rate schedule, Appendix 4R (w.e.f. 10 October 2024; DGFT, 2024), into a table ([`scripts/extract_rodtep_schedule.py`](../scripts/extract_rodtep_schedule.py)). The extraction includes integrity checks: entries numbered without gaps, no duplicate tariff items, and a random check of 40 lines against the source. I confirmed that the later schedule changes of May 2025 and May 2026 did not affect textile chapters 50–60 (DGFT, 2025, 2026).

I then joined the textile lines to India's 2025 exports by product (UN Comtrade) to estimate what RoDTEP is worth to textile exporters, and what the 2026 cut took away ([`analysis/03_rodtep_textile_rates.py`](../analysis/03_rodtep_textile_rates.py)). Rupee values use the RBI reference rate averaged over the period of the cut (RBI, 2026).

Finally, to add a judgement-based test that does not depend on the AI alone, each of the 27 rule changes is coded on three dimensions in a short codebook ([`data/rule_change_coding_codebook.md`](../data/rule_change_coding_codebook.md)):
- the direction of benefit;
- whether exporters must act;
- the main type of burden.

The AI's first-pass codes are kept unchanged. I coded the same changes blind, and agreement was measured with Cohen's (1960) kappa:

| Dimension | Agreement | Kappa |
|---|---|---|
| Direction of benefit | 81.5% | 0.70 |
| Exporter must act | 81.5% | 0.61 |
| Main burden | 77.8% | 0.62 |

All three are in the conventional "substantial" range. I then ruled on each of the 16 disagreements. I kept my own code in 2 and adopted the AI's in 14, giving a reason each time ([`data/rule_change_coding_adjudication.csv`](../data/rule_change_coding_adjudication.csv)).

## 4. Scheme design: what the rules imply

This section first compares the three schemes and then takes each in turn.

### 4.1 Comparative coding

| Dimension | RoDTEP | RoSCTL | PLI Textiles |
|---|---|---|---|
| **Size eligibility** | None stated | None stated | Minimum investment ₹300 cr (Part 1) / ₹100 cr (Part 2) at launch (PIB, 2021a); ₹150 cr / ₹50 cr for new applicants from 1 August 2025 (PIB, 2025a) |
| **Product eligibility** | Rates and value caps set by tariff line; covers textile products outside chapters 61–63 (PIB, 2024) | Apparel (HS 61, 62) and made-ups (HS 63) (PIB, 2021b) | MMF apparel, MMF fabrics, technical textiles (PIB, 2021a) |
| **Documentation** | Declaration on the electronic shipping bill, including an undertaking to "preserve documents for audit" (CBIC, 2021, para. 6) | Not set out in the releases I reviewed | Application, investment and incremental-turnover conditions (10% from 2025-26) (PIB, 2025a) |
| **Digital systems** | Customs automated system; electronic credit ledger linked to the IEC (CBIC, 2021, para. 7) | "End to end digitization"; credits held in an electronic ledger in the customs system (PIB, 2021c) | Online application portal (PIB, 2025a) |
| **Timing and transfer** | Scroll, then e-scrip; transfer only of the "entire amount" (CBIC, 2021, para. 9); validity one year, extended to two in 2022 (CBIC, 2022) | Transferable duty credit scrip, issued "without insisting on realization of export proceeds" (PIB, 2021c) | Incentive paid on achieved incremental turnover (PIB, 2025a) |
| **Rule stability** | Rates halved (February 2026), restored (March 2026), extended in short steps to 31 December 2026 (TaxGuru, 2026a, 2026b) | Two-year extension in 2024; six-month extension in April 2026 (PIB, 2024, 2026a) | Thresholds, turnover rule and corporate structure amended in 2025 (PIB, 2025a) |
| **Discretion** | Processing by the customs Systems Directorate "including on the basis of risk evaluation" (CBIC, 2021, para. 4) | Implemented by the Department of Revenue (PIB, 2021c) | Applicants are selected into the scheme; 91 selected by September 2025 (PIB, 2025b) |

One limitation shapes how far my conclusions reach. For RoDTEP I could read the operating circular; for RoSCTL I had the government's press releases and its 2026 extension notification, but not its operating guidelines. My analysis of RoSCTL's procedure is therefore thinner, even though RoSCTL covers the larger share of textile exports (§5).

### 4.2 RoDTEP: size-neutral, procedurally demanding, partly automated

RoDTEP has no size criterion, so any disadvantage for small firms cannot come from eligibility. The procedure in CBIC Circular 23/2021 nonetheless includes several fixed costs:

- **Compliance.** Every claim needs an electronic declaration and an undertaking to keep documents for audit (CBIC, 2021, para. 6). Meeting an audit standard costs much the same whatever the size of the claim.
- **Learning.** Rates vary by tariff line and are subject to value caps. To know what it is owed, a firm must classify each product correctly and keep up with notifications.
- **Liquidity.** Benefits arrive as duty credits, not cash. A firm without enough import duties to pay must sell its e-scrip, and an e-scrip can be transferred only for its "entire amount" (CBIC, 2021, para. 9). Its cash value therefore depends on access to a market for scrips. Unused credits lapse at the end of the validity period, which was one year and has been two years since 2022 (CBIC, 2021, para. 8; 2022).

I initially expected RoDTEP to be "too complicated for small firms". The documents complicate that view. Processing is **system-driven**: claims are processed by the customs Systems Directorate, and if an exporter does not create e-scrips itself, its credits are sent to its ledger automatically (CBIC, 2021, paras. 4 and 8). The evidence supports a narrower claim. **RoDTEP moves the burden from applying for the benefit to understanding, classifying and turning credits into cash.** These are the tasks where a firm's internal capability matters most.

### 4.3 Rule instability as procedural design

In February 2024 the government extended RoSCTL for two years. It explained that this "will provide stable policy regime which is essential for long term trade planning, more so in the textiles sector where orders can be placed in advance for long term delivery" (PIB, 2024). Foreign Trade Policy makes a similar commitment for RoDTEP. It states that "efforts would be made to review the RoDTEP rates on an annual basis and to notify them well in advance before the beginning of a financial year" (TaxGuru, 2024a, reproducing Notification 70/2023). My dataset of 27 verified rule changes (§3.3) allows me to test these commitments against what happened.

![Months of scheme life guaranteed by each extension, 2021–2026](../analysis/figures/04_extension_horizon.png)

**The guaranteed horizon has shrunk.** RoSCTL's 2021 continuation guaranteed the scheme for about 32 months, and its 2024 continuation for about 26. Its April 2026 extension guaranteed six months. RoDTEP's whole-scheme extensions guaranteed 9, 7 and 12 months between 2023 and 2024, then 6, 6 and finally 3 months. By September 2026 an exporter could rely on RoDTEP for one quarter at a time. In July 2026, the government described the six-month RoSCTL extension as intended "to ensure policy predictability and stability for exporters" (PIB, 2026e).

**Extensions now arrive at the last moment.** The RoSCTL extension of February 2024 was announced 59 days before the scheme was due to expire. The RoDTEP extension of March 2024 came 114 days early. Since then, every whole-scheme extension, five in all, has been issued on the expiry day itself:
- RoDTEP on 30 September 2024, 30 September 2025, 31 March 2026 and 30 September 2026;
- RoSCTL on 31 March 2026.

The RoSCTL notification of 31 March 2026 extended the scheme by six months "or till the date of approval of the Scheme for the 16th Finance Commission cycle … whichever is earlier". It also stated that the government "reserves the right to suitably adjust the rate and caps", with spending reviewed every quarter (Ministry of Textiles, 2026). The press release followed the next day (PIB, 2026a).

Under the rule the government set itself, rates should be notified "well in advance before the beginning of a financial year". In practice, for most of the past two years, exporters did not know until the final day whether the scheme would exist the next morning.

**Rules have repeatedly been applied retrospectively.** Six changes applied from a date before they were issued:
- RoDTEP's original rates were notified 228 days after the scheme began accepting claims.
- RoSCTL's 2021 continuation was notified 224 days after the date it applied from.
- In March 2025, support for exports by advance-authorisation holders and by units in export-oriented units and special economic zones was extended retrospectively to 5 February 2025 and then withdrawn. It was restored from 1 June 2025, leaving a gap of almost four months with no support for those exporters.
- In 2026 the 50% rate restriction of 23 February (Notification 60/2025-26) was withdrawn on 23 March by Notification 66/2025-26. That notification first restored the old rates retrospectively from 23 February. A corrigendum issued the same day moved the restoration to 23 March (TaxGuru, 2026a).

The blind coding (§3.5) adds two points:
- 15 of the 27 changes required exporters to do or check something new, mostly by creating a learning cost (13 changes) rather than new paperwork (3).
- All four changes that reduced benefits came between September 2024 and March 2026.

These facts do not show that small firms lost out. They do show that, on the government's own stated standard, the schemes have become less predictable over time. A firm with compliance staff can follow each change. For a small firm, each change is a fresh learning cost, and uncertainty about next quarter makes the benefit harder to price into export contracts. This is what I mean by procedural design. The burden does not come from frontline officials applying rules badly. It comes from how the schemes are renewed.

### 4.4 PLI Textiles: a large-firm instrument by design

PLI leaves little room for interpretation. At launch, the minimum investment was ₹300 crore or ₹100 crore in "Plant, Machinery, Equipment and Civil Works" (PIB, 2021a). From 1 August 2025 it fell to ₹150 crore or ₹50 crore for new applicants (PIB, 2025a). Since 1 April 2025, a *small* enterprise has been one with investment of up to ₹25 crore and turnover of up to ₹100 crore; for a *micro* enterprise the limits are ₹2.5 crore and ₹10 crore (Ministry of MSME, n.d.). The two definitions do not measure investment in exactly the same way (PLI's includes civil works), so the comparison is one of scale. Even so, **the lowest PLI entry point is twice the small-enterprise ceiling and twenty times the micro ceiling.** The government was open about this. The scheme aims to help companies "emerge as Global Champions" by "leveraging economies of scale" (PIB, 2021a).

The 2025 amendments brought some *medium* enterprises (investment up to ₹125 crore) within range of Part 2, and they allowed applicants to "establish project units within the existing companies" (PIB, 2025a). The scheme was still never designed for small firms.

As of 30 September 2025, the government reported 91 selected companies, ₹7,731 crore of investment and 30,838 jobs (PIB, 2025b). When the scheme was approved, it was expected to bring over ₹19,000 crore of investment and over 7.5 lakh jobs across five years (PIB, 2021a). I report both sets of figures but do not compare them as a performance ratio. The periods differ, and the application window was later extended, so a simple percentage would mislead.

## 5. What the data show

### 5.1 India

All figures in this subsection are India-reported exports of HS chapters 50–63 in current US dollars (UN Comtrade, 2026). Charts are in [`analysis/figures/`](../analysis/figures/).

![India's textile and apparel exports by product group, 2015–2025](../analysis/figures/02_exports_by_group.png)

**Level and trend.** India's textile and apparel exports were US$37.2 bn in 2015 and US$37.0 bn in 2025. In between, they fell to US$29.6 bn in 2020 and peaked at US$41.5 bn in 2021. In nominal dollar terms the sector was roughly flat over the decade. As a check, the Ministry of Textiles reports textile and apparel exports (including handicrafts) of US$37.75 bn in 2024-25 (PIB, 2026b). This figure uses a financial year and a wider product definition, but it is of the same order as my calendar-year total of US$36.1 bn for 2024. The data cannot separate the effect of policy from demand, prices, exchange rates and the 2020 pandemic shock. I therefore show the start dates of RoSCTL (March 2019), RoDTEP (January 2021) and PLI (September 2021) as reference lines only.

**Composition.** Apparel (HS 61–62) was the largest group in 2025, at US$16.3 bn, or 44% of the total. Cotton (HS 52) was US$6.1 bn (16.5%), and man-made fibres and filaments (HS 54–55) together US$3.2 bn (8.7%). The chapters covered by RoSCTL (61–63) made up between 53% and 61% of textile exports in every year from 2015 to 2025. Two points follow:
- **RoSCTL matters more than RoDTEP for most textile export value.** This makes the thinness of my RoSCTL coding (§4.1) the most important limitation of this version.
- **PLI's product scope covers a small share of current exports.** Its MMF and technical-textile focus fits its stated aim of building new capability. It also means the scheme does not target cotton or apparel in general, the products where most existing exporters are found.

### 5.2 West Bengal

Two official sources give a partial picture of my motivating case.

**Cotton textile exports.** In 2023-24 West Bengal was India's third-largest exporting state of cotton fibre, with US$155 million, or 13.9% of the national total (Texprocil, n.d., using DGCI&S data). Kolkata was among the ten largest exporting districts for cotton fibre. Across the cotton value chain, West Bengal's cotton exports were 52% fibre, 3% yarn, 10% fabrics and 36% made-ups (Texprocil, n.d.). More than half of the state's cotton exports, by value, were therefore at the least processed stage of the chain. These data cover cotton products only.

**Leading districts.** Textile and garment exports in 2025-26 came from 548 districts. None of the ten largest exporting districts was in West Bengal (PIB, 2026f).

**Registered factories.** According to the Annual Survey of Industries, West Bengal had 926 registered textile and apparel factories in 2023-24, of which 715 were in operation. That is 3.0% of the 23,835 operating factories nationally. In 2019-20 the state had 740 operating factories, 3.3% of the national total (PIB, 2026c). The ASI covers registered factories only, so these counts say nothing about the many smaller units outside its scope.

Neither source shows who uses export schemes in West Bengal. Two further facts point to a regional pattern in recent textile policy. The PLI announcement did not name West Bengal among the states it expected to benefit "especially" (PIB, 2021a). None of the seven PM MITRA parks approved as of December 2025 is in the state (PIB, 2025b). The large, place-based instruments of recent textile policy are directed elsewhere.

### 5.3 What RoDTEP is worth to textile exporters, and what the 2026 cut took away

![Notional RoDTEP entitlement as a share of export value, by HS chapter](../analysis/figures/06_rodtep_effective_rate_by_chapter.png)

**The rates are low and capped.** Appendix 4R lists 1,437 textile tariff lines in chapters 50–60. Rates run from 0.5% to 3.6% of FOB value, with a median of 1.4%. Almost half the lines (715) also carry a value cap in rupees per kilogram or per square metre. The schedule has no lines in chapters 61–63, which confirms that apparel and made-ups are left to RoSCTL (DGFT, 2024).

**What that is worth.** Applied to India's 2025 exports in these chapters (US$14.6 bn), the rates and caps imply a notional entitlement of about **2.3% of export value**. That is roughly **₹3,100 crore a year**, at the RBI reference rate of about ₹91.8 per dollar during early 2026 (RBI, 2026). The share is highest for cotton (3.3%) and lowest for special woven fabrics (0.9%). For scale, total RoDTEP payments across all sectors averaged about ₹16,300 crore a year between April 2021 and December 2025 (₹77,262.60 crore over 57 months; PIB, 2026d).

**What the cut took away.** Notification 60/2025-26 halved both rates and caps for 28 days, until rates were restored from 23 March 2026. On 2025 trade flows, that reduced the notional entitlement of textile exporters in chapters 50–60 by about **₹118 crore**.

**Why this matters for small firms.** At around 2% of FOB value, the benefit is thin. As an illustration, a firm with ₹1 crore of eligible exports would be entitled to about ₹2.3 lakh a year. Against that, it carries fixed costs that do not shrink with its size: declarations, audit records, credit management, and tracking a scheme renewed at three- to six-month intervals (§4.2–4.3). The smaller the firm, the larger those costs are relative to the benefit.

**Caveats.**
- This is a notional entitlement, not benefits actually claimed.
- Rates and caps are set at eight-digit level but trade data are at six-digit level, so I use the average rate for each six-digit code.
- For about a quarter of export value the cap could not be applied, because Comtrade does not report the quantity in the cap's unit (mainly square-metre caps on woven fabrics). The estimate is therefore an upper bound for those lines.
- It applies the domestic-tariff-area rates to all exports, and it assumes 2025 trade flows continued into 2026.

## 6. What published evidence exists on take-up

My searches (§3.4) asked one question: is there public evidence on *who* uses these schemes, by firm size or by state? The answer was largely no.

- **PLI.** Government releases report aggregate counts of selected companies, investment, jobs, turnover and exports (PIB, 2025b). The release gives no breakdown by firm size or state.
- **RoSCTL.** The government states that the scheme is "particularly benefiting MSME exporters, who constitute a major share of its beneficiaries" (PIB, 2026a). In November 2026 it reported that RoSCTL "benefited 15,400+ exporters across 444+ districts, predominantly MSMEs, in FY 2025-26" (PIB, 2026d). These are the only figures on beneficiaries I found. They give a total count but no breakdown by firm size or by state, so the claim that beneficiaries are "predominantly MSMEs" cannot be checked from the public record.
- **RoDTEP (amounts).** The same release reports that exporters received ₹77,262.60 crore under RoDTEP between April 2021 and December 2025 (PIB, 2026d). Again, no breakdown by firm size, state or sector is given.
- **RoDTEP.** I found no published evaluation of take-up by firm size. I excluded two sources: an article reporting a "survey" of textile firms whose authors state the survey is hypothetical, and a trade-press claim about the share of MSMEs among RoDTEP users that I could not trace to any official document.
- **Wider MSME evidence.** The Reserve Bank of India's expert committee found that "MSMEs continue to face challenges of formalization, access to knowledge services, access to timely and adequate finance", and that "Government interventions have tended to be fairly supply-side oriented" (RBI, 2019). It also reported that micro and small enterprises made up only 17% of sellers registered on the government's procurement portal, which it suggested "may be due to lack of awareness" (RBI, 2019). That is evidence from a different scheme, but it is consistent with the information barriers I discuss in §4. Banerjee and Duflo (2014) find credit constraints among Indian firms, which fits the liquidity concern in §4.2.

I want to be precise about what this shows. My search was not exhaustive (§8), so I cannot say that such evidence does not exist. What I can say is that **it is not in the places a citizen, journalist or researcher would reasonably look**, even though the government makes claims that depend on it. The data needed already exist. RoDTEP and RoSCTL credits are issued through the customs system against shipping bills and IEC numbers (CBIC, 2021; PIB, 2021c), and firm size is recorded through Udyam registration. Linking the two would show take-up by firm size and state.

## 7. Discussion

This section takes the three lenses in turn and then addresses the strongest objection to my argument.

**Procedural design.** The schemes differ. For PLI, the absence of small firms is a straightforward design outcome. For RoDTEP and RoSCTL, eligibility is size-neutral, so any unequal access would come from procedure (audit undertakings, whole-amount transfer, tariff-line rates) and from how the schemes are renewed. This is why I find the classic distinction between design and implementation too clean. Much of what a small firm would experience as implementation is written into the design.

**Burden and capability.** The documents show learning and compliance costs that do not shrink with firm size. The 2026 changes show how instability turns a one-off learning cost into a recurring one, and the government's own reasoning in 2024 recognised this risk. Automation removes part of the burden, however. My honest conclusion is that the burden argument is plausible but not proven.

**Why this is an innovation-policy question.** The PLI scheme is mainly aimed at man-made fibre and technical textiles, while most of India's textile exports are still cotton and apparel. This suggests that the government is using export support not only to reward current exports, but to encourage firms to move into newer, higher-value areas. Offering incentives for new segments can help firms invest in machinery, skills and products they might not otherwise develop. In that sense, it is a form of innovation policy: it tries to change what firms produce and how they compete, rather than simply subsidising existing sales. The risk is that support may go to firms already able to make large investments, rather than to smaller firms trying to enter these newer markets.

Large firms receiving PLI support may create some benefits for smaller firms. Small firms can supply inputs, carry out job work, or learn from the standards and practices of larger buyers. However, if the main incentives go to large firms, the gains may stay within a few companies rather than spread across the sector. In a place such as Kolkata, small textile firms may benefit indirectly through demand for fabric, processing or stitching, but they may not receive enough support to upgrade their own technology or meet higher quality standards.

The three schemes form a policy mix (Flanagan, Uyarra and Laranja, 2011). PLI is targeted at large investment, while RoSCTL and RoDTEP are broadly available to exporters. For a small exporter, the rebate schemes may be more useful because they do not depend on meeting a high investment threshold. But PLI may pull the sector towards larger, capital-intensive production, while the rebate schemes support exporters of many sizes. The two approaches can work together, but they may not spread benefits evenly.

A further problem is the lack of take-up data by firm size. Without this, it is difficult to know whether small firms are using the schemes, whether benefits are concentrated among large exporters, or whether the schemes are changing firm behaviour. Rodrik (2004) argues that industrial policy needs monitoring and correction. If India cannot see who benefits, it cannot easily judge whether the policy mix is working or adjust it where it fails.

**An objection may be: 'is increasing access for small firms the appropriate goal?'**

India, in this case, may lack large firms. Hsieh and Olken (2014) argue small firms dominate India's manufacturing industry, with relatively few large ones. Martin, Nataraj and Harrison (2017) show that removing product reservation policies, which had protected small firms, led to growth in the affected industries. Therefore, in this case, PLI is right to encourage large firms.

I am not advocating that all government initiatives should target small firms. I believe that if the intention of a government scheme is to remain firm size neutral, as with RoDTEP and RoSCTL, then the government should be able to detect any size bias and, if it finds one, adjust the scheme to rectify it. In contrast, if the intention of a scheme is to promote large firms, as with PLI, then the impact of the scheme on other firms in the market should be assessed. Again, to assess the impact of either scheme, the government should release data on firms that adopted the schemes.

## 8. Conclusion

I'll repeat my question. **Do India's textile export incentives give small firms equal access in practice, and can the public record tell?**

In the case of the PLI scheme, access to incentives is deliberately restricted to large businesses. Therefore, small businesses have no access, and rightly so.

As for RoDTEP and RoSCTL, equal access may not be provided to small businesses, but once again, this is speculative.

In all these schemes, public records are of little help to determine this. This is the information I would like a policymaker to consider first, when formulating policies to encourage the textile industry.

**How confident I am in each finding**

| Finding | Evidence | Confidence |
|---|---|---|
| PLI excludes micro and small firms by design | PIB releases; Udyam portal limits | High |
| RoDTEP's rules carry fixed procedural costs | CBIC circulars (verbatim reproductions) | High |
| RoSCTL's rules carry similar costs | PIB releases and the 2026 notification; operating guidelines not read | Moderate |
| These costs cause unequal access | Inference from design; no take-up data | Low (hypothesis) |
| The schemes have become less predictable since 2024 | Original dataset of 27 verified rule changes | High (for the changes recorded) |
| RoDTEP is worth about 2.3% of textile export value; the 2026 cut removed about ₹118 crore of notional entitlement | Official rate schedule, UN Comtrade, RBI rates; upper bound where caps unmatched | Moderate |
| The public record does not show take-up by size or state | Official aggregate figures only; 28 web searches; no database search | Moderate to high |

**Limitations.**
- The study is desk-based.
- For RoSCTL I relied on press releases, not its operating guidelines.
- My evidence search used a general web search engine, not bibliographic databases.
- The trade data are at product level and in nominal dollars, so they cannot identify firms or causal effects.
- The West Bengal data cover cotton exports and registered factories only.
- The rule-change dataset includes only changes I could verify from an official text, so it may miss some events.
- My family's connection to the sector may bias my reading. I have tried to manage this by excluding private information and treating my starting expectation as a hypothesis.

**Implications.**
1. Publish data on take-up of schemes by firm size and location. Data already collected by Customs and Udyam can be used for this purpose.
2. Implement scheme guidelines that provide multi-year stability, as suggested by the government in 2024.
3. Reduce the cost of converting a duty credit into cash by permitting partial transfer of an e-scrip.
4. Assess the impact of the PLI scheme on smaller suppliers, whether positive or negative.

**What I would do next.**
1. Code RoSCTL from its operating guidelines.
2. Obtain DGCI&S state-of-origin data for all textile chapters and Udyam statistics for West Bengal.
3. Run a structured database search for evidence on take-up.

---

## References

Banerjee, A.V. and Duflo, E. (2014) 'Do firms want to borrow more? Testing credit constraints using a directed lending program', *Review of Economic Studies*, 81(2), pp. 572–607. doi:10.1093/restud/rdt046.

Central Board of Indirect Taxes and Customs (CBIC) (2021) *Circular No. 23/2021-Customs: implementation of the RoDTEP scheme*. Reproduced verbatim at: https://taxguru.in/?p=789287 (Accessed: 28 November 2026).

Central Board of Indirect Taxes and Customs (CBIC) (2022) *Circular No. 21/2022-Customs: amendments to the RoDTEP scheme*, 26 September. Reproduced verbatim at: https://taxguru.in/?p=836576 (Accessed: 28 November 2026).

Cohen, W.M. and Levinthal, D.A. (1990) 'Absorptive capacity: a new perspective on learning and innovation', *Administrative Science Quarterly*, 35(1), pp. 128–152. doi:10.2307/2393553.

Cohen, J. (1960) 'A coefficient of agreement for nominal scales', *Educational and Psychological Measurement*, 20(1), pp. 37–46. doi:10.1177/001316446002000104.

Directorate General of Foreign Trade (DGFT) (2024) *Appendix 4R: RoDTEP schedule for DTA exports w.e.f. 10.10.2024* (notified vide Notification No. 32/2024-25). Available at: https://content.dgft.gov.in/Website/Appendix+4R+wef+10th+October+2024.pdf (Accessed: 28 November 2026).

Directorate General of Foreign Trade (DGFT) (2025) *Changes in tariff items under RoDTEP Schedule 4R consequent to the amendment of the First Schedule to the Customs Tariff Act w.e.f. 01.05.2025* (Notification No. 10/2025-26). Available at: https://www.dgft.gov.in/CP/?opt=RoDTEP (Accessed: 28 November 2026).

Directorate General of Foreign Trade (DGFT) (2026) *Changes in tariff items under RoDTEP Schedule 4R and 4RE w.e.f. 01.05.2026*. Available at: https://content.dgft.gov.in/Changes+to+be+made+in+Appendix+4R+and+Appendix+4RE.pdf (Accessed: 28 November 2026).

Edler, J. and Fagerberg, J. (2017) 'Innovation policy: what, why, and how', *Oxford Review of Economic Policy*, 33(1), pp. 2–23. doi:10.1093/oxrep/grx001.

Flanagan, K., Uyarra, E. and Laranja, M. (2011) 'Reconceptualising the "policy mix" for innovation', *Research Policy*, 40(5), pp. 702–713. doi:10.1016/j.respol.2011.02.005.

Herd, P. and Moynihan, D.P. (2018) *Administrative burden: policymaking by other means*. New York: Russell Sage Foundation.

Howlett, M. (2011) *Designing public policies: principles and instruments*. Abingdon: Routledge.

Hsieh, C.-T. and Olken, B.A. (2014) 'The missing "missing middle"', *Journal of Economic Perspectives*, 28(3), pp. 89–108. doi:10.1257/jep.28.3.89.

Lipsky, M. (1980) *Street-level bureaucracy: dilemmas of the individual in public services*. New York: Russell Sage Foundation.

Martin, L.A., Nataraj, S. and Harrison, A.E. (2017) 'In with the big, out with the small: removing small-scale reservations in India', *American Economic Review*, 107(2), pp. 354–386. doi:10.1257/aer.20141335.

Ministry of Micro, Small and Medium Enterprises (Ministry of MSME) (n.d.) *Udyam Registration*. Available at: https://udyamregistration.gov.in/ (Accessed: 28 November 2026).

Ministry of Textiles (2026) *Notification: extension of Rebate of State and Central Taxes and Levies (RoSCTL) Scheme on export of apparel/garments and made-ups*, File No. 12015/12/2026-TTP(Pt. I), 31 March. Available at: https://www.texmin.gov.in/static/uploads/2026/03/de33c08d1b41d82c5a73a1de4501dc27.pdf (Accessed: 28 November 2026).

Moynihan, D., Herd, P. and Harvey, H. (2015) 'Administrative burden: learning, psychological, and compliance costs in citizen-state interactions', *Journal of Public Administration Research and Theory*, 25(1), pp. 43–69. doi:10.1093/jopart/muu009.

Press Information Bureau (PIB) (2021a) *Government has approved Production Linked Incentive (PLI) Scheme for Textiles*, 8 September. Available at: https://pib.gov.in/PressReleasePage.aspx?PRID=1753120 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2021b) *Government approves continuation of Rebate of State and Central Taxes and Levies (RoSCTL) on export of apparel/garments and made-ups*, 14 July. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1735380 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2021c) *Government notifies continuation of Scheme for Rebate of State and Central Taxes and Levies on export of apparel/garments and made-ups*, 13 August. Available at: https://pib.gov.in/PressReleasePage.aspx?PRID=1745519 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2024) *Cabinet approves continuation of Scheme for Rebate of State and Central Taxes and Levies for export of apparel/garments*, 1 February. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2001049 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2025a) *Ministry of Textiles notifies major amendments in PLI Scheme for Textiles to boost MMF and technical textiles sectors*, 9 October. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2176795 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2025b) *Development of textile parks under PM-MITRA* (written reply, Rajya Sabha Unstarred Question 1593), 12 December. Available at: https://pib.gov.in/PressReleasePage.aspx?PRID=2202867 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026a) *Government notifies extension of RoSCTL scheme for apparel and made-ups exports*, 1 April. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2247851 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026d) *India's export growth in FY 2026-27: strong performance, new milestones* (PIB Research explainer 160795), 14 November. Available at: https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=160795&ModuleId=3 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026e) *Global trade development*, 28 July. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2290317 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026f) *Garment exports* (written reply, Lok Sabha Unstarred Question 3864), 11 August. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2297513 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026b) *Proposal to boost export of textiles and apparels*, 13 March. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2239557 (Accessed: 28 November 2026).

Press Information Bureau (PIB) (2026c) *Status of textile and apparel manufacturing units*, 6 February. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2224408 (Accessed: 28 November 2026).

Pressman, J.L. and Wildavsky, A. (1973) *Implementation*. Berkeley: University of California Press.

Reserve Bank of India (RBI) (2026) *Handbook of Statistics on Indian Economy, Table 223: daily exchange rate of the Indian rupee*. Available at: https://rbi.org.in/scripts/PublicationsView.aspx?id=24048 (Accessed: 28 November 2026).

Reserve Bank of India (RBI) (2019) *Report of the Expert Committee on Micro, Small and Medium Enterprises*, 25 June. Mumbai: Reserve Bank of India. Available at: https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=924 (Accessed: 28 November 2026).

Rodrik, D. (2004) *Industrial policy for the twenty-first century*. Working paper. Cambridge, MA: John F. Kennedy School of Government, Harvard University.

TaxGuru (2024a) *DGFT notifies RoDTEP scheme extension and rate revisions* (reproduces DGFT Notification No. 70/2023). Available at: https://taxguru.in/?p=908850 (Accessed: 28 November 2026).

TaxGuru (2026a) *RoDTEP rates restored as Government withdraws 50% restriction* (reproduces DGFT Notification No. 66/2025-26). Available at: https://taxguru.in/?p=1033308 (Accessed: 28 November 2026).

TaxGuru (2026b) *RoDTEP scheme extended till December 31, 2026 for DTA, AA, SEZ & EOU exports* (reproduces DGFT Notification No. 41/2026-27). Available at: https://taxguru.in/dgft/rodtep-scheme-extended-december-31-2026-dta-aa-sez-eou-exports.html (Accessed: 28 November 2026).

Texprocil (n.d.) *Exports by state & district* [2023-24 data; source: DGCI&S]. Available at: https://texprocil.org/Exports_by_State_&_District.pdf (Accessed: 28 November 2026).

UN Comtrade (2026) *Annual export data, reporter India, partner World, HS chapters 50–63, 2015–2025*. Available at: https://comtradeapi.un.org (Accessed: 28 November 2026).

Zahra, S.A. and George, G. (2002) 'Absorptive capacity: a review, reconceptualization, and extension', *Academy of Management Review*, 27(2), pp. 185–203. doi:10.2307/4134351.
