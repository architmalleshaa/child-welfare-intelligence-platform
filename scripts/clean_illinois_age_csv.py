"""Clean and reconcile the saved Illinois age-group permanency table."""

import argparse
import csv
import re
from dataclasses import asdict, dataclass
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from tempfile import TemporaryDirectory


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_CSV = PROJECT_ROOT / "data" / "raw" / "ind3g_age_.csv"
FISCAL_YEARS = range(2018, 2025)
AGE_GROUPS = ("0 to 2", "3 to 5", "6 to 11", "12 to 17")
TOTAL_LABEL = "ALL CHILDREN"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
AGE_FIELDS = (
    "fiscal_year",
    "age_group",
    "children_entering_care",
    "children_reaching_permanency",
    "published_permanency_rate",
)
TOTAL_FIELDS = tuple(field for field in AGE_FIELDS if field != "age_group")
REFERENCE_HEADINGS = [
    "Illinois Fiscal Year",
    "Age Group",
    "Children Entering Care",
    "Children Reaching Permanency within 12 Months",
    "Published Permanency Rate",
]


@dataclass(frozen=True)
class SourceRow:
    fiscal_year: int
    incomplete_year: bool
    age_group: str
    entering_care: str
    reaching_permanency: str
    published_rate: str


@dataclass(frozen=True)
class CleanRow:
    fiscal_year: int
    age_group: str
    children_entering_care: int
    children_reaching_permanency: int
    published_permanency_rate: str


def read_source_rows(source_path):
    with source_path.open(encoding="utf-8-sig", newline="") as source_file:
        rows = csv.reader(source_file, strict=True)
        next(rows, None)  # Main headings
        next(rows, None)  # Count and percentage labels
        fiscal_year = None
        incomplete_year = False

        for cells in rows:
            if not any(cell.strip() for cell in cells):
                break  # A blank line separates the table from its footnote.
            if len(cells) != 5:
                raise ValueError(f"Source line {rows.line_num} must have five cells.")

            year_cell, age_group, entering, reaching, rate = (cell.strip() for cell in cells)
            if year_cell:
                incomplete_year = year_cell.endswith("*")
                year_text = year_cell.removesuffix("*").strip()
                if len(year_text) != 4 or not year_text.isdecimal():
                    raise ValueError(f"Invalid fiscal year on source line {rows.line_num}.")
                fiscal_year = int(year_text)
            if fiscal_year is None:
                raise ValueError(f"No fiscal year for source line {rows.line_num}.")

            # Blank year cells continue the previous year's group and its incomplete flag.
            yield SourceRow(fiscal_year, incomplete_year, age_group, entering, reaching, rate)


def select_complete_rows(rows):
    age_rows = []
    yearly_totals = []

    for row in rows:
        if row.incomplete_year or row.fiscal_year not in FISCAL_YEARS:
            continue
        if row.age_group == TOTAL_LABEL:
            yearly_totals.append(row)
        elif row.age_group in AGE_GROUPS:
            age_rows.append(row)
        else:
            raise ValueError(f"Unexpected age group {row.age_group!r} in FY{row.fiscal_year}.")

    return age_rows, yearly_totals


def parse_count(value):
    if not re.fullmatch(r"[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+", value):
        raise ValueError(f"Invalid child count {value!r}.")
    return int(value.replace(",", ""))


def convert_counts(row):
    try:
        return CleanRow(
            row.fiscal_year,
            row.age_group,
            parse_count(row.entering_care),
            parse_count(row.reaching_permanency),
            row.published_rate,
        )
    except ValueError as error:
        raise ValueError(f"FY{row.fiscal_year}, {row.age_group}: {error}") from error


def reconcile_published_rows(age_rows, yearly_totals):
    age_by_key = {(row.fiscal_year, row.age_group): row for row in age_rows}
    total_by_year = {row.fiscal_year: row for row in yearly_totals}
    expected_age_keys = {(year, age_group) for year in FISCAL_YEARS for age_group in AGE_GROUPS}

    if len(age_rows) != len(expected_age_keys) or age_by_key.keys() != expected_age_keys:
        raise ValueError("Expected exactly one row for each FY2018–2024 age group.")
    if len(yearly_totals) != len(FISCAL_YEARS) or total_by_year.keys() != set(FISCAL_YEARS):
        raise ValueError("Expected exactly one ALL CHILDREN total per complete year.")

    for row in age_rows + yearly_totals:
        entering = row.children_entering_care
        reaching = row.children_reaching_permanency
        if entering <= 0 or reaching > entering:
            raise ValueError(f"Invalid counts for FY{row.fiscal_year}, {row.age_group}.")
        rate = (Decimal(reaching) * 100 / entering).quantize(
            Decimal("0.1"), rounding=ROUND_HALF_UP
        )
        if f"{rate:.1f}%" != row.published_permanency_rate:
            raise ValueError(f"Published rate mismatch for FY{row.fiscal_year}, {row.age_group}.")

    for year, total in total_by_year.items():
        groups = [age_by_key[year, age_group] for age_group in AGE_GROUPS]
        if (
            sum(row.children_entering_care for row in groups) != total.children_entering_care
            or sum(row.children_reaching_permanency for row in groups)
            != total.children_reaching_permanency
        ):
            raise ValueError(f"The age groups do not reconcile to both published counts for FY{year}.")


def reconcile_reference(age_rows, reference_path):
    with reference_path.open(encoding="utf-8-sig", newline="") as reference_file:
        reader = csv.reader(reference_file, strict=True)
        if next(reader, None) != REFERENCE_HEADINGS:
            raise ValueError("The manual reference has unexpected headings.")

        reference_rows = []
        for cells in reader:
            if len(cells) != 5:
                raise ValueError(f"Reference line {reader.line_num} must have five cells.")
            year, age_group, entering, reaching, rate = (cell.strip() for cell in cells)
            source_row = SourceRow(int(year), False, age_group, entering, reaching, rate)
            reference_rows.append(convert_counts(source_row))

    age_by_key = {(row.fiscal_year, row.age_group): row for row in age_rows}
    reference_by_key = {(row.fiscal_year, row.age_group): row for row in reference_rows}
    if len(reference_rows) != len(age_rows) or reference_by_key.keys() != age_by_key.keys():
        raise ValueError("The manual reference does not cover the same unique year and age-group rows.")

    for (year, age_group), row in age_by_key.items():
        if reference_by_key[year, age_group] != row:
            raise ValueError(f"Manual-reference mismatch for FY{year}, {age_group}.")


def write_table(path, fieldnames, rows):
    with path.open("w", encoding="utf-8", newline="") as output_file:
        writer = csv.DictWriter(
            output_file, fieldnames=fieldnames, extrasaction="ignore", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def write_outputs(output_dir, age_rows, yearly_totals):
    output_dir.mkdir(parents=True, exist_ok=True)
    tables = (
        ("illinois_age_groups.csv", AGE_FIELDS, age_rows),
        ("illinois_yearly_totals.csv", TOTAL_FIELDS, yearly_totals),
    )

    # Finish writing both files before replacing the previous outputs.
    with TemporaryDirectory(dir=output_dir) as temporary_dir:
        temporary_path = Path(temporary_dir)
        for name, fields, rows in tables:
            write_table(temporary_path / name, fields, rows)
        for name, _, _ in tables:
            (temporary_path / name).replace(output_dir / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--reference",
        type=Path,
        help="Optional manually cleaned CSV for independent row-by-row reconciliation.",
    )
    parser.add_argument(
        "--output-dir", type=Path, default=OUTPUT_DIR, help="Where to write the cleaned CSVs."
    )
    args = parser.parse_args()

    try:
        source_age_rows, source_totals = select_complete_rows(read_source_rows(SOURCE_CSV))
        age_rows = [convert_counts(row) for row in source_age_rows]
        yearly_totals = [convert_counts(row) for row in source_totals]
        reconcile_published_rows(age_rows, yearly_totals)
        if args.reference is not None:
            reconcile_reference(age_rows, args.reference)

        age_rows.sort(key=lambda row: (row.fiscal_year, AGE_GROUPS.index(row.age_group)))
        yearly_totals.sort(key=lambda row: row.fiscal_year)
        write_outputs(args.output_dir, age_rows, yearly_totals)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(status=1, message=f"Cleanup failed: {error}\n")

    print(f"Verified {len(age_rows)} age-group rows and {len(yearly_totals)} yearly totals.")
    if args.reference is not None:
        print("All age-group rows match the manual reference.")
    print(f"Wrote both CSVs to {args.output_dir}.")


if __name__ == "__main__":
    main()
