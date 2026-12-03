# Data Quality and Preparation Report

## Dataset profile

- Records: **62,516**
- Original columns: **12**
- Date range: **1 May 2017 to 28 August 2023**
- Company analysed: **Bank of America**
- Candidate primary key: `Complaint ID`

## Checks and outcomes

| Check | Result | Treatment |
|---|---:|---|
| Unique complaint IDs | 62,516 | Confirmed unique |
| Duplicate rows | 0 | No rows removed |
| Missing complaint IDs | 0 | None |
| Missing submission dates | 0 | None |
| Missing forwarding dates | 0 | None |
| Missing product / issue | 0 | None |
| Missing sub-product | 7 (0.01%) | Replaced with `Not recorded` |
| Missing sub-issue | 10,858 (17.37%) | Replaced with `Not recorded` |
| Missing company public response | 2,175 (3.48%) | Replaced with `Not recorded` |
| Missing timely-response value | 1,494 (2.39%) | Replaced with `Not recorded`; not inferred as No |
| Negative forwarding intervals | 0 | None |
| Categorical whitespace | None found | String values trimmed in script |

All 1,494 missing timely-response values correspond to records whose company-response status is `In progress`. The missingness summary is provided in `data/validation/missing_values.csv`.

## Transformations

1. The original source workbook is read from its `Data` worksheet and left unchanged.
2. Columns are renamed to consistent snake-case-style names for Tableau.
3. Leading/trailing whitespace is stripped from text fields.
4. Missing `Sub_Product`, `Sub_Issue`, `Public_Response` and `Timely_Response` values are labelled `Not recorded`.
5. `Year`, `Month` and `Quarter` are derived from `Date_Submitted`.
6. `Forwarding_Days` is calculated as `Date_Received - Date_Submitted`.
7. Forwarding intervals are grouped into `0 days`, `1 day`, `2–7 days`, `8–30 days` and `31+ days`.
8. `Long_Forwarding` is True when the CFPB forwarding interval exceeds 30 days.
9. Aggregated validation CSVs are generated for annual/monthly volume, products, issues, response categories, timeliness and forwarding intervals.

## Interpretation cautions

- The forwarding interval is the time between CFPB receipt and forwarding to the company. It is not the company's response or resolution time.
- `31+ days` is an analytical band, not a regulatory or service-level threshold.
- The 2017 and 2023 reporting years are partial periods. Do not compare their annual totals directly with full years.
- The 2018 and 2023 year-over-year percentages are intentionally omitted because the prior/current comparison includes a partial year.
- Complaint counts do not measure complaint rates per customer or transaction; suitable denominators are not supplied.
- Complaints represent consumer-reported issues and do not independently prove misconduct or regulatory violations.

## Reproducibility

Run `scripts/prepare_data.py` with the supplied `Consumer_Complaints.xlsx` workbook. The script asserts unique complaint IDs, no duplicate rows, non-negative and complete forwarding intervals, and the correspondence between missing timely-response values and `In progress` records. The row-level generated extract is excluded from Git; aggregated reference outputs are included.
