# Consumer Complaint Trends and Response Intelligence Platform

**Analyst:** Blessing Iyem  
**Programme:** AnalystLab Africa Experience Lab — Week 4  
**Track:** Data Analytics  
**Institution analysed:** Bank of America  
**Data provider:** Consumer Financial Protection Bureau (CFPB)  
**Reporting period:** 1 May 2017 – 28 August 2023  
**Tools:** Tableau, Python, pandas, Excel

## Project overview

This project analyses 62,516 consumer complaint records relating to Bank of America. It develops an interactive Tableau dashboard to monitor complaint volumes, compare financial products and reported issues, examine recorded company-response categories, and analyse the time between CFPB receipt and forwarding to the company.

The analysis is descriptive. A consumer complaint represents an issue reported by a consumer; it does not independently establish misconduct, a regulatory violation, or the quality of a company's resolution.

## Dashboard pages

1. **Executive Complaint Overview** — total complaints, timely-response rate, average forwarding interval, in-progress complaints, monthly trend and product distribution.
2. **Product and Issue Analysis** — top issues and sub-issues, sub-product distribution and product-versus-issue heatmap.
3. **Company Response Analysis** — company response categories, timely versus untimely responses, in-progress complaints and public-response categories.
4. **Complaint Timeline Analysis** — monthly and annual complaint trends, forwarding-interval distribution, average forwarding days by product and long-forwarding cases by product.

## Headline findings

- **62,516** complaints were included in the analysis.
- Checking or savings accounts represented **39.69%** of complaints; credit or prepaid cards represented **25.91%**. Together they represented **65.60%**.
- Managing an account was the most frequently recorded issue (**15,109 complaints; 24.17%**).
- **96.06%** of records with a Yes/No timely-response value were marked Yes (58,619 of 61,022 eligible records).
- The mean CFPB forwarding interval was **1.225 days**; the median was **0 days**.
- **79.39%** of complaints were forwarded on the same day (49,634 records).
- **435** complaints had a forwarding interval greater than 30 days.
- Annual complaint volume increased from 7,075 in 2019 to 12,953 in 2022 (**83.08%**). 2017 and 2023 are partial years and are not used for like-for-like year-over-year comparisons.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── .gitignore
├── scripts/
│   └── prepare_data.py
├── data/
│   ├── README.md
│   └── validation/             # Aggregated validation outputs; no row-level complaint extract
├── docs/
│   ├── business-insights-and-recommendations.md
│   ├── data-quality-report.md
│   ├── kpi-definitions.md
│   ├── validation-report.md
│   └── presentation-outline.md
├── tableau/
│   └── README.md                # Packaged Tableau workbook included
└── screenshots/
    └── README.md                # Four dashboard screenshots included
```

## Reproducing the data preparation

1. Obtain the supplied `Consumer_Complaints.xlsx` source workbook and keep it outside the public repository if it contains fields you do not need to publish.
2. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```
3. Run the preparation script from the project root:

   ```bash
   python scripts/prepare_data.py /path/to/Consumer_Complaints.xlsx
   ```

   The script writes the Tableau-ready `tableau_complaints.csv`, missing-value summary and validation aggregates beside the script. The row-level extract is excluded from this repository by `.gitignore`; aggregated validation files are included under `data/validation/`.

4. In Tableau Desktop, connect to the generated `tableau_complaints.csv` and open the packaged workbook in `tableau/` after adding it.

Dependencies: Python 3.10+ (or compatible), pandas and openpyxl.

## Data source and attribution

The project uses the CFPB consumer complaint records supplied for the AnalystLab Africa Week 4 assignment, together with the accompanying data dictionary. The supplied extract contains 62,516 records and 12 original fields. The original source workbook is preserved unchanged during preparation.

Source: Consumer Financial Protection Bureau, Consumer Complaint Database. See the [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/).

## Important definitions and limitations

- `Date submitted` is when the CFPB received the complaint.
- `Date received` is when the CFPB sent the complaint to the company.
- Their difference is the **CFPB forwarding interval**, not the company's response or resolution time.
- The timely-response percentage uses only records explicitly marked Yes or No; 1,494 records marked In progress have no timely-response value and are excluded from that denominator.
- The 31+ days forwarding band is an analytical grouping, not a regulatory threshold.
- Complaint counts are not complaint rates per customer or transaction because population and transaction denominators are unavailable.
- Missing sub-issue and public-response fields are retained as `Not recorded`, not inferred.
- 2017 and 2023 are partial reporting years.

See the `docs/` folder for the data-quality assessment, KPI definitions, validation evidence, insights and recommendations.

## Dashboard and presentation links

- **[View the interactive Tableau Public dashboards](https://public.tableau.com/app/profile/blessing.iyem/viz/BlessingIyemAnalystLabAfricaWeek4Assignment/ComplaintTimelineAnalysis)**
- [Download the Tableau workbook](tableau/Blessing%20Iyem%20AnalystLab%20Week%204%20Assignment.twbx)

### Dashboard previews

- [Executive Complaint Overview](screenshots/01%20Executive%20Complaint%20Overview.png)
- [Product and Issue Analysis](screenshots/02%20Product%20and%20Issue%20Analysis.png)
- [Company Response Analysis](screenshots/03%20Company%20Response%20Analysis.png)
- [Complaint Timeline Analysis](screenshots/04%20Complaint%20Timeline%20Analysis.png)

- Individual presentation: add the recording link or file location here after recording.

## Author

**Blessing Iyem** — Data Analytics, AnalystLab Africa Experience Lab.
