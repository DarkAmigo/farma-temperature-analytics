import csv
from pathlib import Path


OUTPUT_FILE = Path("data/large_temperatures.csv")
RECORD_COUNT = 100_000

warehouses = ["Warehouse A", "Warehouse B", "Warehouse C"]


def generate_data():
    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "timestamp",
            "warehouse",
            "temperature"
        ])

        for i in range(RECORD_COUNT):
            temperature = 4.0 + (i % 20) * 0.1

            if i % 50 == 0:
                temperature = ""

            writer.writerow([
                f"2026-12-01 {i // 3600:02d}:{(i // 60) % 60:02d}",
                warehouses[i % len(warehouses)],
                temperature
            ])

    print(f"Generated {RECORD_COUNT} records.")
    print(f"File: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_data()
