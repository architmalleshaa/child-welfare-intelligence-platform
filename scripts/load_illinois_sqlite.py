"""Load the verified Illinois permanency CSVs into two SQLite tables."""

import argparse
import csv
import sqlite3
from contextlib import closing
from pathlib import Path

from clean_illinois_age_csv import (
    AGE_FIELDS,
    AGE_GROUPS,
    FISCAL_YEARS,
    OUTPUT_DIR,
    PROJECT_ROOT,
    TOTAL_FIELDS,
)


DEFAULT_DATABASE = PROJECT_ROOT / "build" / "illinois_permanency.sqlite3"
INTEGER_FIELDS = {"fiscal_year", "children_entering_care", "children_reaching_permanency"}

# A primary key is the column or combination of columns that identifies a row.
AGE_GROUP_TABLE = """
CREATE TABLE IF NOT EXISTS illinois_age_groups (
    fiscal_year INTEGER NOT NULL,
    age_group TEXT NOT NULL,
    children_entering_care INTEGER NOT NULL CHECK (children_entering_care > 0),
    children_reaching_permanency INTEGER NOT NULL
        CHECK (children_reaching_permanency BETWEEN 0 AND children_entering_care),
    published_permanency_rate TEXT NOT NULL,
    PRIMARY KEY (fiscal_year, age_group)
)
"""

YEARLY_TOTAL_TABLE = """
CREATE TABLE IF NOT EXISTS illinois_yearly_totals (
    fiscal_year INTEGER NOT NULL PRIMARY KEY,
    children_entering_care INTEGER NOT NULL CHECK (children_entering_care > 0),
    children_reaching_permanency INTEGER NOT NULL
        CHECK (children_reaching_permanency BETWEEN 0 AND children_entering_care),
    published_permanency_rate TEXT NOT NULL
)
"""

# Each question mark is a slot that SQLite fills with one value from the CSV.
INSERT_AGE_GROUP = """
INSERT INTO illinois_age_groups (
    fiscal_year, age_group, children_entering_care,
    children_reaching_permanency, published_permanency_rate
) VALUES (?, ?, ?, ?, ?)
"""

INSERT_YEARLY_TOTAL = """
INSERT INTO illinois_yearly_totals (
    fiscal_year, children_entering_care,
    children_reaching_permanency, published_permanency_rate
) VALUES (?, ?, ?, ?)
"""


def read_csv(path, fields):
    """Read CSV values in column order and convert the year and counts to integers."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != list(fields):
            raise ValueError(f"{path.name} has unexpected column headings.")

        rows = []
        for row in reader:
            if None in row or any(value is None or not value.strip() for value in row.values()):
                raise ValueError(f"{path.name}, line {reader.line_num}, has missing or extra values.")
            try:
                values = tuple(
                    int(row[field]) if field in INTEGER_FIELDS else row[field] for field in fields
                )
            except ValueError as error:
                raise ValueError(f"{path.name}, line {reader.line_num}, needs whole numbers.") from error
            rows.append(values)
        return rows


def check_snapshot_keys(age_rows, yearly_totals):
    """Confirm that both CSVs cover exactly the agreed years and age groups."""
    expected_age_keys = {(year, group) for year in FISCAL_YEARS for group in AGE_GROUPS}
    actual_age_keys = {(row[0], row[1]) for row in age_rows}
    if len(age_rows) != len(expected_age_keys) or actual_age_keys != expected_age_keys:
        raise ValueError("The age-group CSV needs one row per fiscal year and age group.")

    expected_total_keys = set(FISCAL_YEARS)
    actual_total_keys = {row[0] for row in yearly_totals}
    if len(yearly_totals) != len(expected_total_keys) or actual_total_keys != expected_total_keys:
        raise ValueError("The statewide CSV needs one total per fiscal year.")


def load_database(path, age_rows, yearly_totals):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as database, database:
        # Treat both table updates as one transaction so they succeed or roll back together.
        database.execute("BEGIN IMMEDIATE")
        database.execute(AGE_GROUP_TABLE)
        database.execute(YEARLY_TOTAL_TABLE)

        # Refresh the two project tables on each run so rows do not accumulate.
        database.execute("DELETE FROM illinois_age_groups")
        database.execute("DELETE FROM illinois_yearly_totals")
        database.executemany(INSERT_AGE_GROUP, age_rows)
        database.executemany(INSERT_YEARLY_TOTAL, yearly_totals)

        age_count = database.execute("SELECT COUNT(*) FROM illinois_age_groups").fetchone()[0]
        total_count = database.execute("SELECT COUNT(*) FROM illinois_yearly_totals").fetchone()[0]
        if (age_count, total_count) != (len(age_rows), len(yearly_totals)):
            raise ValueError("The database row counts do not match the CSV row counts.")
        return age_count, total_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=DEFAULT_DATABASE, help="SQLite output path.")
    args = parser.parse_args()

    try:
        age_rows = read_csv(OUTPUT_DIR / "illinois_age_groups.csv", AGE_FIELDS)
        yearly_totals = read_csv(OUTPUT_DIR / "illinois_yearly_totals.csv", TOTAL_FIELDS)
        check_snapshot_keys(age_rows, yearly_totals)
        age_count, total_count = load_database(args.database, age_rows, yearly_totals)
    except (OSError, ValueError, csv.Error, sqlite3.Error) as error:
        parser.exit(status=1, message=f"SQLite load failed: {error}\n")

    print(f"Database: {args.database}")
    print(f"Loaded {age_count} age-group rows and {total_count} statewide yearly totals.")


if __name__ == "__main__":
    main()
