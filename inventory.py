"""
Task 01 - Inventory Authorized Lab
Reads the supplied fictional practice data and creates an asset-level inventory.
Uses Python's standard library; no third-party packages are required.
"""
import csv
from collections import defaultdict
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
INPUT_FILE = PROJECT_DIR / "Original-Data" / "practice-data.csv"
OUTPUT_DIR = PROJECT_DIR / "Working-Files"
OUTPUT_FILE = OUTPUT_DIR / "Inventory.csv"

REQUIRED_FIELDS = [
    "alert_id", "timestamp", "asset", "event", "severity", "source"
]
VALID_SEVERITIES = {"low", "medium", "high"}

def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Could not find input file: {INPUT_FILE}\n"
            "Keep the Original-Data folder next to this Python file."
        )

    with INPUT_FILE.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("Input CSV is empty or has no header row.")

        missing_headers = [field for field in REQUIRED_FIELDS if field not in reader.fieldnames]
        if missing_headers:
            raise ValueError(f"Missing required columns: {', '.join(missing_headers)}")

        records = list(reader)

    if not records:
        raise ValueError("Input CSV contains a header but no data records.")

    assets = defaultdict(lambda: {
        "total_alerts": 0,
        "high_alerts": 0,
        "medium_alerts": 0,
        "low_alerts": 0,
        "events": set(),
        "sources": set(),
    })

    for row_number, row in enumerate(records, start=2):
        for field in REQUIRED_FIELDS:
            if row.get(field) is None or not row[field].strip():
                raise ValueError(f"Missing value in '{field}' at CSV row {row_number}.")

        severity = row["severity"].strip().lower()
        if severity not in VALID_SEVERITIES:
            raise ValueError(
                f"Invalid severity '{row['severity']}' at CSV row {row_number}. "
                f"Allowed values: {', '.join(sorted(VALID_SEVERITIES))}"
            )

        asset = row["asset"].strip()
        item = assets[asset]
        item["total_alerts"] += 1
        item[f"{severity}_alerts"] += 1
        item["events"].add(row["event"].strip())
        item["sources"].add(row["source"].strip())

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    columns = [
        "asset", "asset_type", "asset_owner",
        "total_alerts", "high_alerts", "medium_alerts", "low_alerts",
        "events", "sources"
    ]

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for asset in sorted(assets):
            item = assets[asset]
            writer.writerow({
                "asset": asset,
                "asset_type": "Not specified in source",
                "asset_owner": "Lab Operations Team (assumed; confirm with fictional lab owner)",
                "total_alerts": item["total_alerts"],
                "high_alerts": item["high_alerts"],
                "medium_alerts": item["medium_alerts"],
                "low_alerts": item["low_alerts"],
                "events": "; ".join(sorted(item["events"])),
                "sources": "; ".join(sorted(item["sources"])),
            })

    print("SUCCESS: Inventory created.")
    print(f"Input records processed: {len(records)}")
    print(f"Unique assets inventoried: {len(assets)}")
    print(f"Output file: {OUTPUT_FILE}")
    print("\nInventory summary:")
    for asset in sorted(assets):
        item = assets[asset]
        print(
            f"{asset}: total={item['total_alerts']}, "
            f"high={item['high_alerts']}, "
            f"medium={item['medium_alerts']}, "
            f"low={item['low_alerts']}"
        )

if __name__ == "__main__":
    main()
