from src.analyzer import analyze_records


def test_analyze_records():
    records = [
        {"warehouse": "A", "temperature": 4.0},
        {"warehouse": "A", "temperature": 6.0},
        {"warehouse": "B", "temperature": 8.0},
        {"warehouse": "B", "temperature": None},
    ]

    reports = analyze_records(iter(records), chunk_size=4)

    assert len(reports) == 1

    report = reports[0]

    assert report["records"] == 4
    assert report["missing"] == 1
    assert report["mean"] == 6.0
    assert report["median"] == 6.0
    assert report["invariant"] is True


def test_analyze_records_in_chunks():
    records = [
        {"warehouse": "A", "temperature": 2.0},
        {"warehouse": "A", "temperature": 4.0},
        {"warehouse": "B", "temperature": 6.0},
    ]

    reports = analyze_records(iter(records), chunk_size=2)

    assert len(reports) == 2
    assert reports[0]["records"] == 2
    assert reports[1]["records"] == 1


def test_analyze_records_invalid_chunk_size():
    import pytest

    with pytest.raises(ValueError):
        analyze_records(iter([]), chunk_size=0)
