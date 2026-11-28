# Codebook: `rule_changes.csv`

An original dataset of changes to India's two textile export remission schemes, RoDTEP and RoSCTL, from 2019 to 2026. It was compiled from official notifications and Government of India press releases. Compiled on 28 November 2026.

## Inclusion rule

A change is included only if it can be verified from an official text: a Press Information Bureau (PIB) release, or the text of a DGFT or CBIC notification or circular. DGFT and CBIC texts were read in verbatim reproductions on TaxGuru, because the official servers could not be reached; the 2026 RoSCTL notification was read on the Ministry of Textiles website. Changes reported only in news or commentary are excluded.

**In scope:**
- launches;
- extensions of the scheme's period;
- changes in which exporters are covered;
- changes that apply to all rates at once;
- changes to the rules on credits and claims.

**Out of scope:** tariff-line rate revisions for individual products, and changes affecting only non-textile sectors (for example, the December 2022 addition of chemicals, pharmaceuticals and steel to RoDTEP).

## Fields

| Field | Meaning |
|---|---|
| `event_id` | `S` = RoSCTL, `D` = RoDTEP, numbered in date order |
| `scheme` | RoDTEP or RoSCTL |
| `date_issued` | Date of the notification or decision. Where only a PIB release is available, the release date. Blank if no official date is given |
| `instrument` | Notification, circular or decision, with its number where stated |
| `issuing_body` | DGFT, CBIC, Ministry of Textiles or Union Cabinet |
| `change_type` | launch, extension, extension (approval), coverage, rates or procedure |
| `applies_to` | The exporters affected |
| `effective_from` | First date the change applies to exports |
| `valid_until` | The scheme's end date as set by this change. Blank if none is stated |
| `valid_until_conditional` | `yes` if the end date may come earlier on a stated condition |
| `previous_valid_until` | The end date this change replaced, where stated |
| `summary` | What changed, in a few words, using the instrument's own terms where possible |
| `source`, `source_url`, `source_type` | Where the change was verified |

## Derived measures (`analysis/02_rule_changes.py`)

- **notice_days** = `effective_from` − `date_issued`. Negative means the change applied retrospectively.
- **lead_days** = `previous_valid_until` − `date_issued`. Zero means issued on the expiry day; negative means issued after the scheme had lapsed.
- **horizon_months** = (`valid_until` − `date_issued`) ÷ 30.44.

**Avoiding double counting.** A Cabinet approval and the notification that implements it count as one extension. The approval is dropped when a notification with the same end date exists.

## Known gaps

- I found no official text setting RoDTEP's end date between August 2021 and September 2023.
- The date of RoSCTL's extension to 31 December 2026 is not given in the official source. That row is excluded from the timing measures.
- RoSCTL notification numbers are given only where the PIB release states them.
