from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from backend import database

FEATURE_COLUMNS = [
    "category", "original_price", "condition_score",
    "days_since_posted", "category_avg_price", "year_of_publication",
]
TARGET_COLUMN = "final_price"


def load_raw_data(source: str = "database", csv_path: str | Path | None = None) -> pd.DataFrame:
    if source == "csv":
        if csv_path is None:
            raise ValueError("csv_path is required when source='csv'")
        return pd.read_csv(csv_path)
    rows = database.get_training_rows()
    return pd.DataFrame(rows)


def _days_since(value: Any) -> int:
    if pd.isna(value):
        return 0
    if isinstance(value, datetime):
        dt = value
    else:
        dt = pd.to_datetime(value, errors="coerce")
        if pd.isna(dt):
            return 0
        dt = dt.to_pydatetime()
    return max((datetime.now() - dt).days, 0)


def preprocess_transactions(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame(columns=FEATURE_COLUMNS + ["price_ratio", "heat_score", TARGET_COLUMN])

    cleaned = df.copy()
    for column in ["original_price", "expected_price", "condition_score", "views", TARGET_COLUMN]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    if "year_of_publication" in cleaned.columns:
        cleaned["year_of_publication"] = pd.to_numeric(
            cleaned["year_of_publication"], errors="coerce"
        )
        cleaned["year_of_publication"] = cleaned["year_of_publication"].fillna(2000).clip(1950, 2030)

    cleaned = cleaned.dropna(subset=["category", "original_price", TARGET_COLUMN])
    cleaned = cleaned[(cleaned[TARGET_COLUMN] >= 1) & (cleaned[TARGET_COLUMN] <= cleaned["original_price"] * 2)]
    cleaned = cleaned[cleaned["original_price"] > 0]

    median_condition = cleaned["condition_score"].median() if not cleaned["condition_score"].dropna().empty else 6
    cleaned["condition_score"] = cleaned["condition_score"].fillna(median_condition).clip(1, 10).round().astype(int)
    cleaned["days_since_posted"] = cleaned["created_at"].apply(_days_since) if "created_at" in cleaned.columns else 0
    cleaned["price_ratio"] = cleaned[TARGET_COLUMN] / cleaned["original_price"]

    if "views" in cleaned.columns:
        cleaned["heat_score"] = cleaned["views"].fillna(0).clip(lower=0)
    else:
        rng = np.random.default_rng(42)
        cleaned["heat_score"] = rng.integers(1, 200, size=len(cleaned))

    category_avg = cleaned.groupby("category")[TARGET_COLUMN].transform("mean")
    global_avg = float(cleaned[TARGET_COLUMN].mean()) if not cleaned.empty else 100.0
    cleaned["category_avg_price"] = category_avg.fillna(global_avg)
    cleaned["category"] = cleaned["category"].astype(str)

    if "year_of_publication" not in cleaned.columns:
        cleaned["year_of_publication"] = 2000

    return cleaned[FEATURE_COLUMNS + ["price_ratio", "heat_score", TARGET_COLUMN]].reset_index(drop=True)


def get_model_training_data(
    source: str = "database", csv_path: str | Path | None = None
) -> tuple[pd.DataFrame, pd.Series]:
    processed = preprocess_transactions(load_raw_data(source, csv_path))
    if processed.empty:
        return pd.DataFrame(columns=FEATURE_COLUMNS), pd.Series(dtype=float, name=TARGET_COLUMN)
    return processed[FEATURE_COLUMNS], processed[TARGET_COLUMN]


def category_average_map() -> dict[str, float]:
    processed = preprocess_transactions(load_raw_data())
    if processed.empty:
        return {}
    return {
        str(k): float(v)
        for k, v in processed.groupby("category")[TARGET_COLUMN].mean().to_dict().items()
    }
