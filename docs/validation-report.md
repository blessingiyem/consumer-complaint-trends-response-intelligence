# Validation and Testing Report

## Independent numerical validation

The preparation package includes aggregated Python reference outputs for monthly and annual complaint volumes, product and issue counts, company/public response categories, timely-response values, product-versus-issue combinations, forwarding bands and forwarding days by product. These are stored in `data/validation/`.

Key totals reconcile to **62,516** records:

- Product counts sum to 62,516.
- Company-response categories sum to 62,516.
- Timely-response categories sum to 62,516 (58,619 Yes; 2,403 No; 1,494 Not recorded).
- Forwarding bands sum to 62,516 (49,634; 5,575; 4,864; 2,008; 435).
- Annual counts sum to 62,516.

The timely-response rate is calculated only from valid Yes/No records: 58,619 / (58,619 + 2,403) = **96.06%**.

## Preparation-script assertions

The Python preparation script checks that complaint IDs are unique, no duplicate rows exist, forwarding intervals are complete and non-negative, and every missing timely-response value corresponds to a company-response status of `In progress`.

## Tableau interactive testing

**Test status: Passed — manually tested and confirmed by the analyst on 3 December 2026.**

The analyst confirmed the following six checks:

1. Product filter updates the dashboard and expected complaint total.
2. Year filter updates the dashboard and expected annual total.
3. State filter updates the relevant KPIs and charts.
4. Filters were checked across all four dashboards.
5. Chart tooltips display relevant information.
6. Resetting filters restores the overall total of 62,516.

This section records the analyst's confirmation; individual screenshots of each test were not retained as separate evidence.

## Dashboard inventory

- Executive Complaint Overview
- Product and Issue Analysis
- Company Response Analysis
- Complaint Timeline Analysis

## Remaining publication checks

Before final submission, verify that the `.twbx` opens from the saved local copy, publish the workbook to Tableau Public, capture one screenshot per dashboard, and add the Tableau Public URL to the README.
