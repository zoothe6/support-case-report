# Support Case Report

A Python script that reads a support case export (CSV), cleans the data, and produces a weekly summary report, both on screen and as a dated text file.

## Why

Support teams often build weekly status reports by hand from ticketing-system exports. That's slow, and messy data (stray spaces, inconsistent capitalisation, missing values) easily leads to wrong numbers. This script automates the report and handles common data problems.

## What the report includes

- Totals: cases, open cases, P1 cases, hours logged
- Open P1/P2 cases
- Case counts by severity, region and status
- Open cases escalated to Engineering
- Hours by module and by region, busiest first
- Open cases older than 14 days
- Closed cases that took more than 7 days to resolve
- Data-quality flags: cases with missing hours, and cases marked n/a

## Data handling

- Trims stray spaces from every field and standardises codes (e.g. ` p1` → `P1`, `emea` → `EMEA`)
- **Blank hours** are counted as 0 and listed for follow-up, since they usually mean someone forgot to log time
- **"n/a" hours** are counted as 0 but listed separately, since they mean time was deliberately not recorded
- Real exports are excluded from the repository via `.gitignore`; only fictional sample data is included

## How to run

Requires Python 3.12 or later. No extra packages needed.

```
python weekly_report.py
```

The report is printed to the screen and saved as `weekly_report_<date>.txt`.

## Sample output

```
=== Weekly Case Report ===
Total cases: 80
Open cases: 21
P1 cases: 7
Total hours logged: 462

Hours by module:
Shipping: 108
Estimating: 93
Production: 83
...

Missing hours (please update):
30131 | Impresos del Sur
30150 | NPAB
...
```

## Files

| File | Purpose |
|---|---|
| `weekly_report.py` | The report script |
| `sample_cases.csv` | Fictional sample export (80 cases) |
| `.gitignore` | Keeps real exports and generated reports out of the repository |

## Note

All data in this repository is fictional and created for demonstration purposes.
