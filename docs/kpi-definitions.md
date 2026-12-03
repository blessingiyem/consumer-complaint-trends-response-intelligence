# KPI Definitions and Calculations

All metrics below use the supplied 62,516-record CFPB extract unless a denominator is explicitly restricted.

| KPI | Definition / calculation | Validated result |
|---|---|---:|
| Total complaints | Count of complaint records; `Complaint_ID` is unique | 62,516 |
| Annual complaint volume | Count of records grouped by year of `Date_Submitted` | See `data/validation/validation_year.csv` |
| Monthly complaint volume | Count of records grouped by month of `Date_Submitted` | See `data/validation/validation_month.csv` |
| Product complaint count | Count of complaints grouped by `Product` | See `validation_product.csv` |
| Product complaint share | Product complaint count ÷ total complaints × 100 | Checking/savings 39.69%; credit/prepaid card 25.91% |
| Issue complaint count | Count of complaints grouped by `Issue` | Managing an account: 15,109 |
| Company response distribution | Count of records grouped by `Company_Response` | See `validation_company_response.csv` |
| Timely response rate | Count of `Yes` ÷ count of `Yes` and `No` × 100 | 58,619 ÷ 61,022 = 96.06% |
| In-progress complaints | Count where `Company_Response` = `In progress` | 1,494 |
| Average forwarding days | Mean of `Forwarding_Days` | 1.225 days (approximately) |
| Median forwarding days | Median of `Forwarding_Days` | 0 days |
| Long forwarding cases | Count where `Forwarding_Days` > 30 | 435 |
| Same-day forwarding | Count where `Forwarding_Days` = 0 | 49,634 (79.39%) |
| Year-over-year change | (Current full-year count − previous full-year count) ÷ previous full-year count × 100 | 2019 −10.12%; 2020 +26.39%; 2021 +24.68%; 2022 +16.18% |

## Timely-response denominator

The timely-response rate excludes 1,494 records whose timely-response field is not recorded because the complaint is marked `In progress`. The denominator is therefore 61,022, not 62,516. Missing values are not treated as untimely.

## Forwarding interval

`Forwarding_Days = Date_Received − Date_Submitted` in calendar days. In this dataset, `Date_Submitted` is when the CFPB received the complaint and `Date_Received` is when the CFPB sent it to the company. This KPI must not be described as company response time.
