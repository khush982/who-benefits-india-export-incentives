# Data

## Folders

- `raw/`: untouched downloads, written by the notebook with the download date in the filename. **Not committed to git** (see `.gitignore`); re-create them by running the notebook.
- `processed/`: cleaned tables used for charts. Small derived tables may be committed with a note on their source.

## Sources

| Dataset | Provider | Access | Terms | Status |
|---|---|---|---|---|
| Annual exports by HS chapter, India (reporter), world (partner), HS 50–63 | UN Comtrade | Public API, no key needed for the preview endpoint (`comtradeapi.un.org/public/v1/preview/...`). Optional free key for the full endpoint | [UN Comtrade terms of use](https://comtradeplus.un.org/) | Done (run 28 Nov 2026) |
| State and district cotton textile exports, 2023-24 | DGCI&S data, published by Texprocil | texprocil.org (PDF) | Publisher's terms | Used in the paper (§5.2) |
| MSME size limits | Ministry of MSME, Udyam portal | udyamregistration.gov.in | Government of India terms | Used in the paper (§4.4) |
| Registered textile and apparel factories by state, 2019-20 to 2023-24 | Annual Survey of Industries, published by PIB | pib.gov.in (PRID 2224408) | Government of India terms | Used in the paper (§5.2) |

## Notes on UN Comtrade

- **Reporter data:** figures are as reported by India. Partner-reported ("mirror") figures can differ and are not used here.
- **Values:** `primaryValue` in current US dollars (FOB for exports).
- **HS chapters 50–63** together form Section XI of the Harmonized System (textiles and textile articles).
- The notebook looks up India's reporter code from Comtrade's reference file rather than hard-coding it.

## Further sources (added for the rate-schedule analysis)

| Dataset | Provider | File | Status |
|---|---|---|---|
| RoDTEP rate schedule, Appendix 4R (w.e.f. 10.10.2024) | DGFT | `raw/rodtep_appendix4r_wef_2024-10-10.pdf` → `processed/rodtep_appendix4r_*.csv` | Used in the paper (§5.3) |
| India exports by HS6, chapters 50–60, 2025 (value, net weight, quantity) | UN Comtrade | `raw/comtrade_india_textiles_hs6_X_2025.json` | Used in the paper (§5.3) |
| Daily RBI reference rates (Handbook of Statistics, Table 223) | Reserve Bank of India | `raw/rbi_handbook_table223.html` | Used in the paper (§5.3) |

