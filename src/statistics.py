import numpy as np


def calculate_statistics(temperatures: list[float]) -> dict:

    values = np.array(temperatures, dtype=float)

    if values.size == 0:
        raise ValueError("Temperature list cannot be empty")

    return {
        "mean": float(np.mean(values)),
        "median": float(np.median(values)),
        "std": float(np.std(values, ddof=1)),
    }
