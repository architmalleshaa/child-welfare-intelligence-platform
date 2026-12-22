# Illinois permanency data validation

The pipeline uses the saved July 5, 2026 Illinois Age Group table. An initial cross-check used a separate 28-row copy prepared in Numbers. That working copy is optional and is outside the repository. The analytic years are FY2018–2024. The source marks FY2025 incomplete. [Source indicator and methodology](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

| Check | Result |
| --- | --- |
| Age-group rows | 28 of 28 expected fiscal year and age group pairs appear exactly once. |
| Manual reference | Both counts and the published rate match the Numbers CSV for all 28 pairs. |
| Statewide yearly totals | The four age groups add to the published `ALL CHILDREN` entrant count and permanency count in all seven years. |
| Published percentages | All 35 age-group and yearly rates match at one decimal place when recalculated from the two counts. |
| Reproducibility | Both output files were identical across repeated runs. |

`ALL CHILDREN` is the published yearly total for children with a valid value in the age-group breakdown. The cleanup writes it to a separate table so it can be used to check the four age groups. Percentages represent children reaching permanency within 12 months divided by children entering care. The published percentages in the output have one decimal place. [Illinois indicator notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

For example, the four FY2023 age groups sum to **5,619** children entering care and **960** reaching permanency within 12 months. Those counts match the published total, and the calculated rate rounds to **17.1%**. [Cleaned yearly totals](../data/processed/illinois_yearly_totals.csv)

The standard run verifies all 35 published rates and compares both annual count totals. To repeat the independent review with your own copy of the manually cleaned CSV, run `python3 scripts/clean_illinois_age_csv.py --reference path/to/manual-copy.csv`.

## Power BI export check

| Check | Result |
| --- | --- |
| File structure | One header and 28 unique fiscal-year and age-group rows. |
| Source counts | Both count fields match the dated Illinois CSV for all 28 rows. |
| Rates | All 28 rates recalculate from the source counts and match the published percentages to one decimal place. |
| Example | FY2023, ages 0 to 2, has 345 of 2,247 reaching permanency within 12 months. The export stores the rate as `0.154`, which displays as 15.4%. |
| Repeat run | A fresh SQLite export reproduces the same file. |

[Power BI input CSV](../data/processed/illinois_age_group_rates.csv) · [Export SQL](../sql/export_age_group_permanency_rates.sql)

## Excel reconciliation

The workbook matches the original Illinois table to the SQLite export by fiscal year and age group. A helper column on **Illinois Source** fills in fiscal years that appear only once per group of rows. The comparison covers the four age groups in FY2018–FY2024 and excludes the statewide totals and incomplete FY2025 rows.

Each of the 28 export rows matched exactly one source row. Both counts agreed across the two inputs. Excel divided the published permanency count by the published entrant count and checked the result against both published and SQL rates to one decimal place. All 28 rows passed.

To trace one result, open **Rate Checks** at row 26. For FY2023 ages 0 to 2, the source counts are **2,247** in **Illinois Source** cell C28 and **345** in D28. The recalculated rate is **15.4%**.

[Download the Excel workbook](../excel/illinois_permanency_reconciliation.xlsx)

## Saved Power BI report check

In the saved chart, **More options (…) → Show as a table** exposed the 28 fiscal year and age group pairs. All 28 entrant counts, 28 permanency counts, and 28 rates matched the verified SQL export. The report displays rates to one decimal place.

The FY2023 hover details for ages 0 to 2 showed 2,247 entering care, 345 reaching permanency, and 15.4%. Power BI can clip the bottom line of the hover panel at some browser zoom levels. The table shows the complete set. [Report preview](../power-bi/illinois-permanency-preview.png) · [Viewing guide](../power-bi/viewing-guide.md)
