from __future__ import annotations

import hashlib
import hmac
import os
from datetime import datetime
from typing import Any

CATEGORIES = ["书籍", "数码", "生活", "其他"]
CAMPUSES = ["东校区", "西校区", "南校区", "北校区", "主校区"]
COLLEGES = ["计算机学院", "经济管理学院", "外国语学院", "机械工程学院",
            "艺术学院", "法学院", "医学院", "数学学院", "文学院", "物理学院"]

CAMPUS_NEIGHBORS: dict[str, set[str]] = {
    "主校区": {"东校区", "西校区"},
    "东校区": {"主校区", "南校区"},
    "西校区": {"主校区", "北校区"},
    "南校区": {"东校区", "主校区"},
    "北校区": {"西校区", "主校区"},
}


def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000
    ).hex()
    return f"{salt}${digest}"


def verify_password(password: str, password_hash: str) -> bool:
    try:
        salt, digest = password_hash.split("$", 1)
    except ValueError:
        return False
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000
    ).hex()
    return hmac.compare_digest(candidate, digest)


def validate_student_id(student_id: str) -> tuple[bool, str]:
    value = student_id.strip()
    if not value.isdigit() or not 6 <= len(value) <= 12:
        return False, "学号必须为 6-12 位数字。"
    return True, ""


def validate_required_text(value: str, field_name: str, max_length: int = 200) -> tuple[bool, str]:
    text = value.strip()
    if not text:
        return False, f"{field_name}不能为空。"
    if len(text) > max_length:
        return False, f"{field_name}不能超过 {max_length} 个字符。"
    return True, ""


def validate_price(value: float, field_name: str = "价格", allow_zero: bool = False) -> tuple[bool, str]:
    min_value = 0 if allow_zero else 0.01
    if value < min_value:
        return False, f"{field_name}必须大于{'等于 0' if allow_zero else ' 0'}。"
    if value > 1_000_000:
        return False, f"{field_name}过高，请输入合理金额。"
    return True, ""


def validate_item_payload(name: str, original_price: float,
                          expected_price: float | None, description: str,
                          condition_score: int) -> list[str]:
    errors: list[str] = []
    for ok, msg in [
        validate_required_text(name, "物品名称", 80),
        validate_required_text(description, "物品描述", 500),
        validate_price(original_price, "原价"),
    ]:
        if not ok:
            errors.append(msg)
    if expected_price is not None:
        ok, msg = validate_price(expected_price, "期望价格")
        if not ok:
            errors.append(msg)
        if expected_price > original_price * 2:
            errors.append("期望价格不能超过原价的 2 倍。")
    if not 1 <= condition_score <= 10:
        errors.append("新旧程度必须在 1-10 之间。")
    return errors


def validate_intent_payload(budget_min: float, budget_max: float,
                            expected_condition: int, description: str) -> list[str]:
    errors: list[str] = []
    for ok, msg in [
        validate_price(budget_min, "最低预算", allow_zero=True),
        validate_price(budget_max, "最高预算"),
    ]:
        if not ok:
            errors.append(msg)
    if budget_min > budget_max:
        errors.append("最低预算不能高于最高预算。")
    if not 1 <= expected_condition <= 10:
        errors.append("期望新旧程度必须在 1-10 之间。")
    ok, msg = validate_required_text(description, "求购描述", 500)
    if not ok:
        errors.append(msg)
    return errors


def campus_score(item_campus: str, target_campus: str) -> float:
    if item_campus == target_campus:
        return 1.0
    if (target_campus in CAMPUS_NEIGHBORS.get(item_campus, set())
            or item_campus in CAMPUS_NEIGHBORS.get(target_campus, set())):
        return 0.7
    return 0.4


def format_price(value: Any) -> str:
    if value is None:
        return "未填写"
    try:
        return f"¥{float(value):,.2f}"
    except (TypeError, ValueError):
        return "未填写"


def parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def short_time(value: str | None) -> str:
    dt = parse_datetime(value)
    if dt is None:
        return "未知时间"
    return dt.strftime("%m-%d %H:%M")


def display_price(item: dict[str, Any]) -> float:
    for key in ("expected_price", "suggested_price", "original_price"):
        value = item.get(key)
        if value is not None:
            return float(value)
    return 0.0


def clamp(value: float, min_value: float, max_value: float) -> float:
    return max(min_value, min(max_value, value))
