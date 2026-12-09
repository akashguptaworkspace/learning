"""
Practice 2: CSV Processing (csv.DictReader, DictWriter, Quoted Fields & Aggregation)
Run: python3 q02_csv_processing.py
"""

import csv
from pathlib import Path
import tempfile


def summarize_sales_csv(input_csv: Path, output_csv: Path) -> dict[str, float]:
    """
    Read sales records with csv.DictReader (handles quoted commas properly),
    sum totals by category, and write a sorted summary CSV using newline=''.
    """
    totals: dict[str, float] = {}
    with open(input_csv, "r", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            cat = row["category"]
            totals[cat] = round(totals.get(cat, 0.0) + float(row["amount"]), 2)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["category", "total"])
        writer.writeheader()
        for cat in sorted(totals):
            writer.writerow({"category": cat, "total": f"{totals[cat]:.2f}"})

    return totals


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        in_csv = root / "sales.csv"
        out_csv = root / "summary.csv"

        # Notice "Books, Fiction" has an embedded comma inside quotes!
        # Naive `line.split(",")` would break here; csv.DictReader handles it cleanly.
        in_csv.write_text(
            'item,category,amount\n'
            '"Python, 2nd Ed","Books, Fiction",450.50\n'
            'Mouse,Electronics,799.00\n'
            'Novel,"Books, Fiction",300.00\n',
            encoding="utf-8",
        )

        totals = summarize_sales_csv(in_csv, out_csv)
        assert totals == {"Books, Fiction": 750.5, "Electronics": 799.0}

        with open(out_csv, "r", newline="", encoding="utf-8") as f:
            summary_rows = list(csv.DictReader(f))
        assert summary_rows == [
            {"category": "Books, Fiction", "total": "750.50"},
            {"category": "Electronics", "total": "799.00"},
        ]

    print("All q02_csv_processing tests passed!")
