import json
import logging
from pathlib import Path

from src.generator import read_temperatures
from src.analyzer import analyze_records
from src.decorators import monitor_calls, log_execution


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "temperatures.csv"
REPORT_DIR = BASE_DIR / "reports"

@log_execution
@monitor_calls(max_calls=5)
def generate_report():
    logging.info("Starting temperature analysis")

    records = read_temperatures(DATA_FILE)

    try:
        reports = analyze_records(records, chunk_size=1000)
    finally:
        records.close()

    REPORT_DIR.mkdir(exist_ok=True)

    report_path = REPORT_DIR / "temperature_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(reports, file, ensure_ascii=False, indent=4)

    logging.info("Report saved to %s", report_path)

    return reports


def main():
    reports = generate_report()

    print("\nTEMPERATURE ANALYTICS REPORT")
    print("=" * 40)

    for report in reports:
        print(f"\nChunk: {report['chunk']}")
        print(f"Records: {report['records']}")
        print(f"Missing values: {report['missing']}")
        print(f"Mean: {report['mean']}")
        print(f"Median: {report['median']}")
        print(f"Standard deviation: {report['std']}")
        print(f"Group sums: {report['group_sums']}")
        print(f"Total sum: {report['total_sum']}")
        print(f"Invariant: {report['invariant']}")


if __name__ == "__main__":
    main()

