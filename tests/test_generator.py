from pathlib import Path

from src.generator import read_temperatures


def test_generator_reads_records():
    file_path = Path("data/temperatures.csv")

    generator = read_temperatures(file_path)

    first_record = next(generator)

    assert first_record["warehouse"] == "Warehouse A"
    assert first_record["temperature"] == 4.2

    generator.close()
