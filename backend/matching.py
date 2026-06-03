from __future__ import annotations

from typing import Any

from backend import database
from backend.utils import campus_score, display_price


def score_item_for_intent(intent: dict[str, Any], item: dict[str, Any]) -> dict[str, float]:
    category_score = 1.0 if item["category"] == intent["category"] else 0.0
    price = display_price(item)
    budget_min = float(intent["budget_min"])
    budget_max = float(intent["budget_max"])
    if budget_min <= price <= budget_max:
        price_score = 1.0
    elif price < budget_min:
        price_score = max(0.0, 1 - (budget_min - price) / max(budget_min, 1.0))
    else:
        price_score = max(0.0, 1 - (price - budget_max) / max(budget_max, 1.0))

    match_condition_score = max(
        0.0, 1 - abs(int(item["condition_score"]) - int(intent["expected_condition"])) / 9
    )
    campus_match_score = campus_score(str(item["campus"]), str(intent["campus"]))
    total = category_score * 30 + price_score * 30 + match_condition_score * 20 + campus_match_score * 20
    return {
        "category_score": round(category_score * 100, 2),
        "price_score": round(price_score * 100, 2),
        "condition_match_score": round(match_condition_score * 100, 2),
        "campus_score": round(campus_match_score * 100, 2),
        "total_score": round(total, 2),
    }


def recommend_items_for_intent(intent_id: int, limit: int = 20) -> list[dict[str, Any]]:
    intent = database.get_intent(intent_id)
    if not intent:
        return []
    items = database.list_items(status="active")
    scored: list[dict[str, Any]] = []
    for item in items:
        if item["seller_id"] == intent["buyer_id"]:
            continue
        scores = score_item_for_intent(intent, item)
        scored.append({**item, **scores, "display_price": display_price(item)})
    return sorted(scored, key=lambda row: row["total_score"], reverse=True)[:limit]


def recommend_intents_for_item(item_id: int, limit: int = 20) -> list[dict[str, Any]]:
    item = database.get_item(item_id)
    if not item:
        return []
    intents = database.list_intents(status="active")
    scored: list[dict[str, Any]] = []
    for intent in intents:
        if intent["buyer_id"] == item["seller_id"]:
            continue
        scores = score_item_for_intent(intent, item)
        scored.append({**intent, **scores, "item_price": display_price(item)})
    return sorted(scored, key=lambda row: row["total_score"], reverse=True)[:limit]
