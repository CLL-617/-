"""中科院二手市场 — 后端核心模块包。"""

from backend.database import (
    init_db,
    create_user,
    get_user_by_student_id,
    get_user_by_id,
    update_user,
    list_users,
    create_item,
    update_item,
    get_item,
    list_items,
    search_items,
    increment_item_views,
    create_purchase_intent,
    update_intent_status,
    get_intent,
    list_intents,
    create_transaction,
    list_transactions,
    create_message,
    list_messages,
    log_search,
    get_dashboard_stats,
    get_publish_trend,
    get_category_counts,
    get_active_prices,
    get_top_search_terms,
    get_recent_items,
    get_recent_intents,
    get_training_rows,
    get_category_average_price,
    get_ratings_for_isbn,
    get_user_rating_count,
    get_pricing_history,
)
from backend.matching import (
    score_item_for_intent,
    recommend_items_for_intent,
    recommend_intents_for_item,
)
from backend.models import (
    predict_price,
    train_model,
    ensure_model,
    load_metrics,
)
from backend.utils import (
    CATEGORIES,
    CAMPUSES,
    COLLEGES,
    hash_password,
    verify_password,
    validate_student_id,
    validate_required_text,
    validate_price,
    validate_item_payload,
    validate_intent_payload,
    campus_score,
    format_price,
    short_time,
    display_price,
)

__all__ = [
    # database
    "init_db", "create_user", "get_user_by_student_id", "get_user_by_id",
    "update_user", "list_users", "create_item", "update_item", "get_item",
    "list_items", "search_items", "increment_item_views",
    "create_purchase_intent", "update_intent_status", "get_intent",
    "list_intents", "create_transaction", "list_transactions",
    "create_message", "list_messages", "log_search",
    "get_dashboard_stats", "get_publish_trend", "get_category_counts",
    "get_active_prices", "get_top_search_terms", "get_recent_items",
    "get_recent_intents", "get_training_rows", "get_category_average_price",
    "get_ratings_for_isbn", "get_user_rating_count", "get_pricing_history",
    # matching
    "score_item_for_intent", "recommend_items_for_intent",
    "recommend_intents_for_item",
    # models
    "predict_price", "train_model", "ensure_model", "load_metrics",
    # utils
    "CATEGORIES", "CAMPUSES", "COLLEGES",
    "hash_password", "verify_password",
    "validate_student_id", "validate_required_text", "validate_price",
    "validate_item_payload", "validate_intent_payload",
    "campus_score", "format_price", "short_time", "display_price",
]
