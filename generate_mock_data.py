from __future__ import annotations

import random
from datetime import datetime, timedelta

import database
from utils import CAMPUSES, CATEGORIES, COLLEGES, hash_password

ITEM_NAMES: dict[str, list[str]] = {
    "书籍": ["高等数学教材", "英语六级真题", "Python 编程书", "考研政治资料", "线性代数辅导书"],
    "数码": ["蓝牙耳机", "机械键盘", "平板电脑", "显示器", "无线鼠标"],
    "生活": ["台灯", "收纳箱", "宿舍小桌", "电热水壶", "床上四件套"],
    "其他": ["校园卡套", "桌游", "吉他拨片", "雨伞", "小风扇"],
}

BASE_PRICES = {
    "书籍": (15, 120),
    "数码": (80, 5000),
    "生活": (15, 500),
    "其他": (5, 300),
}


def _random_time(days_back: int = 120) -> str:
    dt = datetime.now() - timedelta(
        days=random.randint(0, days_back),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def _price_for(category: str, original_price: float, condition: int) -> tuple[float, float]:
    condition_factor = 0.2 + condition / 12
    category_factor = 0.75 if category == "数码" else 0.62 if category == "书籍" else 0.68
    expected = original_price * condition_factor * category_factor * random.uniform(0.85, 1.15)
    expected = max(1.0, min(expected, original_price * 1.2))
    final = expected * random.uniform(0.88, 1.05)
    return round(expected, 2), round(max(1.0, final), 2)


def generate_users(count: int = 120) -> list[int]:
    user_ids: list[int] = []
    for index in range(count):
        student_id = f"2026{index + 1:06d}"
        if database.get_user_by_student_id(student_id):
            continue
        user_id = database.create_user(
            student_id=student_id,
            nickname=f"同学{index + 1:03d}",
            college=random.choice(COLLEGES),
            contact=f"student{index + 1:03d}@campus.edu",
            password_hash=hash_password("123456"),
            age=random.randint(18, 26),
        )
        user_ids.append(user_id)
    if not user_ids:
        user_ids = [user["id"] for user in database.list_users()]
    return user_ids


def generate_items_and_transactions(user_ids: list[int], item_count: int = 1100) -> None:
    for _ in range(item_count):
        seller_id = random.choice(user_ids)
        category = random.choice(CATEGORIES)
        low, high = BASE_PRICES.get(category, (10, 200))
        original_price = round(random.uniform(low, high), 2)
        condition = random.randint(2, 10)
        expected, final = _price_for(category, original_price, condition)
        status = "sold" if random.random() < 0.62 else "active"
        created_at = _random_time(180)
        item_id = database.create_item(
            seller_id=seller_id,
            name=random.choice(ITEM_NAMES.get(category, ["物品"])),
            category=category,
            original_price=original_price,
            expected_price=expected,
            suggested_price=round(expected * random.uniform(0.95, 1.05), 2),
            description=f"{category}二手转让，新旧程度 {condition}/10，适合校内当面交易。",
            campus=random.choice(CAMPUSES),
            condition_score=condition,
            negotiable=random.random() < 0.75,
            status=status,
            views=random.randint(0, 300),
            created_at=created_at,
        )
        if status == "sold":
            buyer_id = random.choice([uid for uid in user_ids if uid != seller_id])
            database.create_transaction(
                item_id=item_id, buyer_id=buyer_id, seller_id=seller_id, final_price=final
            )


def generate_intents(user_ids: list[int], count: int = 80) -> None:
    for _ in range(count):
        category = random.choice(CATEGORIES)
        low, high = BASE_PRICES.get(category, (10, 200))
        budget_min = round(random.uniform(low * 0.2, high * 0.35), 2)
        budget_max = round(random.uniform(max(budget_min + 10, high * 0.35), high * 0.9), 2)
        database.create_purchase_intent(
            buyer_id=random.choice(user_ids),
            category=category,
            budget_min=budget_min,
            budget_max=budget_max,
            expected_condition=random.randint(4, 10),
            campus=random.choice(CAMPUSES),
            description=f"想收一件{category}，预算合适可当天交易。",
        )


def generate_search_logs(user_ids: list[int], count: int = 220) -> None:
    words = ["耳机", "教材", "键盘", "台灯", "考研", "平板", "背包", "鼠标", "小说", "编程"]
    for _ in range(count):
        database.log_search(random.choice(user_ids), random.choice(words))


def generate_all() -> None:
    random.seed(42)
    database.init_db()
    users = generate_users(120)
    if database.table_count("items") < 500:
        generate_items_and_transactions(users, 1100)
    if database.table_count("purchase_intents") < 50:
        generate_intents(users, 80)
    if database.table_count("search_logs") < 50:
        generate_search_logs(users, 220)


if __name__ == "__main__":
    generate_all()
    print("模拟数据生成完成：测试账号 2026000001 / 密码 123456")
