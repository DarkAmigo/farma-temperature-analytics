import pytest

from src.decorators import monitor_calls, log_execution


def test_monitor_calls_allows_calls():
    @monitor_calls(max_calls=2)
    def calculate():
        return 10

    assert calculate() == 10
    assert calculate() == 10

    with pytest.raises(RuntimeError):
        calculate()


def test_monitor_calls_rejects_zero_limit():
    with pytest.raises(ValueError):

        @monitor_calls(max_calls=0)
        def calculate():
            return 10


def test_combined_decorators():
    @log_execution
    @monitor_calls(max_calls=2)
    def calculate():
        return 42

    assert calculate() == 42
    assert calculate() == 42

    with pytest.raises(RuntimeError):
        calculate()

    assert calculate.__name__ == "calculate"
