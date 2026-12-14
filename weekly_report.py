import csv
from datetime import date

report_lines = []

def report(text):
    print(text)
    report_lines.append(text)

# Load the weekly case export
cases = []
missing_hrs = []
na_hrs = []
with open("sample_cases.csv", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["case_number"] = row["case_number"].strip()
        row["account"] = row["account"].strip()
        row["region"] = row["region"].strip().upper()
        row["severity"] = row["severity"].strip().title()
        row["module"] = row["module"].strip()
        row["status"] = row["status"].strip().title()
        row["opened"] = row["opened"].strip()
        row["closed"] = row["closed"].strip()
        row["hours"] = row["hours"].strip()
        if row["hours"] == "":
            missing_hrs.append(row)
            row["hours"] = "0"
        elif row["hours"].upper() in ["NA", "N/A"]:
            na_hrs.append(row)
            row["hours"] = "0"
        row["escalated"] = row["escalated"].strip().title()
        cases.append(row)

report("=== Weekly Case Report ===")
report(f"Total cases: {len(cases)}")

open_count = 0
p1_count = 0
total_hours = 0

for case in cases:
    if case["status"] == "Open":
        open_count = open_count + 1
    if case["severity"] == "P1":
        p1_count = p1_count + 1
    total_hours = total_hours + int(case["hours"])

report(f"Open cases: {open_count}")
report(f"P1 cases: {p1_count}")
report(f"Total hours logged: {total_hours}")

hi_pri = []
for case in cases:
    if case["status"] in ["Open"] and case["severity"] in ["P1", "P2"]:
        hi_pri.append(case)

if len(hi_pri) > 0:    
    report("\nOpen P1/P2 Cases:")
    for case in hi_pri:
        report(f"{case["case_number"]} | {case["account"]} | {case["region"]} | {case["severity"]}")
else:
    report("\nNo open P1/P2 cases.")

severity_totals = {"P1": 0, "P2": 0, "P3": 0, "P4": 0,}
for case in cases:
    severity_totals[case["severity"]] = severity_totals[case["severity"]] + 1
report("\nCase totals by severity:")
for severity, count in severity_totals.items():
    report(f"{severity}: {count}")


reg_totals = {"APAC": 0, "EMEA": 0, "LATAM": 0, "NA": 0,}
for case in cases:
    reg_totals[case["region"]] = reg_totals[case["region"]] + 1
report("\nCase totals by region:")
for region, count in reg_totals.items():
    report(f"{region}: {count}")

escalated_cases = []
for case in cases:
    if case["status"] in ["Open"] and case["escalated"] in ["Yes"]:
        escalated_cases.append(case)

if len(escalated_cases) > 0:
    report("\nEscalated Cases:")
    for case in escalated_cases:
        report(f"{case["case_number"]} | {case["account"]} | {case["module"]} | {case["severity"]}")
else:
    report("\nNo open escalated cases found.")

status_totals = {"Open": 0, "Pending Customer": 0, "Closed": 0}
for case in cases:
    status_totals[case["status"]] = status_totals[case["status"]] + 1
report("\nCases by status:")
for status, count in status_totals.items():
    report(f"{status}: {count}")

mod_hrs = {"Estimating": 0, "Production": 0, "Scheduling": 0, "Shipping": 0, "Accounting": 0, "JDF Integration": 0}
for case in cases:
    mod_hrs[case["module"]]= mod_hrs[case["module"]] + int(case["hours"])
report("\nHours by module:")
for module in sorted(mod_hrs, key=mod_hrs.get, reverse=True):
    report(f"{module}: {mod_hrs[module]}")

reg_hrs = {"APAC": 0, "EMEA": 0, "LATAM": 0, "NA": 0,}
for case in cases:
    reg_hrs[case["region"]]= reg_hrs[case["region"]] + int(case["hours"])
report("\nHours by region:")
for region in sorted(reg_hrs, key=reg_hrs.get, reverse=True):
    report(f"{region}: {reg_hrs[region]}")

if len(missing_hrs) > 0:
    report("\nMissing hours (please update):")
    for case in missing_hrs:
        report(f"{case["case_number"]} | {case["account"]}")
else:
    report("\nNo cases missing hours.")

if len(na_hrs) > 0:
    report("\nHours marked n/a:")
    for case in na_hrs:
        report(f"{case["case_number"]} | {case["account"]}")
else:
    report("\nNo cases marked n/a.")

report_date = date(2026, 12, 7)
old_cases = []

for case in cases:
    if case["status"] == "Open":
        opened = date.fromisoformat(case["opened"])
        age = (report_date - opened).days
        case["age"] = age
        if age > 14:
            old_cases.append(case)
if len(old_cases) > 0:
    report("\nCases older than 14 days:")
    for case in old_cases:
        report(f"{case["case_number"]} | {case["account"]} | {case["age"]} days")
else:
    report("\nNo cases older than 14 days.")

closed_over_7 = []

for case in cases:
    if case["status"] == "Closed":
        closed = date.fromisoformat(case["closed"])
        opened = date.fromisoformat(case["opened"])
        days_to_close = (closed - opened).days
        case["days_to_close"] = days_to_close
        if days_to_close > 7:
            closed_over_7.append(case)
if len(closed_over_7) > 0:
    report("\nClosed cases that took over 7 days:")
    for case in closed_over_7:
        report(f"{case["case_number"]} | {case["account"]} | {case["days_to_close"]} days")
else:
    report("\nNo cases took more than 7 days to close.")

filename = f"weekly_report_{report_date}.txt"
with open(filename, "w", encoding="utf-8") as out:
    for line in report_lines:
        out.write(line + "\n")
print(f"\nReport saved to {filename}")