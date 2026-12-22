# Program review brief

## Audience and decision

The intended reader is an Illinois DCFS permanency program manager. The report helps that manager choose which age groups to review more closely for timely permanency. [Business requirements](../business-requirements.md)

## Main message

In the saved Illinois age-group table, children ages 0 to 2 had the lowest 12-month permanency rate in five of seven entry fiscal years from FY2018 through FY2024. Ages 12 to 17 had the lowest rate in FY2021 and FY2023. These repeated differences make the two groups useful starting points for a closer program review. [Ranking query](../sql/lowest_permanency_age_groups.sql) · [Checked rates](../data/processed/illinois_age_group_rates.csv)

## Supporting evidence

- One line chart compares the four age groups for each of the seven years. [Power BI preview](../power-bi/illinois-permanency-preview.png)
- For FY2023 ages 0 to 2, 345 of 2,247 entrants reached permanency within 12 months. Dividing 345 by 2,247 gives 15.4% after rounding to one decimal place. The original Illinois CSV, SQL export, Excel reconciliation, and saved Power BI report agree on this point. [Original Illinois CSV](../data/raw/ind3g_age_.csv) · [Validation notes](../docs/data-validation.md)

## Decision and limit

The manager could prioritize a case review for ages 0 to 2 and investigate the two years in which ages 12 to 17 had the lowest rate. A case review could examine permanency plans, service access, and court timelines. The age-group totals show where outcomes differed. They do not show which case circumstances caused the differences. [Illinois workflow research](../illinois-research-brief.md)
