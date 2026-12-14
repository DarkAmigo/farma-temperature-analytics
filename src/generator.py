import csv
from pathlib import Path
from typing import Iterator


def read_temperatures(file_path: str | Path) -> Iterator[dict]:

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            temperature = row["temperature"].strip()

            if temperature == "":
                row["temperature"] = None
            else:
                row["temperature"] = float(temperature)

            yield row
