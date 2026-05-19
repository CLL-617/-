from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any, Iterator

DB_PATH = Path("campus_market.db")


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def rows_to_dicts(rows: list[sqlite3.Row]) -> list[dict[str, Any]]:
    return [dict(row) for row in rows]


def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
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

            CREATE TABLE IF NOT EXISTS items (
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

            CREATE TABLE IF NOT EXISTS purchase_intents (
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

            CREATE TABLE IF NOT EXISTS transactions (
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

            CREATE TABLE IF NOT EXISTS ratings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                isbn TEXT NOT NULL,
                rating_score INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS messages (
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

            CREATE TABLE IF NOT EXISTS search_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                keyword TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id)
            );

            CREATE TABLE IF NOT EXISTS pricing_history (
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
            """
        )


def table_count(table_name: str) -> int:
    allowed = {"users", "items", "purchase_intents", "transactions",
               "messages", "search_logs", "ratings", "pricing_history"}
    if table_name not in allowed:
        raise ValueError("Invalid table name")
    with get_connection() as conn:
        return int(conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0])


def create_user(student_id: str, nickname: str, college: str,
                contact: str, password_hash: str, age: int | None = None) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO users (student_id, nickname, age, college, contact, password_hash, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (student_id, nickname, age, college, contact, password_hash, now_str()),
        )
        return int(cur.lastrowid)


def get_user_by_student_id(student_id: str) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM users WHERE student_id = ?", (student_id,)).fetchone()
        return dict(row) if row else None


def get_user_by_id(user_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
        return dict(row) if row else None


def update_user(user_id: int, nickname: str, college: str, contact: str) -> None:
    with get_connection() as conn:
        conn.execute(
            "UPDATE users SET nickname = ?, college = ?, contact = ? WHERE id = ?",
            (nickname, college, contact, user_id),
        )


def list_users() -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(conn.execute("SELECT * FROM users ORDER BY id").fetchall())


def create_item(
    seller_id: int,
    name: str,
    category: str,
    original_price: float,
    expected_price: float | None,
    suggested_price: float | None,
    description: str,
    campus: str,
    condition_score: int,
    negotiable: bool,
    status: str = "active",
    views: int = 0,
    created_at: str | None = None,
    isbn: str | None = None,
    author: str | None = None,
    publisher: str | None = None,
    year_of_publication: int | None = None,
) -> int:
    created = created_at or now_str()
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO items ("
            "seller_id, ISBN, name, category, author, publisher, year_of_publication, "
            "original_price, expected_price, suggested_price, description, campus, "
            "condition_score, negotiable, status, views, created_at, updated_at"
            ") VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (seller_id, isbn, name, category, author, publisher, year_of_publication,
             original_price, expected_price, suggested_price, description, campus,
             condition_score, 1 if negotiable else 0, status, views, created, created),
        )
        return int(cur.lastrowid)


def update_item(
    item_id: int, seller_id: int, name: str, expected_price: float | None,
    description: str, campus: str, condition_score: int, negotiable: bool, status: str,
) -> None:
    with get_connection() as conn:
        conn.execute(
            "UPDATE items SET name = ?, expected_price = ?, description = ?, campus = ?, "
            "condition_score = ?, negotiable = ?, status = ?, updated_at = ? "
            "WHERE id = ? AND seller_id = ?",
            (name, expected_price, description, campus, condition_score,
             1 if negotiable else 0, status, now_str(), item_id, seller_id),
        )


def get_item(item_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT i.*, u.nickname AS seller_name, u.contact AS seller_contact "
            "FROM items i JOIN users u ON i.seller_id = u.id WHERE i.id = ?",
            (item_id,),
        ).fetchone()
        return dict(row) if row else None


def list_items(status: str | None = None, seller_id: int | None = None) -> list[dict[str, Any]]:
    query = (
        "SELECT i.*, u.nickname AS seller_name, u.contact AS seller_contact "
        "FROM items i JOIN users u ON i.seller_id = u.id WHERE 1 = 1"
    )
    params: list[Any] = []
    if status:
        query += " AND i.status = ?"
        params.append(status)
    if seller_id is not None:
        query += " AND i.seller_id = ?"
        params.append(seller_id)
    query += " ORDER BY i.created_at DESC"
    with get_connection() as conn:
        return rows_to_dicts(conn.execute(query, params).fetchall())


def search_items(
    keyword: str = "",
    category: str | None = None,
    campus: str | None = None,
    min_price: float | None = None,
    max_price: float | None = None,
    sort_by: str = "最新发布",
) -> list[dict[str, Any]]:
    query = (
        "SELECT i.*, u.nickname AS seller_name, u.contact AS seller_contact, "
        "COALESCE(i.expected_price, i.suggested_price, i.original_price) AS display_price "
        "FROM items i JOIN users u ON i.seller_id = u.id WHERE i.status = 'active'"
    )
    params: list[Any] = []
    if keyword:
        query += " AND (i.name LIKE ? OR i.description LIKE ? OR i.author LIKE ? OR i.ISBN LIKE ?)"
        like = f"%{keyword}%"
        params.extend([like, like, like, like])
    if category and category != "全部":
        query += " AND i.category = ?"
        params.append(category)
    if campus and campus != "全部":
        query += " AND i.campus = ?"
        params.append(campus)
    if min_price is not None:
        query += " AND COALESCE(i.expected_price, i.suggested_price, i.original_price) >= ?"
        params.append(min_price)
    if max_price is not None:
        query += " AND COALESCE(i.expected_price, i.suggested_price, i.original_price) <= ?"
        params.append(max_price)
    order_map = {
        "最新发布": "i.created_at DESC",
        "价格从低到高": "display_price ASC",
        "价格从高到低": "display_price DESC",
        "新旧程度最高": "i.condition_score DESC",
        "浏览最多": "i.views DESC",
        "出版年份最新": "i.year_of_publication DESC",
    }
    query += f" ORDER BY {order_map.get(sort_by, 'i.created_at DESC')}"
    with get_connection() as conn:
        return rows_to_dicts(conn.execute(query, params).fetchall())


def increment_item_views(item_id: int) -> None:
    with get_connection() as conn:
        conn.execute("UPDATE items SET views = views + 1 WHERE id = ?", (item_id,))


def create_purchase_intent(
    buyer_id: int, category: str, budget_min: float, budget_max: float,
    expected_condition: int, campus: str, description: str,
) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO purchase_intents "
            "(buyer_id, category, budget_min, budget_max, expected_condition, campus, description, status, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, 'active', ?)",
            (buyer_id, category, budget_min, budget_max, expected_condition, campus, description, now_str()),
        )
        return int(cur.lastrowid)


def update_intent_status(intent_id: int, buyer_id: int, status: str) -> None:
    with get_connection() as conn:
        conn.execute("UPDATE purchase_intents SET status = ? WHERE id = ? AND buyer_id = ?",
                      (status, intent_id, buyer_id))


def get_intent(intent_id: int) -> dict[str, Any] | None:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT p.*, u.nickname AS buyer_name, u.contact AS buyer_contact "
            "FROM purchase_intents p JOIN users u ON p.buyer_id = u.id WHERE p.id = ?",
            (intent_id,),
        ).fetchone()
        return dict(row) if row else None


def list_intents(status: str | None = None, buyer_id: int | None = None) -> list[dict[str, Any]]:
    query = (
        "SELECT p.*, u.nickname AS buyer_name, u.contact AS buyer_contact "
        "FROM purchase_intents p JOIN users u ON p.buyer_id = u.id WHERE 1 = 1"
    )
    params: list[Any] = []
    if status:
        query += " AND p.status = ?"
        params.append(status)
    if buyer_id is not None:
        query += " AND p.buyer_id = ?"
        params.append(buyer_id)
    query += " ORDER BY p.created_at DESC"
    with get_connection() as conn:
        return rows_to_dicts(conn.execute(query, params).fetchall())


def create_transaction(item_id: int, buyer_id: int, seller_id: int, final_price: float) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO transactions (item_id, buyer_id, seller_id, final_price, created_at) "
            "VALUES (?, ?, ?, ?, ?)",
            (item_id, buyer_id, seller_id, final_price, now_str()),
        )
        conn.execute("UPDATE items SET status = 'sold', updated_at = ? WHERE id = ?", (now_str(), item_id))
        return int(cur.lastrowid)


def list_transactions(limit: int | None = None) -> list[dict[str, Any]]:
    query = (
        "SELECT t.*, i.name AS item_name, i.category, "
        "su.nickname AS seller_name, bu.nickname AS buyer_name "
        "FROM transactions t "
        "JOIN items i ON t.item_id = i.id "
        "JOIN users su ON t.seller_id = su.id "
        "JOIN users bu ON t.buyer_id = bu.id "
        "ORDER BY t.created_at DESC"
    )
    params: list[Any] = []
    if limit:
        query += " LIMIT ?"
        params.append(limit)
    with get_connection() as conn:
        return rows_to_dicts(conn.execute(query, params).fetchall())


def create_message(sender_id: int, receiver_id: int, item_id: int | None,
                   intent_id: int | None, content: str) -> int:
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO messages (sender_id, receiver_id, item_id, intent_id, content, created_at) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (sender_id, receiver_id, item_id, intent_id, content, now_str()),
        )
        return int(cur.lastrowid)


def list_messages(user_id: int) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT m.*, su.nickname AS sender_name, ru.nickname AS receiver_name, "
                "i.name AS item_name, p.category AS intent_category "
                "FROM messages m "
                "JOIN users su ON m.sender_id = su.id "
                "JOIN users ru ON m.receiver_id = ru.id "
                "LEFT JOIN items i ON m.item_id = i.id "
                "LEFT JOIN purchase_intents p ON m.intent_id = p.id "
                "WHERE m.sender_id = ? OR m.receiver_id = ? "
                "ORDER BY m.created_at DESC",
                (user_id, user_id),
            ).fetchall()
        )


def log_search(user_id: int | None, keyword: str) -> None:
    keyword = keyword.strip()
    if not keyword:
        return
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO search_logs (user_id, keyword, created_at) VALUES (?, ?, ?)",
            (user_id, keyword, now_str()),
        )


def get_dashboard_stats() -> dict[str, int]:
    today = datetime.now().strftime("%Y-%m-%d")
    month = datetime.now().strftime("%Y-%m")
    with get_connection() as conn:
        return {
            "active_items": int(conn.execute(
                "SELECT COUNT(*) FROM items WHERE status = 'active'").fetchone()[0]),
            "today_new": int(conn.execute(
                "SELECT COUNT(*) FROM items WHERE date(created_at) = ?", (today,)).fetchone()[0]),
            "month_transactions": int(conn.execute(
                "SELECT COUNT(*) FROM transactions WHERE substr(created_at, 1, 7) = ?",
                (month,)).fetchone()[0]),
            "total_users": int(conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]),
            "total_ratings": int(conn.execute("SELECT COUNT(*) FROM ratings").fetchone()[0]),
            "total_books": int(conn.execute(
                "SELECT COUNT(*) FROM items WHERE category = '书籍'").fetchone()[0]),
        }


def get_publish_trend(days: int = 7) -> list[dict[str, Any]]:
    start = (datetime.now() - timedelta(days=days - 1)).strftime("%Y-%m-%d")
    with get_connection() as conn:
        rows = rows_to_dicts(
            conn.execute(
                "SELECT date(created_at) AS day, COUNT(*) AS count "
                "FROM items WHERE date(created_at) >= ? "
                "GROUP BY date(created_at) ORDER BY day",
                (start,),
            ).fetchall()
        )
    existing = {row["day"]: row["count"] for row in rows}
    return [
        {"day": (datetime.now() - timedelta(days=days - 1 - i)).strftime("%Y-%m-%d"),
         "count": existing.get(
             (datetime.now() - timedelta(days=days - 1 - i)).strftime("%Y-%m-%d"), 0)}
        for i in range(days)
    ]


def get_category_counts() -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT category, COUNT(*) AS count FROM items "
                "WHERE status = 'active' GROUP BY category ORDER BY count DESC"
            ).fetchall()
        )


def get_active_prices() -> list[float]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT COALESCE(expected_price, suggested_price, original_price) AS price "
            "FROM items WHERE status = 'active'"
        ).fetchall()
        return [float(row["price"]) for row in rows]


def get_top_search_terms(limit: int = 10) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT keyword, COUNT(*) AS count FROM search_logs "
                "GROUP BY keyword ORDER BY count DESC, keyword LIMIT ?",
                (limit,),
            ).fetchall()
        )


def get_recent_items(limit: int = 5) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT i.*, u.nickname AS seller_name "
                "FROM items i JOIN users u ON i.seller_id = u.id "
                "ORDER BY i.created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        )


def get_recent_intents(limit: int = 3) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT p.*, u.nickname AS buyer_name "
                "FROM purchase_intents p JOIN users u ON p.buyer_id = u.id "
                "ORDER BY p.created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        )


def get_training_rows() -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT i.id AS item_id, i.category, i.original_price, i.expected_price, "
                "i.condition_score, i.views, i.ISBN, i.author, i.publisher, "
                "i.year_of_publication, i.created_at, "
                "t.final_price, t.created_at AS sold_at "
                "FROM transactions t JOIN items i ON t.item_id = i.id"
            ).fetchall()
        )


def get_category_average_price(category: str) -> float | None:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT AVG(t.final_price) AS avg_price "
            "FROM transactions t JOIN items i ON t.item_id = i.id "
            "WHERE i.category = ?",
            (category,),
        ).fetchone()
        return float(row["avg_price"]) if row and row["avg_price"] is not None else None


def get_ratings_for_isbn(isbn: str) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT r.*, u.nickname FROM ratings r "
                "JOIN users u ON r.user_id = u.id WHERE r.isbn = ? ORDER BY r.created_at DESC",
                (isbn,),
            ).fetchall()
        )


def get_user_rating_count(user_id: int) -> int:
    with get_connection() as conn:
        return int(conn.execute(
            "SELECT COUNT(*) FROM ratings WHERE user_id = ?", (user_id,)
        ).fetchone()[0])


def get_pricing_history(limit: int = 100) -> list[dict[str, Any]]:
    with get_connection() as conn:
        return rows_to_dicts(
            conn.execute(
                "SELECT * FROM pricing_history ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        )
