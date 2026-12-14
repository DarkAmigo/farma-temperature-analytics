import pytest

from src.statistics import calculate_statistics


def test_calculate_statistics():
    result = calculate_statistics([2.0, 4.0, 6.0])

    assert result["mean"] == pytest.approx(4.0)
    assert result["median"] == pytest.approx(4.0)
    assert result["std"] == pytest.approx(2.0)


def test_calculate_statistics_empty_list():
    with pytest.raises(ValueError):
        calculate_statistics([])
