# Data design and database decision

## Why SQLite

The report uses a dated Illinois snapshot with 28 age-group rows and seven published yearly totals. One person rebuilds it from the repository. SQLite fits that workload because the database lives in one local file, Python can load it with its built-in SQLite module, and reviewers can rerun the SQL without maintaining a database server. Primary keys protect the two tables from duplicate rows, and the loader refreshes both tables in one transaction. [SQLite use cases](https://www.sqlite.org/whentouse.html) · [SQLite loader](../scripts/load_illinois_sqlite.py)

| Option | How it would fit this project | Tradeoff |
| --- | --- | --- |
| SQLite | Store two tables in a local file and run the checks and export in SQL. | Simple to rebuild. SQLite allows one writer per database file at a time, and the Power BI report uses a separate CSV import. [SQLite use cases](https://www.sqlite.org/whentouse.html) |
| DuckDB | Query CSV or Parquet directly with SQL, or load those files into tables. | Useful if analysis expands to many files. It would add a tool to this small pipeline. The source reconciliation would still be necessary. [DuckDB file import](https://duckdb.org/docs/data/overview) |
| PostgreSQL | Run a database server that multiple analysts and applications can connect to. | Useful for shared access and concurrent work. A server or managed service adds provisioning, access management, and upkeep. [PostgreSQL architecture](https://www.postgresql.org/docs/current/tutorial-arch.html) |

Shared, frequently refreshed data with several writers would justify revisiting the database choice. For the current snapshot, a change in the publisher’s data calls for a deliberate rebuild and report update.

## What the data represents

| Table | What one row represents | Key |
| --- | --- | --- |
| `illinois_age_groups` | One published age group in one Illinois entry fiscal year. | `fiscal_year` and `age_group` together |
| `illinois_yearly_totals` | One published `ALL CHILDREN` total for that fiscal year in the age-group table. | `fiscal_year` |

Both tables store the entrant count, the count reaching permanency within 12 months, and the published rate. The yearly total covers children with a valid age-group value. It provides a check on the four age groups and stays separate from the 28 chart rows. To combine groups, divide the sum of the permanency counts by the sum of the entrant counts. [Illinois indicator notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

## How the report is built and checked

1. Preserve the original July 5, 2026 Illinois CSV. The Python script fills down the fiscal year, converts the counts, and checks that the four age groups add to the published totals. It writes two cleaned CSVs for FY2018–FY2024.
2. Load both cleaned CSVs into SQLite. One SQL query ranks the age groups within each year before rounding. A separate query exports the two counts and the rate for each fiscal year and age group.
3. Reconcile the SQL export in Excel against the original published counts and percentages. The workbook matches rows by fiscal year and age group.
4. Import the verified CSV into Power BI from a fixed GitHub commit. The Power BI measure divides the summed permanency count by the summed entrant count in the selected year and age group. The saved report’s data table matched the export on both counts for every row and on all 28 rates to one decimal place as percentages. [Exact Power BI source CSV](https://github.com/architmalleshaa/child-welfare-intelligence-platform/blob/f5fe498f8153c6502896cb3296cb5a2ee7609d5b/data/processed/illinois_age_group_rates.csv) · [Validation evidence](data-validation.md) · [Viewing guide](../power-bi/viewing-guide.md)

## Illinois system context

Illinois’ technology department lists z/OS and z/VM among its hosted mainframe operating systems. The Illinois DCFS 2020–2024 plan describes the Child and Youth Centered Information System (CYCIS) as an IMS mainframe system that supplied some placement and legal data for federal foster-care reporting. These sources describe state hosting and historical agency systems. The documented starting point for this project is the public CFRC table derived from the DCFS Enterprise Data Warehouse. [Illinois mainframe hosting](https://doit.illinois.gov/services/catalog/hosting/ah-process.html) · [Illinois DCFS historical plan](https://www2.illinois.gov/dcfs/xxaboutus/newsandreports/Documents/2020-2024_Child_and_Family_Services_Plan.pdf#page=42) · [CFRC source notes](https://cfrc.illinois.edu/data-center-tables.php?met=ind3g#age_menu)

## Data handling and refresh

The pipeline uses publicly released counts grouped by age and fiscal year. The source, export, and report contain no child-level records or case identifiers. AFCARS and NCANDS provide published federal context in the research brief. The Illinois table supplies all counts and rates for the chart. The public repository contains a static Power BI preview. Live report access follows Power BI workspace permissions. [Research brief](../day-1-stage-1-illinois-research-brief.md)

Keep the checked extract and report input together as a release. For a later extract, review changes to the definitions and completeness flags, compare overlapping fiscal years with this snapshot, and rerun the count and rate checks. Update the Power BI input to the new verified commit and check the report again before releasing a replacement preview.
