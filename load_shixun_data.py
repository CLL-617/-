"""从 E:/shixun/实训/data/raw 加载真实数据并构建 campus_market.db"""
from __future__ import annotations

import random
import sqlite3
import sys
from datetime import datetime, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

import pandas as pd

from utils import CAMPUSES, CATEGORIES, COLLEGES, hash_password

RAW_DIR = Path("data/raw")
DB_PATH = Path("campus_market.db")

random.seed(42)


def _read_csv(filepath: Path) -> pd.DataFrame:
    """自动处理分号/逗号分隔和多种编码"""
    for sep in (";", ","):
        for enc in ("utf-8", "latin-1", "gbk", "cp1252"):
            try:
                df = pd.read_csv(filepath, sep=sep, encoding=enc,
                                 on_bad_lines="skip", low_memory=False)
                if len(df.columns) >= 2:
                    df.columns = [c.strip() for c in df.columns]
                    return df
            except Exception:
                continue
    raise RuntimeError(f"无法读取: {filepath}")


def _random_time(days_back: int = 365) -> str:
    dt = datetime.now() - timedelta(
        days=random.randint(0, days_back),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def _price_from_year(year: int | None) -> float:
    """根据出版年份估算原价"""
    if year is None or year < 1950:
        return round(random.uniform(15, 60), 2)
    age = max(0, 2025 - year)
    base = max(15, 80 - age * 1.5)
    return round(base + random.uniform(-10, 20), 2)


def _condition_from_year(year: int | None) -> int:
    """根据出版年份估算新旧程度"""
    if year is None:
        return random.randint(4, 8)
    age = max(0, 2025 - year)
    base = max(3, 9 - age // 3)
    return max(1, min(10, base + random.randint(-1, 1)))


def build_database(sample_size: int = 2000) -> None:
    """从原始 CSV 构建数据库（采样 sample_size 本书）"""
    print("📂 正在读取原始数据...")
    books_df = _read_csv(RAW_DIR / "Books.csv")
    users_df = _read_csv(RAW_DIR / "Users.csv")
    ratings_df = _read_csv(RAW_DIR / "Ratings.csv")
    retail_df = _read_csv(RAW_DIR / "OnlineRetail.csv")
    train_df = _read_csv(RAW_DIR / "train.csv")

    print(f"   Books: {len(books_df)}, Users: {len(users_df)}, "
          f"Ratings: {len(ratings_df)}, Retail: {len(retail_df)}, Train: {len(train_df)}")

    # 标准化列名
    books_df.columns = [c.lower().strip() for c in books_df.columns]
    users_df.columns = [c.lower().strip().replace("-", "_") for c in users_df.columns]
    ratings_df.columns = [c.lower().strip().replace("-", "_") for c in ratings_df.columns]
    retail_df.columns = [c.lower().strip() for c in retail_df.columns]
    train_df.columns = [c.lower().strip() for c in train_df.columns]

    # ---- 采样书籍 ----
    books_sample = books_df.dropna(subset=["isbn"]).drop_duplicates(subset=["isbn"])
    if len(books_sample) > sample_size:
        books_sample = books_sample.sample(n=sample_size, random_state=42)
    isbn_set = set(books_sample["isbn"].astype(str))
    print(f"   采样书籍: {len(books_sample)} 本")

    # ---- 筛选有评分的用户 ----
    ratings_filtered = ratings_df[ratings_df["isbn"].astype(str).isin(isbn_set)].copy()
    user_ids_in_ratings = ratings_filtered["user_id"].dropna().unique()
    print(f"   涉及用户: {len(user_ids_in_ratings)}")

    # ---- 连接数据库 ----
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()

    # ---- 创建表 ----
    cursor.executescript("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL UNIQUE,
            nickname TEXT NOT NULL,
            age INTEGER,
            college TEXT NOT NULL,
            contact TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            trust_score INTEGER DEFAULT 100,
            created_at TEXT NOT NULL
        );

        CREATE TABLE items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            seller_id INTEGER NOT NULL,
            ISBN TEXT,
            name TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT '书籍',
            author TEXT,
            publisher TEXT,
            year_of_publication INTEGER,
            original_price REAL NOT NULL,
            expected_price REAL,
            suggested_price REAL,
            description TEXT NOT NULL DEFAULT '',
            campus TEXT NOT NULL,
            condition_score INTEGER NOT NULL,
            negotiable INTEGER NOT NULL DEFAULT 1,
            status TEXT NOT NULL DEFAULT 'active',
            views INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (seller_id) REFERENCES users(id)
        );

        CREATE TABLE purchase_intents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            buyer_id INTEGER NOT NULL,
            category TEXT NOT NULL,
            budget_min REAL NOT NULL,
            budget_max REAL NOT NULL,
            expected_condition INTEGER NOT NULL,
            campus TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'active',
            created_at TEXT NOT NULL,
            FOREIGN KEY (buyer_id) REFERENCES users(id)
        );

        CREATE TABLE transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id INTEGER NOT NULL,
            buyer_id INTEGER NOT NULL,
            seller_id INTEGER NOT NULL,
            final_price REAL NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (item_id) REFERENCES items(id),
            FOREIGN KEY (buyer_id) REFERENCES users(id),
            FOREIGN KEY (seller_id) REFERENCES users(id)
        );

        CREATE TABLE ratings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            isbn TEXT NOT NULL,
            rating_score INTEGER NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_id INTEGER NOT NULL,
            receiver_id INTEGER NOT NULL,
            item_id INTEGER,
            intent_id INTEGER,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            read_at TEXT,
            FOREIGN KEY (sender_id) REFERENCES users(id),
            FOREIGN KEY (receiver_id) REFERENCES users(id),
            FOREIGN KEY (item_id) REFERENCES items(id),
            FOREIGN KEY (intent_id) REFERENCES purchase_intents(id)
        );

        CREATE TABLE search_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            keyword TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        );

        CREATE TABLE pricing_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_id INTEGER,
            suggested_price REAL,
            battery_power REAL, blue INTEGER, clock_speed REAL,
            dual_sim INTEGER, fc REAL, four_g INTEGER,
            int_memory REAL, m_dep REAL, mobile_wt REAL,
            n_cores INTEGER, pc REAL, px_height REAL,
            px_width REAL, ram REAL, sc_h REAL, sc_w REAL,
            talk_time REAL, three_g INTEGER,
            touch_screen INTEGER, wifi INTEGER,
            price_range INTEGER,
            created_at TEXT NOT NULL,
            FOREIGN KEY (item_id) REFERENCES items(id)
        );
    """)
    conn.commit()
    print("✅ 表结构已创建")

    # ---- 导入用户 ----
    print("👤 导入用户...")
    default_pw = hash_password("123456")
    user_map: dict[int, int] = {}  # User-ID -> internal id
    user_rows = []
    for uid in sorted(user_ids_in_ratings)[:5000]:
        uid = int(uid)
        age_row = users_df[users_df["user_id"] == uid]
        age = int(age_row.iloc[0]["age"]) if not age_row.empty and pd.notna(age_row.iloc[0].get("age")) else random.randint(18, 26)
        student_id = f"2026{uid:06d}"
        user_rows.append((student_id, f"同学{uid}", age, random.choice(COLLEGES),
                          f"user{uid}@campus.edu", default_pw, _random_time(365)))

    cursor.executemany(
        "INSERT INTO users (student_id, nickname, age, college, contact, password_hash, created_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)", user_rows
    )
    conn.commit()

    rows = cursor.execute("SELECT id, student_id FROM users").fetchall()
    for internal_id, sid in rows:
        orig_uid = int(sid.replace("2026", ""))
        user_map[orig_uid] = internal_id
    print(f"   已导入 {len(user_map)} 个用户")

    # ---- 导入书籍作为物品 ----
    print("📚 导入书籍...")
    item_map: dict[str, int] = {}  # ISBN -> item_id
    seller_ids = list(user_map.values())
    item_rows = []
    for _, row in books_sample.iterrows():
        isbn = str(row["isbn"]).strip()
        title = str(row.get("title", "未知书名")).strip()[:80]
        author = str(row.get("author", "未知")).strip()[:60]
        publisher = str(row.get("publisher", "未知")).strip()[:60]
        year = None
        try:
            y = row.get("year") or row.get("year_of_publication")
            if pd.notna(y):
                year = int(float(y))
                if year < 1900 or year > 2030:
                    year = None
        except (ValueError, TypeError):
            year = None

        original_price = _price_from_year(year)
        condition = _condition_from_year(year)
        condition_factor = 0.2 + condition / 12
        expected = round(original_price * condition_factor * random.uniform(0.85, 1.15), 2)
        expected = max(1.0, min(expected, original_price * 1.2))
        suggested = round(expected * random.uniform(0.95, 1.05), 2)
        status = "sold" if random.random() < 0.4 else "active"

        item_rows.append((
            random.choice(seller_ids), isbn, title, "书籍",
            author, publisher, year, original_price, expected, suggested,
            f"《{title}》二手转让，{author} 著，{publisher if publisher != '未知' else ''}。",
            random.choice(CAMPUSES), condition,
            1 if random.random() < 0.7 else 0,
            status, random.randint(0, 150), _random_time(180), _random_time(180)
        ))

    cursor.executemany(
        "INSERT INTO items (seller_id, ISBN, name, category, author, publisher, "
        "year_of_publication, original_price, expected_price, suggested_price, "
        "description, campus, condition_score, negotiable, status, views, created_at, updated_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", item_rows
    )
    conn.commit()

    rows = cursor.execute("SELECT id, ISBN FROM items WHERE ISBN IS NOT NULL").fetchall()
    for item_id, isbn in rows:
        item_map[str(isbn).strip()] = item_id
    print(f"   已导入 {len(item_map)} 本书籍")

    # ---- 导入评分 ----
    print("⭐ 导入评分...")
    rating_rows = []
    for _, row in ratings_filtered.iterrows():
        uid = int(row["user_id"]) if pd.notna(row["user_id"]) else None
        isbn = str(row["isbn"]).strip()
        score = int(row["rating"]) if pd.notna(row.get("rating")) else 0
        if uid and uid in user_map and isbn in item_map and 0 <= score <= 5:
            rating_rows.append((user_map[uid], isbn, score, _random_time(365)))

    if rating_rows:
        cursor.executemany(
            "INSERT INTO ratings (user_id, isbn, rating_score, created_at) VALUES (?, ?, ?, ?)",
            rating_rows
        )
        conn.commit()
    print(f"   已导入 {len(rating_rows)} 条评分")

    # ---- 从评分生成交易记录 ----
    print("💰 生成交易记录...")
    sold_items = cursor.execute(
        "SELECT id, seller_id, expected_price FROM items WHERE status = 'sold'"
    ).fetchall()
    tx_rows = []
    for item_id, seller_id, exp_price in sold_items:
        buyer_id = random.choice([sid for sid in seller_ids if sid != seller_id])
        final_price = round(exp_price * random.uniform(0.85, 1.05), 2) if exp_price else round(random.uniform(10, 80), 2)
        tx_rows.append((item_id, buyer_id, seller_id, final_price, _random_time(180)))

    cursor.executemany(
        "INSERT INTO transactions (item_id, buyer_id, seller_id, final_price, created_at) "
        "VALUES (?, ?, ?, ?, ?)", tx_rows
    )
    conn.commit()
    print(f"   已生成 {len(tx_rows)} 条交易记录")

    # ---- 从 OnlineRetail 导入生活用品（在售物品 + 交易记录）----
    print("🛒 导入生活用品数据...")
    retail_sample = retail_df.dropna(subset=["unitprice"])
    retail_sample = retail_sample[retail_sample["unitprice"] > 0.1]
    # 按商品描述去重，保留单价最高的
    retail_sample = retail_sample.copy()
    retail_sample["description"] = retail_sample["description"].astype(str).str.strip()
    retail_sample = retail_sample[retail_sample["description"].str.len() > 2]
    retail_sample = retail_sample.drop_duplicates(subset=["description"], keep="first")
    if len(retail_sample) > 800:
        retail_sample = retail_sample.sample(n=800, random_state=42)

    retail_item_count = 0
    retail_tx_rows = []
    for _, row in retail_sample.iterrows():
        unit_price = float(row["unitprice"])
        desc = str(row.get("description", "生活用品"))[:80]
        stockcode = str(row.get("stockcode", ""))
        original_price = round(unit_price * random.uniform(3, 8), 2)  # 原价为单价的3-8倍
        condition = random.randint(4, 9)
        condition_factor = 0.2 + condition / 12
        expected = round(original_price * condition_factor * random.uniform(0.8, 1.1), 2)
        expected = max(1.0, min(expected, original_price * 1.2))
        suggested = round(expected * random.uniform(0.9, 1.1), 2)
        status = "active" if random.random() < 0.7 else "sold"  # 70%在售

        seller_id = random.choice(seller_ids)
        cursor.execute(
            "INSERT INTO items (seller_id, ISBN, name, category, original_price, expected_price, "
            "suggested_price, description, campus, condition_score, negotiable, status, views, "
            "created_at, updated_at) VALUES (?, NULL, ?, '生活', ?, ?, ?, ?, ?, ?, 1, ?, ?, ?, ?)",
            (seller_id, desc, original_price, expected, suggested,
             f"商品编号：{stockcode}，二手转让。",
             random.choice(CAMPUSES), condition,
             status, random.randint(0, 80),
             _random_time(180), _random_time(180))
        )
        retail_item_id = cursor.lastrowid
        retail_item_count += 1

        # 已售的生成交易记录
        if status == "sold":
            buyer_id = random.choice([sid for sid in seller_ids if sid != seller_id])
            final_price = round(expected * random.uniform(0.85, 1.05), 2)
            retail_tx_rows.append((retail_item_id, buyer_id, seller_id, final_price, _random_time(180)))

    if retail_tx_rows:
        cursor.executemany(
            "INSERT INTO transactions (item_id, buyer_id, seller_id, final_price, created_at) "
            "VALUES (?, ?, ?, ?, ?)", retail_tx_rows
        )
    conn.commit()
    print(f"   已导入 {retail_item_count} 件生活用品（{len(retail_tx_rows)} 条交易记录）")

    # ---- 导入手机数据（作为数码类在售物品 + 定价历史）----
    print("📱 导入手机数码数据...")
    phone_brands = ["华为", "小米", "OPPO", "vivo", "三星", "苹果", "荣耀", "一加", "魅族", "真我"]
    phone_models = ["Pro", "Ultra", "SE", "Plus", "Lite", "Max", "Note", "X", "S"]
    phone_rows = []
    phone_item_count = 0
    for idx, row in train_df.iterrows():
        price_range = int(row["price_range"])
        price_map = {0: (500, 1500), 1: (1500, 3000), 2: (3000, 5000), 3: (5000, 8000)}
        low, high = price_map.get(price_range, (1000, 3000))
        suggested_price = round(random.uniform(low, high), 2)
        original_price = round(suggested_price * random.uniform(1.2, 1.8), 2)
        condition = random.randint(5, 10)
        brand = random.choice(phone_brands)
        model = f"{brand} {random.choice(phone_models)} {random.randint(10,99)}"
        ram = int(row.get("ram", 0))
        storage = int(row.get("int_memory", 0))
        battery = int(row.get("battery_power", 0))
        desc = f"{brand}手机，{ram}GB运存，{storage}GB存储，{battery}mAh电池"

        status = "active" if random.random() < 0.75 else "sold"
        seller_id = random.choice(seller_ids)
        cursor.execute(
            "INSERT INTO items (seller_id, ISBN, name, category, original_price, expected_price, "
            "suggested_price, description, campus, condition_score, negotiable, status, views, "
            "created_at, updated_at) VALUES (?, NULL, ?, '数码', ?, ?, ?, ?, ?, ?, 1, ?, ?, ?, ?)",
            (seller_id, model, original_price, round(suggested_price * 0.9, 2), suggested_price,
             desc, random.choice(CAMPUSES), condition,
             status, random.randint(0, 120),
             _random_time(180), _random_time(180))
        )
        phone_item_id = cursor.lastrowid
        phone_item_count += 1

        # 定价历史
        phone_rows.append((
            phone_item_id,
            int(row.get("battery_power", 0)), int(row.get("blue", 0)),
            float(row.get("clock_speed", 0)), int(row.get("dual_sim", 0)),
            float(row.get("fc", 0)), int(row.get("four_g", 0)),
            float(row.get("int_memory", 0)), float(row.get("m_dep", 0)),
            float(row.get("mobile_wt", 0)), int(row.get("n_cores", 0)),
            float(row.get("pc", 0)), float(row.get("px_height", 0)),
            float(row.get("px_width", 0)), float(row.get("ram", 0)),
            float(row.get("sc_h", 0)), float(row.get("sc_w", 0)),
            float(row.get("talk_time", 0)), int(row.get("three_g", 0)),
            int(row.get("touch_screen", 0)), int(row.get("wifi", 0)),
            price_range, suggested_price, _random_time(180)
        ))

        # 已售的生成交易记录
        if status == "sold":
            buyer_id = random.choice([sid for sid in seller_ids if sid != seller_id])
            final_price = round(suggested_price * random.uniform(0.9, 1.05), 2)
            cursor.execute(
                "INSERT INTO transactions (item_id, buyer_id, seller_id, final_price, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (phone_item_id, buyer_id, seller_id, final_price, _random_time(180))
            )

    if phone_rows:
        cursor.executemany(
            "INSERT INTO pricing_history (item_id, battery_power, blue, clock_speed, dual_sim, fc, four_g, "
            "int_memory, m_dep, mobile_wt, n_cores, pc, px_height, px_width, ram, sc_h, sc_w, "
            "talk_time, three_g, touch_screen, wifi, price_range, suggested_price, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            phone_rows
        )
        conn.commit()
    print(f"   已导入 {phone_item_count} 件数码产品 + {len(phone_rows)} 条定价数据")

    # ---- 生成求购意向 ----
    print("📝 生成求购意向...")
    intent_templates = {
        "书籍": [
            "想收一本二手教材，价格合适可当面交易。",
            "求购考研复习资料，新旧不限。",
            "需要二手小说，最好是近期出版的。",
        ],
        "数码": [
            "求购二手手机，预算有限，成色不限。",
            "想收一台二手平板，用于学习记笔记。",
            "求购二手笔记本电脑，学生党预算有限。",
        ],
        "生活": [
            "求购二手台灯或收纳用品，宿舍用。",
            "想收个二手背包或水杯，价格实惠就好。",
            "求购二手生活日用品，可当面验货。",
        ],
        "其他": [
            "求购二手乐器或运动器材。",
            "想收一些二手文具或办公用品。",
            "求购闲置物品，价格合适就收。",
        ],
    }
    intent_rows = []
    categories = list(intent_templates.keys())
    for _ in range(80):
        buyer_id = random.choice(seller_ids)
        cat = random.choice(categories)
        if cat == "数码":
            budget_min = round(random.uniform(100, 500), 2)
            budget_max = round(random.uniform(500, 2000), 2)
        elif cat == "生活":
            budget_min = round(random.uniform(5, 30), 2)
            budget_max = round(random.uniform(30, 100), 2)
        else:
            budget_min = round(random.uniform(5, 40), 2)
            budget_max = round(random.uniform(max(budget_min + 5, 40), 150), 2)
        desc = random.choice(intent_templates[cat])
        intent_rows.append((
            buyer_id, cat, budget_min, budget_max,
            random.randint(4, 10), random.choice(CAMPUSES),
            desc, _random_time(120)
        ))
    cursor.executemany(
        "INSERT INTO purchase_intents (buyer_id, category, budget_min, budget_max, "
        "expected_condition, campus, description, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        intent_rows
    )
    conn.commit()
    print(f"   已生成 {len(intent_rows)} 条求购意向")

    # ---- 生成搜索日志 ----
    print("🔍 生成搜索日志...")
    search_words = [
        "教材", "小说", "计算机", "英语", "数学", "文学", "历史", "编程", "考研", "经济学",
        "手机", "耳机", "充电器", "平板", "电脑", "键盘", "鼠标", "U盘", "硬盘", "显示器",
        "台灯", "背包", "水杯", "收纳", "衣架", "风扇", "插排", "文具", "笔记本", "计算器",
        "二手", "便宜", "急出", "当面交易", "九成新",
    ]
    search_rows = []
    for _ in range(300):
        search_rows.append((random.choice(seller_ids), random.choice(search_words), _random_time(90)))
    cursor.executemany(
        "INSERT INTO search_logs (user_id, keyword, created_at) VALUES (?, ?, ?)", search_rows
    )
    conn.commit()
    print(f"   已生成 {len(search_rows)} 条搜索记录")

    conn.close()

    # 确保测试账号存在
    try:
        test_user = database.get_user_by_student_id("202600276725")
        if not test_user:
            database.create_user("202600276725", "测试用户", "计算机学院",
                                 "test@campus.edu", hash_password("123456"), 20)
    except Exception:
        pass

    # 统计
    conn = sqlite3.connect(str(DB_PATH))
    tables = ["users", "items", "transactions", "ratings", "purchase_intents",
              "pricing_history", "search_logs"]
    print("\n📊 数据库统计:")
    for t in tables:
        count = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        print(f"   {t}: {count}")
    conn.close()
    print(f"\n🎉 数据库构建完成: {DB_PATH}")
    print("   测试账号: 学号 202600276725 / 密码 123456")


if __name__ == "__main__":
    build_database()
