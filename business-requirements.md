# Illinois Foster Care Permanency Business Requirements

This draft defines the first reporting requirement for the Child Welfare Intelligence Platform, an independent portfolio project. The intended reader is an Illinois Department of Children and Family Services (DCFS) permanency program manager deciding which age groups’ outcomes to review more closely.

## Stakeholder discovery

During early discovery, I spoke informally with a child and adolescent psychiatrist about the proposed analysis. The initial idea covered several outcomes, including entries, exits, reunification, and permanency. The conversation helped focus the research on an Illinois-specific question.

| Feedback from the conversation | How it shaped the requirements |
| --- | --- |
| Learn how children enter and leave care from Illinois agency materials before choosing a measure. | The research brief maps the Illinois process. The report measures the share of children entering care who reached permanency within 12 months. |
| Start with a documented problem that is specific to the state. | Illinois reports helped narrow the scope to one program decision. The report compares timely permanency rates to help a program manager identify age groups for closer review. |
| Placement options and service needs vary by state and age. | The report compares the four published age groups within Illinois across seven complete state fiscal years. The rates show where differences recur. Investigating the reasons would require additional evidence about placements, services, and case circumstances. |

The consultation guided the research and scope. Public Illinois sources provide the workflow evidence, measure definition, and counts. [Illinois research brief](day-1-stage-1-illinois-research-brief.md)

## Report scope

The report must show how the four published age groups (0–2, 3–5, 6–11, and 12–17) compare in **Illinois state fiscal years 2018 through 2024**. Each fiscal year runs from July 1 through June 30 and refers to when children entered care. A qualifying exit can occur in the next fiscal year if it falls within 12 months of entry. [Illinois permanency indicator notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

Both counts come from the Illinois Age Group table published by the University of Illinois Children and Family Research Center (CFRC) using DCFS data. The project uses the saved July 5, 2026 snapshot, which marks FY2025 incomplete. Use the saved CSV for reproducible checks because the live table may show different values. Federal results provide background in the research brief. [Saved Illinois Age Group CSV](data/raw/ind3g_age_.csv) · [Illinois research brief](day-1-stage-1-illinois-research-brief.md)

Each row represents the published totals for one fiscal year and one age group. CFRC’s `ALL CHILDREN` total on the Age Group tab covers children with a valid age value. The cleanup uses those seven yearly totals to validate the age-group counts. The chart and ranking use the four age groups. [CFRC notes on totals](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu) · [Validation notes](docs/data-validation.md)

## Define 12-month permanency

| Measure | Definition |
| --- | --- |
| Entrants (denominator) | The number of eligible children who entered substitute care in that fiscal year and age group. CFRC excludes youth who enter at age 18 or older and periods of DCFS legal custody lasting seven days or fewer. |
| Permanency exits (numerator) | The number of children in that entry group who left substitute care through reunification, adoption, or guardianship within 12 months of entry. A child who turns 18 in care and exits to permanency at age 18 is excluded from this count. |
| 12-month permanency rate | The permanency exit count divided by the entrant count, displayed as a percentage to one decimal place. |

CFRC measures time in care using the period the child is in DCFS legal custody during an open child placement case. [Illinois indicator notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

For each fiscal year, rank the four age groups by the rate calculated from the two counts before rounding. Keep every group tied for the lowest rate. Recurring low rates help the program manager prioritize age groups for review. Explaining those differences requires additional evidence. [Ranking SQL](sql/lowest_permanency_age_groups.sql)

## Acceptance checks

1. Open **Illinois Foster Care Permanency by Age**. Hover over a year to see the rate and both counts for the age groups. Select **More options (…) → Show as a table** to view the full set of values. [Power BI viewing guide](power-bi/viewing-guide.md)
2. Check that the report contains **28 unique fiscal year and age group pairs**, four per year for FY2018–FY2024. Match both counts for every pair to the verified export and the saved Illinois table. [Checked CSV](data/processed/illinois_age_group_rates.csv) · [Excel reconciliation](excel/illinois_permanency_reconciliation.xlsx)
3. Divide permanency exits by entrants. For all 28 pairs, confirm that the report, the calculated rate, and the published rate agree to one decimal place as percentages. [Saved report check](docs/data-validation.md#saved-power-bi-report-check)

For FY2023 ages 0–2, the report must show **2,247 entrants**, **345 permanency exits**, and **15.4%**. Use row 26 on Excel’s **Rate Checks** sheet to trace both counts and the percentage. [FY2023 validation example](docs/data-validation.md#excel-reconciliation)
