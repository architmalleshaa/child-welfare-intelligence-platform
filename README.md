# Child Welfare Intelligence Platform

Which age groups had the lowest rates of reaching permanency within 12 months of entering Illinois foster care, and did the pattern repeat across state fiscal years 2018–2024?

## Source data

The repository includes the saved July 5, 2026 extract of the Illinois Age Group table for *Permanency in 12 Months for Children Entering Substitute Care*, published by the University of Illinois Children and Family Research Center. It contains statewide counts from the Illinois Department of Children and Family Services Enterprise Data Warehouse. The source marks FY2025 as incomplete. The live table may display a newer extract. [Published indicator and methodology](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu) · [Saved source CSV](data/raw/ind3g_age_.csv)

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
| [Yearly totals](data/processed/illinois_yearly_totals.csv) | 7 | The published statewide total for one Illinois fiscal year. |

## Project requirements

[Business requirements](business-requirements.md) · [Illinois research brief](day-1-stage-1-illinois-research-brief.md)
