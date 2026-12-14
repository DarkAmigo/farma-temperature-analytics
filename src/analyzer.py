from itertools import islice

import numpy as np
import pandas as pd


def analyze_records(records, chunk_size: int = 1000) -> list[dict]:
    
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    reports = []
    chunk_number = 0

    while True:
        batch = list(islice(records, chunk_size))

        if not batch:
            break

        chunk_number += 1

        df = pd.DataFrame(batch)

        df["temperature"] = pd.to_numeric(
            df["temperature"],
            errors="coerce"
        )

        missing_count = int(df["temperature"].isna().sum())

        valid_temperatures = df["temperature"].dropna().to_numpy()

        if len(valid_temperatures) > 0:
            mean = float(np.mean(valid_temperatures))
            median = float(np.median(valid_temperatures))
        else:
            mean = None
            median = None

        if len(valid_temperatures) > 1:
            std = float(np.std(valid_temperatures, ddof=1))
        else:
            std = None

        group_sums = df.groupby("warehouse")["temperature"].sum()

        total_sum = float(df["temperature"].sum())
        grouped_sum = float(group_sums.sum())

        invariant = bool(np.isclose(total_sum, grouped_sum))

        if not invariant:
            raise ValueError("Sum invariant violated")

        reports.append({
            "chunk": chunk_number,
            "records": len(df),
            "missing": missing_count,
            "mean": mean,
            "median": median,
            "std": std,
            "group_sums": group_sums.to_dict(),
            "total_sum": total_sum,
            "invariant": invariant,
        })

    return reports
