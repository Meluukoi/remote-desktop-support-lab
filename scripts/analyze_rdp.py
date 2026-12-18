import csv
from pathlib import Path

def diagnose(row):
    if row["dns"] == "fail":
        return "DNS resolution failure"
    if row["tcp"] == "fail":
        return "RDP port unreachable"
    if row["login"] == "denied":
        return "Remote login authorization failure"
    if row["login"] == "success":
        return "RDP session operational"
    return "TCP connectivity restored; login untested"

def main():
    path = Path(__file__).resolve().parents[1] / "data" / "rdp-tests.csv"
    with path.open(newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            print(f'{row["scenario"]}: {diagnose(row)}')

if __name__ == "__main__":
    main()
