# Illinois foster care permanency by age

**Children ages 0–2 had the lowest 12-month permanency rate in five of seven Illinois fiscal years from FY2018 through FY2024.** Ages 12–17 had the lowest rate in FY2021 and FY2023.

[Three-slide briefing](presentation/illinois-permanency-brief.pdf) · [Business requirements](business-requirements.md) · [Illinois research brief](illinois-research-brief.md) · [Validation results](docs/data-validation.md)

This independent analysis uses public Illinois Department of Children and Family Services (DCFS) data. It helps a permanency program manager decide which age groups warrant closer review. Each year refers to when children entered care. The rate measures the share of eligible entrants who left care through reunification, adoption or guardianship within 12 months.

## Where to start a review

![Power BI chart comparing Illinois permanency rates for four age groups across seven entry years](power-bi/illinois-permanency-preview.png)

Start with ages 0–2 because the pattern recurred. Review the two exceptions separately. In FY2021 the two lowest rates were nearly tied. A case review could examine when families received services, when permanency plans changed and when hearings occurred. Aggregate counts cannot establish the cause of a difference.

| Entry year | Ages 0–2 | Ages 12–17 | Difference in displayed rates |
| --- | ---: | ---: | ---: |
| FY2021 | 16.6% | 16.5% | 0.1 percentage point |
| FY2023 | 15.4% | 14.0% | 1.4 percentage points |

The public Power BI preview is static. The [viewing guide](power-bi/viewing-guide.md) explains how to check the chart against the data. [Presentation formats](presentation/viewing-guide.md) · [Program review brief](presentation/story.md)

## Trace one result

In FY2023, **345 of 2,247** eligible children ages 0–2 reached permanency within 12 months. Dividing the counts gives **15.4%** after rounding. The statewide figure across all four groups was **17.1%** (960 of 5,619).

| Evidence | Where to look |
| --- | --- |
| [Illinois source CSV](data/raw/ind3g_age_.csv#L28) | Line 28 contains both counts and the published percentage. |
| [SQL export](data/processed/illinois_age_group_rates.csv) | The FY2023 row for ages 0–2 stores the displayed rate as a decimal, `0.154`. |
| [Excel reconciliation](excel/illinois_permanency_reconciliation.xlsx) | The **Rate Checks** sheet compares both counts and the rate on row 26. All 28 comparisons passed. |

## Source and scope

The repository includes the saved July 5, 2026 extract of the Illinois Age Group table for *Permanency in 12 Months for Children Entering Substitute Care*, published by the University of Illinois Children and Family Research Center. It contains statewide counts from the Illinois Department of Children and Family Services Enterprise Data Warehouse. The saved extract marks FY2025 as incomplete. The live table may show revised values. Use the saved CSV to reproduce this report. [Published indicator and methodology](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu) · [Saved source CSV](data/raw/ind3g_age_.csv)

## Reproduce the analysis

Run these commands from the repository root with Python 3.9+ and the SQLite command line (3.25+ for window functions). Python uses only the standard library.

```bash
python3 scripts/clean_illinois_age_csv.py
python3 scripts/load_illinois_sqlite.py
sqlite3 -readonly -header -column build/illinois_permanency.sqlite3 < sql/lowest_permanency_age_groups.sql
sqlite3 -batch -bail -readonly -header -csv build/illinois_permanency.sqlite3 < sql/export_age_group_permanency_rates.sql > build/rates.csv
cmp build/rates.csv data/processed/illinois_age_group_rates.csv
```

Python checks four age groups against each of seven [yearly totals](data/processed/illinois_yearly_totals.csv) and stores the totals separately to prevent double counting. The [ranking query](sql/lowest_permanency_age_groups.sql) compares rates before rounding and retains ties. The final command checks the regenerated export against the published file on macOS or Linux. Identical files produce no output.

[Data model and database choice](docs/data-design.md) · [Cleaned age groups](data/processed/illinois_age_groups.csv) · [Export SQL](sql/export_age_group_permanency_rates.sql)
