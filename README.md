# TASK 01 – INVENTORY AUTHORIZED LAB

## 1. Project Overview

This project is a fictional defensive cybersecurity lab exercise.

The project focuses on identifying assets and generating an asset-level inventory using the supplied practice dataset.

The Python script processes security alert records and creates an inventory report.

## 2. Project Objectives

- Identify assets from the supplied dataset.
- Count security alerts for each asset.
- Categorize alerts based on severity.
- Generate an asset inventory.
- Validate input data.
- Document testing results and evidence.

## 3. Lab Scope

This project uses synthetic (fictional) practice data for a simulated defensive incident response lab.

**In scope:** assets LAB-01, LAB-02 and LAB-03, and the 24 alert records in `practice-data.csv`.

**Out of scope:** real systems, real accounts, production networks, network scanning and incident remediation.

### Asset Ownership

| Asset | Owner | Basis |
|---|---|---|
| LAB-01 | Lab Operations Team | Synthetic assumption |
| LAB-02 | Lab Operations Team | Synthetic assumption |
| LAB-03 | Lab Operations Team | Synthetic assumption |

The source data has no owner field, so ownership must be confirmed with the fictional lab owner.

## 4. Tools and Technologies

- Python 3
- Visual Studio Code
- Microsoft Excel
- CSV files

No additional Python libraries are required. The project uses Python standard library modules.

## Setup and Run

Requires Python 3 (standard library only). Run from the project folder (on Linux/macOS use `python3` and `/`):

- Normal test: `py inventory.py`
- Empty input test: `py Test-02-Empty\inventory.py`
- Invalid data test: `py Test-03-Invalid\inventory.py`

The last two are expected to end with a `ValueError`.

**Workflow:** `Original-Data/practice-data.csv` → `inventory.py` (validate, group by asset) → `Working-Files/Inventory.csv`

**Synthetic test data:** `Test-02-Empty` uses an empty file. `Test-03-Invalid` uses a copy of the practice data with the severity in CSV row 2 deliberately changed to `critical123`.

## 5. Input Dataset

The supplied practice dataset contains:

- Total records: 24
- Total fields: 6

### Data Fields

| Field | Description |
|---|---|
| alert_id | Unique alert identifier |
| timestamp | Date and time of the event |
| asset | Asset identifier |
| event | Event description |
| severity | Alert severity |
| source | Event source |

## 6. Inventory Results

The Python script generated an asset-level inventory.

| Asset | Total Alerts | High | Medium | Low |
|---|---:|---:|---:|---:|
| LAB-01 | 9 | 3 | 2 | 4 |
| LAB-02 | 7 | 2 | 1 | 4 |
| LAB-03 | 8 | 1 | 7 | 0 |
| **Total** | **24** | **6** | **10** | **8** |

Total assets identified: 3.

Output file: `Working-Files/Inventory.csv`

## 7. Implementation Steps

1. Loaded the supplied practice-data.csv file.
2. Read the required data fields.
3. Identified unique assets.
4. Counted alerts for each asset.
5. Categorized alerts based on severity.
6. Generated the Inventory.csv output.
7. Performed input validation tests.

## 8. Validation Testing

Three validation tests were performed.

### Test 1 – Normal Input Test

Expected Result:
The program should process all 24 records and generate the inventory.

Observed Result:
The program successfully processed 24 records and identified 3 unique assets.

Status: PASS

Evidence: `Evidence/Test-01-Normal-Input.png` (asset summary) and `Evidence/Test-01-Normal-Run-Log.txt` (full console output from a review rerun on Linux)

### Test 2 – Empty Input Test

Expected Result:
The program should detect an empty CSV file.

Observed Result:
The program displayed the error:

`Input CSV is empty or has no header row.`

Status: PASS

Evidence: `Evidence/Test-02-Empty-Input.png`

### Test 3 – Invalid Data Test

Expected Result:
The program should reject an invalid severity value.

Test Input: `critical123`

Observed Result:
The program detected the invalid severity at CSV row 2.

Error:

`Invalid severity 'critical123' at CSV row 2. Allowed values: high, low, medium`

Status: PASS

Evidence: `Evidence/Test-03-Invalid-Data.png`


## 9. Assumptions

- All supplied records represent a fictional practice environment.
- Asset identifiers were taken from the original dataset.
- Asset ownership is assumed because actual owner details were not provided.
- Asset types are not specified in the original dataset.
- Separate test copies were used for negative testing.
- Original practice data was preserved.

## 10. Limitations

- Actual asset ownership details are unavailable.
- Asset types are not provided.
- The inventory summarizes alert records only.
- Timestamp format and duplicate alert IDs are not validated.
- The results do not confirm whether an event is malicious.
- The project does not access real production systems.

## 11. Folder Structure

```text
Task-01-Inventory/
│
├── Original-Data/
│   ├── practice-data.csv
│   └── data-dictionary.csv
│
├── Working-Files/
│   └── Inventory.csv
│
├── Evidence/
│   ├── Test-01-Normal-Input.png
│   ├── Test-01-Normal-Run-Log.txt
│   ├── Test-02-Empty-Input.png
│   └── Test-03-Invalid-Data.png
│
├── Test-02-Empty/
├── Test-03-Invalid/
├── inventory.py
├── validation-template.csv
└── README.md
```

## 12. Conclusion

The Inventory Authorized Lab project was completed successfully.

An asset-level inventory was generated using the supplied fictional practice dataset.

Three validation tests were performed to verify normal input processing, empty input detection, and invalid severity detection.

The project demonstrates basic cybersecurity data handling, inventory generation, input validation, and technical documentation.