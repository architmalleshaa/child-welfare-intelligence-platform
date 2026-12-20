# Child Welfare Intelligence Platform

Which age groups had the lowest rates of reaching permanency within 12 months of entering Illinois foster care, and did the pattern repeat across state fiscal years 2018–2024?

This independent portfolio analysis uses published Illinois counts to help a permanency program manager choose age groups for closer review.

## Start with the presentation

Open the [three-slide PDF](presentation/illinois-permanency-brief.pdf) for the business question, chart, and suggested review. The [interactive slides](presentation/index.html) are available after downloading the repository. [Two-minute viewing guide](presentation/viewing-guide.md)

The chart shows ages **0 to 2** had the lowest rate in five of seven years. Trace one point with **FY2023 ages 0 to 2**: 345 of 2,247 entrants reached permanency within 12 months, and **345 ÷ 2,247 = 15.4%** after rounding. [Original Illinois CSV](data/raw/ind3g_age_.csv) · [Verified SQL export](data/processed/illinois_age_group_rates.csv) · [Excel reconciliation](excel/illinois_permanency_reconciliation.xlsx)

These age-group counts show where outcomes differed. Understanding why requires case-level evidence about planning, services, and court timelines. [Business requirements](business-requirements.md) · [Presentation story](presentation/story.md)

## Power BI report

![Power BI line chart showing 12-month permanency rates for four Illinois foster care age groups across FY2018–FY2024](power-bi/illinois-permanency-preview.png)

The saved report was checked against the verified CSV for all 28 fiscal year and age group pairs. The viewing guide shows how to trace a chart point back to the two counts behind it. [Viewing guide](power-bi/viewing-guide.md)

## Source data

The repository includes the saved July 5, 2026 extract of the Illinois Age Group table for *Permanency in 12 Months for Children Entering Substitute Care*, published by the University of Illinois Children and Family Research Center. It contains statewide counts from the Illinois Department of Children and Family Services Enterprise Data Warehouse. The saved extract marks FY2025 as incomplete. The live table may show revised values. Use the saved CSV to reproduce this report. [Published indicator and methodology](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu) · [Saved source CSV](data/raw/ind3g_age_.csv)

## Check the source CSV

Run the preview script from the repository folder.

```bash
python3 scripts/preview_illinois_age_csv.py
```

The script skips the two heading rows and displays the first data row. The count `2,371` should stay in one cell even though it contains a comma.

```text
['2018', '0 to 2', '2,371', '309', '13.0%']
```

The five cells are the Illinois fiscal year, age group, number entering care, number reaching permanency within 12 months, and published rate.

## Clean and verify the CSV

Run the cleanup with Python 3.9 or later. It uses the built-in CSV tools.

```bash
python3 scripts/clean_illinois_age_csv.py
```

The script carries fiscal years across blank cells, selects the four age groups for FY2018–2024, and converts the two counts to whole numbers. It checks the published rates and both counts against the source totals before writing the results. [Validation results](docs/data-validation.md)

| Dataset | Rows | What one row represents |
| --- | ---: | --- |
| [Age groups](data/processed/illinois_age_groups.csv) | 28 | One age group in one Illinois fiscal year. |
| [Yearly totals](data/processed/illinois_yearly_totals.csv) | 7 | The published statewide total for children with a valid age-group value in one Illinois fiscal year. |

## Load the verified data into SQLite

Run the loader from the repository folder. Python's built-in SQLite tools create the database at `build/illinois_permanency.sqlite3`. Keeping both tables in one local file suits this historical snapshot. [Database choice and reporting flow](docs/data-design.md)

```bash
python3 scripts/load_illinois_sqlite.py
```

| Table | Primary key |
| --- | --- |
| `illinois_age_groups` | `fiscal_year` and `age_group` together |
| `illinois_yearly_totals` | `fiscal_year` |

The loader refreshes both tables in one transaction. If a load fails, SQLite can roll back the refresh. You can run it again with the same CSVs and get the same rows.

Open the database and check the row counts and the rate for the FY2023 total in the published age-group table.

```bash
sqlite3 -readonly build/illinois_permanency.sqlite3
```

```sql
SELECT COUNT(*) FROM illinois_age_groups;
SELECT COUNT(*) FROM illinois_yearly_totals;

SELECT fiscal_year,
       children_entering_care,
       children_reaching_permanency,
       ROUND(100.0 * children_reaching_permanency / children_entering_care, 1)
           AS calculated_rate_pct
FROM illinois_yearly_totals
WHERE fiscal_year = 2023;
```

The expected counts are 28 age-group rows and seven statewide yearly totals. The FY2023 total in the published age-group table gives a rate of 17.1%.

## Find the lowest permanency rates by year

Run the SQLite loader above before running this query from the repository folder.

```bash
sqlite3 -readonly -header -column build/illinois_permanency.sqlite3 < sql/lowest_permanency_age_groups.sql
```

The query divides the number reaching permanency within 12 months by the number entering care. It compares the four age groups within each fiscal year and keeps every group tied for the lowest rate. It ranks using the calculated rates before rounding and shows the rates to one decimal place. Each result includes both source counts and the number of years in which that group had the lowest rate. [Ranking SQL](sql/lowest_permanency_age_groups.sql)

In this extract, ages **0 to 2** had the lowest rate in five years (FY2018–2020, FY2022, and FY2024). Ages **12 to 17** had the lowest rate in two years (FY2021 and FY2023).

## Export verified rates for Power BI

Run the SQLite loader before exporting. From the repository folder, run this command to regenerate the CSV.

```bash
sqlite3 -batch -bail -readonly -header -csv build/illinois_permanency.sqlite3 < sql/export_age_group_permanency_rates.sql > data/processed/illinois_age_group_rates.csv
```

The export contains one row per Illinois fiscal year and age group, with the two source counts and the calculated rate. The rate is stored as a decimal, so a value of `0.154` displays as **15.4%** when formatted as a percentage with one decimal place. [Power BI input CSV](data/processed/illinois_age_group_rates.csv) · [Export SQL](sql/export_age_group_permanency_rates.sql)

All 28 age-group rows reconcile to the original Illinois CSV on the two counts and the published rate at one decimal place. For FY2023 ages 0 to 2, the export preserves **2,247** entering care and **345** reaching permanency within 12 months. [Validation results](docs/data-validation.md)

## Reconcile the SQL export in Excel

Open the workbook to see how the original Illinois table and the SQL export were matched by fiscal year and age group. Excel independently recalculated the rate from the published counts. All 28 age-group rows matched on both counts and the rate to one decimal place. [Excel workbook](excel/illinois_permanency_reconciliation.xlsx) · [Excel validation results](docs/data-validation.md#excel-reconciliation)

## Project requirements

[Business requirements](business-requirements.md) · [Illinois research brief](day-1-stage-1-illinois-research-brief.md) · [Data design](docs/data-design.md)
