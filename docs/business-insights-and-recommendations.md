# Business Insights and Recommendations

## Evidence-based insights

1. **Checking and savings accounts lead complaint volume.** They account for 24,814 complaints (39.69%). Credit and prepaid cards contribute another 16,197 (25.91%). Together, these two product groups account for 41,011 complaints (65.60%).
2. **Managing an account is the most frequently reported issue.** It appears in 15,109 records (24.17% of all complaints), making it a priority area for deeper root-cause analysis.
3. **Complaint volumes rose substantially between 2019 and 2022.** Annual volume increased from 7,075 to 12,953, a rise of 83.08%. Annual counts for 2017 and 2023 are partial-year figures and are not used for direct full-year comparisons.
4. **The recorded timely-response rate is high among eligible records.** 58,619 of 61,022 records with an explicit Yes/No value are marked Yes (96.06%). This is a dataset classification, not an independent assessment of response quality or consumer satisfaction.
5. **Most complaints were forwarded to the company on the same day.** 49,634 records (79.39%) have a zero-day CFPB forwarding interval. The overall mean is approximately 1.225 days and the median is zero.
6. **A small group of complaints experienced long forwarding intervals.** 435 records (0.70%) took more than 30 days to be forwarded. The longest observed interval is 275 days. The 31+ day threshold is an analytical grouping, not a regulatory benchmark.
7. **Closure with explanation is the dominant recorded company-response category.** It accounts for 41,044 records (65.65%), followed by closure with monetary relief (14,697; 23.51%) and non-monetary relief (5,273; 8.43%). These labels do not prove that the consumer considered the outcome satisfactory.
8. **Forwarding intervals vary by product, but low-volume groups need caution.** Student loans have the highest observed product-level mean (about 2.13 days) but only 39 complaints. Debt collection has a mean of about 1.64 days and includes the maximum interval of 275 days. These averages should be interpreted with their sample sizes.

## Actionable recommendations

1. **Prioritise high-volume products for service reviews.** Begin with checking/savings accounts and credit/prepaid cards; break down their leading issues and monitor them monthly.
2. **Investigate account-management complaints.** Review the most common sub-issues under `Managing an account` and work with relevant operational teams to identify recurring process or communication breakdowns.
3. **Introduce forwarding-delay exception monitoring.** Review complaints exceeding 30 forwarding days, investigate the longest delays and monitor the 31+ day band over time. Treat this as an internal analytical flag, not a regulatory breach threshold.
4. **Monitor in-progress cases separately.** Track the 1,494 records marked `In progress`; do not classify their missing timely-response indicators as failures. Use a separate pending-case view and update the timeliness denominator when valid outcomes become available.
5. **Improve completeness of complaint classifications.** Investigate the 10,858 missing sub-issue values and 2,175 missing public-response values. Preserve `Not recorded` rather than inferring values, and report completeness alongside category analysis.

## Limitations

The dataset contains complaint records, not customer or transaction denominators. The analysis therefore compares counts and shares of reported complaints, not the likelihood of a customer experiencing a problem. It does not contain full complaint narratives, independently verified misconduct, customer satisfaction measures or the company's actual resolution duration. The CFPB forwarding interval must not be confused with company response time. 2017 and 2023 are partial reporting years.
