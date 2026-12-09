"""Read the first data row in the public Illinois age-group CSV."""

import csv
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_CSV = PROJECT_ROOT / "data" / "raw" / "ind3g_age_.csv"


def main():
    # Let the CSV reader handle line endings and commas inside quoted cells.
    with SOURCE_CSV.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source)
        next(rows, None)  # Main headings
        next(rows, None)  # Count and percentage labels
        first_data_row = next(rows, None)

    if first_data_row is None or len(first_data_row) != 5:
        raise SystemExit("Expected five cells in the first Illinois data row.")

    print(first_data_row)


if __name__ == "__main__":
    main()
