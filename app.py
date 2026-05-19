from __future__ import annotations

import base64
from pathlib import Path
from typing import Any

import pandas as pd
import plotly.express as px
import streamlit as st

import database
import matching
import models
from utils import (
    CAMPUSES,
    CATEGORIES,
    COLLEGES,
    display_price,
    format_price,
    hash_password,
    short_time,
    validate_intent_payload,
    validate_item_payload,
    validate_required_text,
    validate_student_id,
    verify_password,
)

st.set_page_config(page_title="中科院二手市场", page_icon="🏫", layout="wide")

BACKGROUND_IMAGE_PATH = Path(__file__).with_name("background.jpg")


def background_css() -> str:
    if not BACKGROUND_IMAGE_PATH.exists():
        return ""
    encoded = base64.b64encode(BACKGROUND_IMAGE_PATH.read_bytes()).decode("utf-8")
    return f"""
            background-image:
                linear-gradient(rgba(248, 250, 252, 0.72), rgba(248, 250, 252, 0.72)),
                url('data:image/jpeg;base64,{encoded}');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
    """


def inject_theme() -> None:
    app_background = background_css() or """
            background:
                radial-gradient(circle at top left, rgba(37, 99, 235, 0.12), transparent 34rem),
                linear-gradient(135deg, #f8fafc 0%, #eef2ff 45%, #f8fafc 100%);
    """
    st.markdown(
        """
        <style>
        :root {
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --soft: #eff6ff;
            --card: rgba(255, 255, 255, 0.92);
            --text: #172033;
            --muted: #64748b;
        }

        .stApp {
            __APP_BACKGROUND__
            color: var(--text);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #ffffff 0%, #eff6ff 100%);
            border-right: 1px solid rgba(37, 99, 235, 0.12);
        }

        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3 {
            color: var(--primary-dark);
        }

        .block-container {
            padding-top: 1.7rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3 {
            letter-spacing: -0.02em;
        }

        div[data-testid="stMetric"] {
            background: var(--card);
            border: 1px solid rgba(37, 99, 235, 0.13);
            border-radius: 18px;
            padding: 1rem 1.1rem;
            box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
        }

        [data-testid="stMetricLabel"] p {
            color: var(--muted);
            font-weight: 600;
        }

        [data-testid="stMetricValue"] {
            color: var(--primary-dark);
            font-weight: 800;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 18px;
            border-color: rgba(37, 99, 235, 0.16) !important;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.06);
            background: var(--card);
        }

        .stButton > button, .stFormSubmitButton > button {
            border: 0;
            border-radius: 999px;
            background: linear-gradient(135deg, var(--primary), #3b82f6);
            color: white;
            font-weight: 700;
            box-shadow: 0 8px 18px rgba(37, 99, 235, 0.25);
            transition: transform 0.18s ease, box-shadow 0.18s ease;
        }

        .stButton > button:hover, .stFormSubmitButton > button:hover {
            color: white;
            transform: translateY(-1px);
            box-shadow: 0 12px 24px rgba(37, 99, 235, 0.32);
        }

        .stTextInput input, .stNumberInput input, .stTextArea textarea {
            border-radius: 12px;
        }

        div[data-baseweb="select"] > div,
        div[data-baseweb="input"] > div,
        textarea {
            border-radius: 12px !important;
        }

        .hero-card {
            padding: 1.4rem 1.6rem;
            border-radius: 24px;
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.95), rgba(99, 102, 241, 0.92));
            color: white;
            box-shadow: 0 18px 38px rgba(37, 99, 235, 0.24);
            margin-bottom: 1.3rem;
        }

        .hero-card h1 {
            color: white;
            margin: 0;
        }

        .hero-card p {
            margin: 0.45rem 0 0;
            opacity: 0.92;
        }

        .book-card {
            padding: 1rem 1.2rem;
            border-radius: 16px;
            background: var(--card);
            border: 1px solid rgba(37, 99, 235, 0.1);
            margin-bottom: 0.8rem;
        }

        .book-meta {
            color: var(--muted);
            font-size: 0.85rem;
        }
        </style>
        """.replace("__APP_BACKGROUND__", app_background),
        unsafe_allow_html=True,
    )


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f'<div class="hero-card"><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )


def rerun() -> None:
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()


@st.cache_resource(show_spinner=False)
def ensure_system_ready() -> dict[str, Any]:
    database.init_db()
    # 如果数据库为空，尝试从 shixun 数据导入
    if database.table_count("users") < 10:
        try:
            import load_shixun_data
            load_shixun_data.build_database(sample_size=2000)
        except Exception:
            import generate_mock_data
            generate_mock_data.generate_all()
    return models.ensure_model()


def current_user() -> dict[str, Any] | None:
    user_id = st.session_state.get("user_id")
    if user_id is None:
        return None
    return database.get_user_by_id(int(user_id))


def login_page() -> None:
    hero("🏫 中科院二手市场",
         "面向中科院校园场景的智能定价、精准匹配、安全二手交易。")
    tab_login, tab_register = st.tabs(["登录", "注册"])

    with tab_login:
        with st.form("login_form"):
            student_id = st.text_input("学号", value="202600276725")
            password = st.text_input("密码", type="password", value="123456")
            submitted = st.form_submit_button("登录")
        if submitted:
            user = database.get_user_by_student_id(student_id.strip())
            if user and verify_password(password, user["password_hash"]):
                st.session_state["user_id"] = user["id"]
                st.success("登录成功")
                rerun()
            else:
                st.error("学号或密码错误。")

    with tab_register:
        with st.form("register_form"):
            new_student_id = st.text_input("学号", key="reg_student_id")
            nickname = st.text_input("昵称")
            age = st.number_input("年龄", min_value=16, max_value=40, value=20)
            college = st.selectbox("学院", COLLEGES)
            contact = st.text_input("联系方式")
            password = st.text_input("密码", type="password", key="reg_password")
            submitted = st.form_submit_button("注册并登录")
        if submitted:
            errors: list[str] = []
            for ok, msg in [
                validate_student_id(new_student_id),
                validate_required_text(nickname, "昵称", 40),
                validate_required_text(contact, "联系方式", 80),
            ]:
                if not ok:
                    errors.append(msg)
            if len(password) < 6:
                errors.append("密码至少 6 位。")
            if database.get_user_by_student_id(new_student_id.strip()):
                errors.append("该学号已注册。")
            if errors:
                for error in errors:
                    st.error(error)
            else:
                user_id = database.create_user(
                    new_student_id.strip(), nickname.strip(), college,
                    contact.strip(), hash_password(password), int(age)
                )
                st.session_state["user_id"] = user_id
                st.success("注册成功")
                rerun()


def sidebar(user: dict[str, Any], metrics: dict[str, Any]) -> str:
    st.sidebar.title("🏫 中科院二手市场")
    st.sidebar.write(f"当前用户：{user['nickname']}")
    st.sidebar.caption(f"学号：{user['student_id']}")
    if user.get("age"):
        st.sidebar.caption(f"年龄：{user['age']}")
    st.sidebar.divider()
    st.sidebar.subheader("定价模型指标")
    if metrics:
        st.sidebar.metric("MAE", f"{float(metrics.get('mae', 0)):.2f}")
        st.sidebar.metric("R²", f"{float(metrics.get('r2', 0)):.3f}")
        st.sidebar.caption(f"训练样本：{int(float(metrics.get('samples', 0)))}")
    else:
        st.sidebar.info("模型指标暂不可用")
    st.sidebar.divider()
    page = st.sidebar.radio(
        "功能导航",
        ["实况看板", "发布物品", "浏览物品", "我的物品", "求购意向",
         "智能匹配", "消息中心", "评分记录", "个人资料"],
    )
    if st.sidebar.button("退出登录"):
        st.session_state.pop("user_id", None)
        rerun()
    return page


def dashboard_page() -> None:
    hero("📊 实况看板", "实时掌握中科院二手市场动态、交易热度与智能定价模型表现。")
    col_refresh, _ = st.columns([1, 5])
    with col_refresh:
        if st.button("手动刷新"):
            rerun()
    try:
        st.autorefresh(interval=30_000, key="dashboard_refresh")
    except Exception:
        pass

    stats = database.get_dashboard_stats()
    cols = st.columns(5)
    cols[0].metric("在售物品", stats["active_items"])
    cols[1].metric("总用户数", stats["total_users"])
    cols[2].metric("总评分", stats.get("total_ratings", 0))
    cols[3].metric("物品总数", stats.get("total_books", 0))
    cols[4].metric("本月成交", stats["month_transactions"])

    trend = pd.DataFrame(database.get_publish_trend())
    categories = pd.DataFrame(database.get_category_counts())
    prices = pd.DataFrame({"price": database.get_active_prices()})
    searches = pd.DataFrame(database.get_top_search_terms())

    chart_cols = st.columns(2)
    with chart_cols[0]:
        st.plotly_chart(
            px.line(trend, x="day", y="count", markers=True, title="近7天发布趋势"),
            use_container_width=True,
        )
    with chart_cols[1]:
        if not categories.empty:
            st.plotly_chart(
                px.pie(categories, names="category", values="count", title="类别占比"),
                use_container_width=True,
            )
        else:
            st.info("暂无类别数据")

    chart_cols = st.columns(2)
    with chart_cols[0]:
        if not prices.empty:
            st.plotly_chart(
                px.histogram(prices, x="price", nbins=30, title="价格分布直方图"),
                use_container_width=True,
            )
    with chart_cols[1]:
        if not searches.empty:
            st.plotly_chart(
                px.bar(searches, x="keyword", y="count", title="热门搜索词 Top10"),
                use_container_width=True,
            )
        else:
            st.info("暂无搜索记录")

    st.subheader("最新活动流")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("**最近发布**")
        for item in database.get_recent_items(5):
            author_info = f" · {item.get('author', '')}" if item.get("author") else ""
            st.write(
                f"{short_time(item['created_at'])} · {item['seller_name']} "
                f"发布 《{item['name']}》{author_info}"
            )
    with c2:
        st.markdown("**最近求购**")
        for intent in database.get_recent_intents(3):
            st.write(
                f"{short_time(intent['created_at'])} · {intent['buyer_name']} "
                f"求购 {intent['category']}"
            )
    with c3:
        st.markdown("**最近成交**")
        for tx in database.list_transactions(3):
            st.write(
                f"{short_time(tx['created_at'])} · {tx['item_name']} "
                f"成交 {format_price(tx['final_price'])}"
            )


def publish_item_page(user: dict[str, Any]) -> None:
    hero("📮 发布物品", "填写物品信息后，系统会基于历史成交数据自动给出建议价格。")
    with st.form("publish_form"):
        name = st.text_input("物品名称（如书名）")
        category = st.selectbox("类别", CATEGORIES)
        isbn = st.text_input("ISBN（书籍选填）")
        author = st.text_input("作者（书籍选填）")
        publisher = st.text_input("出版社（书籍选填）")
        year = st.number_input("出版年份", min_value=1950, max_value=2030, value=2020)
        original_price = st.number_input("原价", min_value=0.0, value=50.0, step=5.0)
        expected_enabled = st.checkbox("填写期望价格", value=True)
        expected_price = st.number_input(
            "期望价格", min_value=0.0, value=30.0, step=5.0, disabled=not expected_enabled
        )
        description = st.text_area("描述", height=120)
        campus = st.selectbox("交易校区", CAMPUSES)
        condition_score = st.slider("新旧程度", 1, 10, 7)
        negotiable = st.checkbox("接受议价", value=True)
        submitted = st.form_submit_button("生成建议价并发布")

    if submitted:
        expected_value = float(expected_price) if expected_enabled else None
        errors = validate_item_payload(
            name, float(original_price), expected_value, description, int(condition_score)
        )
        if errors:
            for error in errors:
                st.error(error)
            return
        suggested = models.predict_price({
            "category": category,
            "original_price": original_price,
            "condition_score": condition_score,
            "year_of_publication": int(year),
        })
        item_id = database.create_item(
            seller_id=user["id"],
            name=name.strip(),
            category=category,
            original_price=float(original_price),
            expected_price=expected_value,
            suggested_price=suggested,
            description=description.strip(),
            campus=campus,
            condition_score=int(condition_score),
            negotiable=negotiable,
            isbn=isbn.strip() or None,
            author=author.strip() or None,
            publisher=publisher.strip() or None,
            year_of_publication=int(year),
        )
        st.success(f"发布成功，系统建议价：{format_price(suggested)}，物品编号：{item_id}")


def render_item_card(item: dict[str, Any], user: dict[str, Any] | None = None,
                     show_contact: bool = True) -> None:
    with st.container(border=True):
        cols = st.columns([3, 1])
        title = f"《{item['name']}》" if item.get("category") == "书籍" else item["name"]
        cols[0].subheader(f"{title} · {item['category']}")
        cols[1].metric("售价", format_price(display_price(item)))

        # 书籍元信息
        meta_parts = []
        if item.get("author"):
            meta_parts.append(f"作者：{item['author']}")
        if item.get("publisher"):
            meta_parts.append(f"出版社：{item['publisher']}")
        if item.get("year_of_publication"):
            meta_parts.append(f"出版年份：{item['year_of_publication']}")
        if item.get("ISBN"):
            meta_parts.append(f"ISBN：{item['ISBN']}")
        if meta_parts:
            st.caption(" | ".join(meta_parts))

        st.write(item["description"])
        st.caption(
            f"校区：{item['campus']} | 新旧：{item['condition_score']}/10 | "
            f"议价：{'是' if item['negotiable'] else '否'} | "
            f"浏览：{item['views']} | 发布：{short_time(item['created_at'])}"
        )
        st.caption(
            f"卖家：{item['seller_name']}"
            + (f" | 联系方式：{item['seller_contact']}" if show_contact else "")
        )

        # 显示评分
        if item.get("ISBN"):
            ratings = database.get_ratings_for_isbn(item["ISBN"])
            if ratings:
                avg_score = sum(r["rating_score"] for r in ratings) / len(ratings)
                st.caption(f"平均评分：{avg_score:.1f}/5（{len(ratings)} 条评分）")

        if user and user["id"] != item["seller_id"]:
            content = f"你好，我对你发布的《{item['name']}》感兴趣，想进一步沟通。"
            if st.button("发送意向联系", key=f"contact_item_{item['id']}"):
                database.create_message(
                    user["id"], item["seller_id"], item["id"], None, content
                )
                st.success("已发送站内消息。")


def browse_items_page(user: dict[str, Any]) -> None:
    hero("🛍️ 浏览在售物品", "按关键词、类别和校区快速筛选，发现合适的中科院二手物品。")
    with st.form("search_form"):
        cols = st.columns(5)
        keyword = cols[0].text_input("搜索关键词（书名/作者/ISBN）")
        category = cols[1].selectbox("类别", ["全部"] + CATEGORIES)
        campus = cols[2].selectbox("校区", ["全部"] + CAMPUSES)
        min_price = cols[3].number_input("最低价", min_value=0.0, value=0.0, step=10.0)
        max_price = cols[4].number_input("最高价", min_value=0.0, value=10000.0, step=50.0)
        sort_by = st.selectbox("排序", [
            "最新发布", "价格从低到高", "价格从高到低",
            "新旧程度最高", "浏览最多", "出版年份最新",
        ])
        submitted = st.form_submit_button("搜索")

    if submitted and keyword.strip():
        database.log_search(user["id"], keyword.strip())

    items = database.search_items(
        keyword.strip(), category, campus, float(min_price), float(max_price), sort_by
    )
    st.write(f"共找到 {len(items)} 件在售物品")
    for item in items[:100]:
        database.increment_item_views(item["id"])
        render_item_card(item, user)


def my_items_page(user: dict[str, Any]) -> None:
    hero("📦 我的物品", "管理已发布物品，编辑价格与描述，或登记成交记录。")
    items = database.list_items(seller_id=user["id"])
    if not items:
        st.info("你还没有发布物品。")
        return
    users = database.list_users()
    buyer_options = {
        f"{u['nickname']} ({u['student_id']})": u["id"]
        for u in users if u["id"] != user["id"]
    }
    for item in items:
        title = f"《{item['name']}》" if item.get("category") == "书籍" else item["name"]
        with st.expander(f"{title} · {item['status']} · {format_price(display_price(item))}"):
            with st.form(f"edit_item_{item['id']}"):
                name = st.text_input("名称", value=item["name"])
                expected_price = st.number_input(
                    "期望价格", min_value=0.0,
                    value=float(item["expected_price"] or display_price(item)),
                    step=5.0,
                )
                description = st.text_area("描述", value=item["description"])
                campus = st.selectbox(
                    "校区", CAMPUSES,
                    index=CAMPUSES.index(item["campus"]) if item["campus"] in CAMPUSES else 0,
                )
                condition = st.slider("新旧程度", 1, 10, int(item["condition_score"]))
                negotiable = st.checkbox("接受议价", value=bool(item["negotiable"]))
                status = st.selectbox(
                    "状态", ["active", "inactive", "sold"],
                    index=["active", "inactive", "sold"].index(item["status"]),
                )
                saved = st.form_submit_button("保存修改")
            if saved:
                errors = validate_item_payload(
                    name, float(item["original_price"]),
                    float(expected_price), description, int(condition),
                )
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    database.update_item(
                        item["id"], user["id"], name.strip(), float(expected_price),
                        description.strip(), campus, int(condition), negotiable, status,
                    )
                    st.success("已保存")
                    rerun()

            if item["status"] == "active" and buyer_options:
                st.markdown("**登记成交**")
                buyer_label = st.selectbox(
                    "买家", list(buyer_options.keys()), key=f"buyer_{item['id']}"
                )
                final_price = st.number_input(
                    "成交价", min_value=1.0,
                    value=float(display_price(item)), step=5.0, key=f"final_{item['id']}"
                )
                if st.button("确认成交", key=f"sold_{item['id']}"):
                    database.create_transaction(
                        item["id"], buyer_options[buyer_label],
                        user["id"], float(final_price),
                    )
                    st.success("成交已记录。")
                    rerun()


def intents_page(user: dict[str, Any]) -> None:
    hero("🔎 求购意向", "发布预算、品类、校区与新旧要求，系统会自动匹配合适卖家。")
    with st.form("intent_form"):
        category = st.selectbox("求购类别", CATEGORIES)
        cols = st.columns(2)
        budget_min = cols[0].number_input("最低预算", min_value=0.0, value=10.0, step=5.0)
        budget_max = cols[1].number_input("最高预算", min_value=1.0, value=100.0, step=10.0)
        expected_condition = st.slider("期望新旧程度", 1, 10, 7)
        campus = st.selectbox("期望校区", CAMPUSES)
        description = st.text_area("求购描述")
        submitted = st.form_submit_button("创建求购意向")

    if submitted:
        errors = validate_intent_payload(
            float(budget_min), float(budget_max), int(expected_condition), description
        )
        if errors:
            for error in errors:
                st.error(error)
        else:
            database.create_purchase_intent(
                user["id"], category, float(budget_min), float(budget_max),
                int(expected_condition), campus, description.strip(),
            )
            st.success("求购意向已创建。")
            rerun()

    st.subheader("我的求购意向")
    for intent in database.list_intents(buyer_id=user["id"]):
        with st.container(border=True):
            st.write(
                f"{intent['category']} | 预算 {format_price(intent['budget_min'])} - "
                f"{format_price(intent['budget_max'])} | {intent['campus']} | {intent['status']}"
            )
            st.caption(
                f"新旧期望：{intent['expected_condition']}/10 | "
                f"{short_time(intent['created_at'])}"
            )
            st.write(intent["description"])
            if intent["status"] == "active" and st.button(
                "关闭意向", key=f"close_intent_{intent['id']}"
            ):
                database.update_intent_status(intent["id"], user["id"], "closed")
                rerun()


def matching_page(user: dict[str, Any]) -> None:
    hero("🤝 智能匹配", "综合品类、价格、新旧程度和校区距离，为买卖双方计算加权匹配分。")
    tab_buyer, tab_seller = st.tabs(["为我的求购推荐物品", "为我的物品推荐买家"])

    with tab_buyer:
        intents = [
            i for i in database.list_intents(buyer_id=user["id"]) if i["status"] == "active"
        ]
        if not intents:
            st.info("请先创建求购意向。")
        else:
            labels = {
                f"#{i['id']} {i['category']} "
                f"{format_price(i['budget_min'])}-{format_price(i['budget_max'])}": i["id"]
                for i in intents
            }
            selected = st.selectbox("选择求购意向", list(labels.keys()))
            for rec in matching.recommend_items_for_intent(labels[selected]):
                with st.container(border=True):
                    title = (
                        f"《{rec['name']}》" if rec.get("category") == "书籍" else rec["name"]
                    )
                    st.subheader(f"{title} · 匹配得分 {rec['total_score']}分")
                    author_info = f" | 作者：{rec['author']}" if rec.get("author") else ""
                    st.write(
                        f"价格 {format_price(rec['display_price'])} | "
                        f"新旧 {rec['condition_score']}/10 | "
                        f"校区 {rec['campus']} | 卖家 {rec['seller_name']}{author_info}"
                    )
                    st.caption(
                        f"品类 {rec['category_score']} | 价格 {rec['price_score']} | "
                        f"新旧匹配 {rec.get('condition_match_score', 0)} | "
                        f"校区 {rec['campus_score']}"
                    )
                    if st.button("联系卖家", key=f"match_item_{rec['id']}"):
                        database.create_message(
                            user["id"], rec["seller_id"], rec["id"], labels[selected],
                            f"你好，我的求购意向与你的《{rec['name']}》匹配，想进一步沟通。",
                        )
                        st.success("已发送联系消息。")

    with tab_seller:
        items = [
            i for i in database.list_items(seller_id=user["id"]) if i["status"] == "active"
        ]
        if not items:
            st.info("你暂无在售物品。")
        else:
            labels = {
                f"#{i['id']} {i['name']} {format_price(display_price(i))}": i["id"]
                for i in items
            }
            selected = st.selectbox("选择在售物品", list(labels.keys()))
            for rec in matching.recommend_intents_for_item(labels[selected]):
                with st.container(border=True):
                    st.subheader(
                        f"{rec['buyer_name']} 求购 {rec['category']} · "
                        f"匹配得分 {rec['total_score']}分"
                    )
                    st.write(
                        f"预算 {format_price(rec['budget_min'])}-"
                        f"{format_price(rec['budget_max'])} | "
                        f"期望新旧 {rec['expected_condition']}/10 | "
                        f"校区 {rec['campus']}"
                    )
                    st.caption(
                        f"品类 {rec['category_score']} | 价格 {rec['price_score']} | "
                        f"新旧匹配 {rec.get('condition_match_score', 0)} | "
                        f"校区 {rec['campus_score']}"
                    )
                    if st.button("联系买家", key=f"match_intent_{rec['id']}"):
                        item = database.get_item(labels[selected])
                        database.create_message(
                            user["id"], rec["buyer_id"], labels[selected], rec["id"],
                            f"你好，我发布的《{item['name'] if item else '物品'}》"
                            f"可能符合你的求购意向。",
                        )
                        st.success("已发送联系消息。")


def messages_page(user: dict[str, Any]) -> None:
    hero("💬 消息中心", "查看买家与卖家的站内意向联系记录。")
    messages = database.list_messages(user["id"])
    if not messages:
        st.info("暂无消息。")
        return
    for msg in messages:
        with st.container(border=True):
            direction = "收到" if msg["receiver_id"] == user["id"] else "发送"
            counterpart = (
                msg["sender_name"] if msg["receiver_id"] == user["id"]
                else msg["receiver_name"]
            )
            st.write(f"{direction} · {counterpart} · {short_time(msg['created_at'])}")
            st.write(msg["content"])
            related = msg.get("item_name") or (
                f"求购 {msg.get('intent_category')}" if msg.get("intent_category") else ""
            )
            if related:
                st.caption(f"关联：{related}")


def ratings_page(user: dict[str, Any]) -> None:
    hero("⭐ 评分记录", "查看和管理你的物品评分。")
    rating_count = database.get_user_rating_count(user["id"])
    st.write(f"你共有 **{rating_count}** 条评分记录")

    with st.form("add_rating"):
        isbn = st.text_input("ISBN")
        score = st.slider("评分", 0, 5, 3)
        submitted = st.form_submit_button("提交评分")
    if submitted:
        if not isbn.strip():
            st.error("请输入 ISBN。")
        else:
            with database.get_connection() as conn:
                conn.execute(
                    "INSERT INTO ratings (user_id, isbn, rating_score, created_at) "
                    "VALUES (?, ?, ?, ?)",
                    (user["id"], isbn.strip(), int(score), database.now_str()),
                )
            st.success(f"已为 ISBN {isbn.strip()} 评分 {score} 分。")
            rerun()


def profile_page(user: dict[str, Any]) -> None:
    hero("👤 个人资料", "维护昵称、学院与联系方式，便于校内交易沟通。")
    with st.form("profile_form"):
        st.text_input("学号", value=user["student_id"], disabled=True)
        nickname = st.text_input("昵称", value=user["nickname"])
        st.number_input(
            "年龄", min_value=16, max_value=40,
            value=int(user.get("age") or 20), disabled=True,
        )
        college = st.selectbox(
            "学院", COLLEGES,
            index=COLLEGES.index(user["college"]) if user["college"] in COLLEGES else 0,
        )
        contact = st.text_input("联系方式", value=user["contact"])
        submitted = st.form_submit_button("保存资料")

    if submitted:
        errors = []
        for ok, msg in [
            validate_required_text(nickname, "昵称", 40),
            validate_required_text(contact, "联系方式", 80),
        ]:
            if not ok:
                errors.append(msg)
        if errors:
            for error in errors:
                st.error(error)
        else:
            database.update_user(user["id"], nickname.strip(), college, contact.strip())
            st.success("资料已更新。")
            rerun()


def main() -> None:
    inject_theme()
    with st.spinner("正在检查数据库、数据导入和智能定价模型..."):
        metrics = ensure_system_ready()
    user = current_user()
    if not user:
        login_page()
        return
    page = sidebar(user, metrics)
    if page == "实况看板":
        dashboard_page()
    elif page == "发布物品":
        publish_item_page(user)
    elif page == "浏览物品":
        browse_items_page(user)
    elif page == "我的物品":
        my_items_page(user)
    elif page == "求购意向":
        intents_page(user)
    elif page == "智能匹配":
        matching_page(user)
    elif page == "消息中心":
        messages_page(user)
    elif page == "评分记录":
        ratings_page(user)
    elif page == "个人资料":
        profile_page(user)


if __name__ == "__main__":
    main()
