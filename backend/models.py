from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from backend import database
from backend import preprocess
from backend.utils import CATEGORIES, clamp

MODEL_PATH = Path("pricing_model.joblib")
METRICS_PATH = Path("model_metrics.json")


def _build_pipeline() -> Pipeline:
    transformer = ColumnTransformer(
        transformers=[
            ("category", OneHotEncoder(handle_unknown="ignore"), ["category"]),
            ("numeric", "passthrough", [
                "original_price", "condition_score", "days_since_posted",
                "category_avg_price", "year_of_publication",
            ]),
        ]
    )
    regressor = RandomForestRegressor(
        n_estimators=160, random_state=42, min_samples_leaf=2, n_jobs=-1
    )
    return Pipeline([("preprocess", transformer), ("model", regressor)])


def train_model() -> dict[str, float]:
    x, y = preprocess.get_model_training_data()
    if len(x) < 20:
        raise RuntimeError("成交训练数据不足，至少需要 20 条有效成交记录。")

    test_size = 0.2 if len(x) >= 50 else 0.25
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=test_size, random_state=42
    )
    pipeline = _build_pipeline()
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)

    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "r2": float(r2_score(y_test, predictions)),
        "samples": float(len(x)),
        "trained_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    joblib.dump(pipeline, MODEL_PATH)
    METRICS_PATH.write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return metrics


def load_model() -> Pipeline | None:
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)


def load_metrics() -> dict[str, Any]:
    if not METRICS_PATH.exists():
        return {}
    return json.loads(METRICS_PATH.read_text(encoding="utf-8"))


def _fallback_price(category: str, original_price: float, condition_score: int) -> float:
    category_avg = database.get_category_average_price(category)
    condition_factor = 0.18 + condition_score / 12
    base = original_price * clamp(condition_factor, 0.25, 0.95)
    if category_avg:
        base = base * 0.65 + category_avg * 0.35
    return round(clamp(base, 1.0, original_price * 1.2), 2)


def predict_price(item_payload: dict[str, Any]) -> float:
    category = str(item_payload.get("category", CATEGORIES[0]))
    original_price = float(item_payload.get("original_price", 0) or 0)
    condition_score = int(item_payload.get("condition_score", 6) or 6)
    days_since_posted = int(item_payload.get("days_since_posted", 0) or 0)
    year_of_publication = int(item_payload.get("year_of_publication", 2000) or 2000)
    category_avg = database.get_category_average_price(category) or max(original_price * 0.55, 1.0)

    if original_price <= 0:
        return 0.0

    model = load_model()
    if model is None:
        return _fallback_price(category, original_price, condition_score)

    features = pd.DataFrame([{
        "category": category,
        "original_price": original_price,
        "condition_score": condition_score,
        "days_since_posted": days_since_posted,
        "category_avg_price": category_avg,
        "year_of_publication": year_of_publication,
    }])
    prediction = float(model.predict(features)[0])
    return round(clamp(prediction, 1.0, original_price * 1.2), 2)


def ensure_model() -> dict[str, Any]:
    if not MODEL_PATH.exists() or not METRICS_PATH.exists():
        return train_model()
    return load_metrics()


if __name__ == "__main__":
    database.init_db()
    metrics = train_model()
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
