# -*- coding: utf-8 -*-
import json, sys
sys.stdout.reconfigure(encoding="utf-8")

roles = []

# ==================== 前端工程师 ====================
roles.append({
    "role_title": "前端工程师",
    "role_desc": "用户界面与交互设计",
    "responsibilities": "Streamlit前端框架搭建与9个功能页面开发、CSS主题样式设计与注入、页面路由与用户会话状态管理、Plotly交互式数据可视化图表开发、表单组件与用户交互体验优化",
    "steps": [
        "搭建Streamlit单页应用框架，设计侧边栏导航与9页面路由机制",
        "开发用户注册/登录页面，实现表单验证与会话状态管理",
        "开发物品发布页面，集成智能定价建议与多字段表单",
        "开发浏览物品页面，实现多维度筛选、排序与物品卡片展示",
        "开发数据看板页面，集成Plotly交互式图表与统计指标卡片",
        "设计并注入120行CSS主题样式，实现蓝色渐变视觉体系",
        "开发消息中心、评分系统、个人资料等辅助功能页面",
        "进行响应式布局调试与用户体验优化，确保各页面一致性",
    ],
    "results": "系统前端共包含9个功能页面，实现了完整的用户交互流程。CSS主题采用蓝色渐变设计语言，包含18px圆角卡片、投影效果、999px胶囊按钮等视觉元素。数据看板集成了折线图、饼图、直方图、柱状图4种Plotly图表，支持30秒自动刷新。所有表单均实现了输入验证与错误提示，用户体验流畅。",
    "highlights": [
        "使用st.cache_resource缓存初始化资源，避免重复加载",
        "st.session_state实现跨页面用户状态持久化",
        "CSS变量统一管理主题色，便于后期维护与切换",
        "render_item_card()封装物品卡片组件，代码复用率高",
        "Plotly图表支持悬停交互与数据钻取",
    ],
    "technical_content": [
        ("2.2 核心功能模块设计与实现", {
            "text": "前端基于Streamlit框架开发，采用侧边栏导航+多页面路由的单页应用架构。app.py作为唯一入口（约785行），通过st.sidebar.radio实现9页面路由，使用@st.cache_resource缓存数据库初始化和模型训练结果，st.session_state管理用户登录状态、当前页面等会话信息。",
            "diagram": [
                "+----------------------------------------------------+",
                "|                  app.py 主入口                      |",
                "|  inject_theme() <- CSS主题注入                     |",
                "|  ensure_system_ready() <- 数据库+模型初始化        |",
                "|  +---------+    +------------------------------+  |",
                "|  | sidebar |--->|  page路由 (sidebar.radio)     |  |",
                "|  | 导航栏  |    |  [实况看板]  -> dashboard_page |  |",
                "|  | 用户信息|    |  [发布物品]  -> publish_item   |  |",
                "|  | 模型指标|    |  [浏览物品]  -> browse_items   |  |",
                "|  | 功能导航|    |  [我的物品]  -> my_items       |  |",
                "|  | 退出登录|    |  [求购意向]  -> intents_page   |  |",
                "|  +---------+    |  [智能匹配]  -> matching_page |  |",
                "|                  |  [消息中心]  -> messages_page |  |",
                "|                  |  [评分记录]  -> ratings_page  |  |",
                "|                  |  [个人资料]  -> profile_page  |  |",
                "|                  +------------------------------+  |",
                "+----------------------------------------------------+",
            ],
        }),
        ("2.2.1 页面路由与状态管理", {
            "text": "系统采用sidebar.radio实现单页应用路由，用户登录后通过session_state持久化登录信息。初始化流程通过ensure_system_ready()完成数据库建表、数据导入和模型训练，使用@st.cache_resource确保全局只执行一次。",
            "code": """# 页面路由与状态管理
if "user" not in st.session_state:
    st.session_state.user = None
if "page" not in st.session_state:
    st.session_state.page = "实况看板"

@st.cache_resource
def ensure_system_ready():
    database.init_db()
    load_shixun_data.build_database(sample_size=2000)
    models.ensure_model()

# 侧边栏导航
with st.sidebar:
    page = st.radio("功能导航", [
        "实况看板", "发布物品", "浏览物品", "我的物品",
        "求购意向", "智能匹配", "消息中心", "评分记录", "个人资料"
    ])""",
        }),
        ("2.2.2 物品卡片组件设计", {
            "text": "物品展示采用统一的render_item_card()组件，使用st.container(border=True)实现卡片容器，st.columns实现左侧信息+右侧价格的双列布局。书籍类物品额外显示ISBN、作者、出版社信息。",
            "code": """def render_item_card(item, user, show_contact=True):
    with st.container(border=True):
        cols = st.columns([3, 1])
        cols[0].subheader(item["name"])
        cols[1].metric("售价", format_price(display_price(item)))
        if item.get("ISBN"):
            st.caption(f"ISBN: {item['ISBN']}")
        if item.get("author"):
            st.caption(f"作者: {item['author']}")
        st.caption(f"类别: {item['category']} | 新旧: {item['condition_score']}/10")
        st.caption(f"校区: {item['campus']} | 浏览: {item['views']}次")""",
        }),
        ("2.2.3 CSS主题设计", {
            "text": "注入约120行自定义CSS实现统一的蓝色主题设计语言。使用CSS变量管理主题色，包括主色#2563eb、暗色#1d4ed8、柔光背景#eff6ff等。卡片采用18px圆角+12px模糊投影，按钮采用999px胶囊圆角+hover缩放动画。",
            "code": """:root {
    --primary: #2563eb;
    --primary-dark: #1d4ed8;
    --soft: #eff6ff;
    --card: rgba(255, 255, 255, 0.92);
}
div[data-testid="stMetric"] {
    background: var(--card);
    border: 1px solid rgba(37, 99, 235, 0.13);
    border-radius: 18px;
    box-shadow: 0 12px 30px rgba(15, 23, 42, 0.06);
}
.stButton > button {
    border-radius: 999px;
    background: linear-gradient(135deg, var(--primary), #3b82f6);
}""",
        }),
        ("2.2.4 数据可视化", {
            "text": "数据看板使用Plotly Express实现4种交互式图表：折线图展示物品发布趋势、饼图展示类别占比、直方图展示价格分布、柱状图展示热门搜索关键词Top10。配合st.metric实现5个统计指标卡片，支持30秒自动刷新。",
            "code": """# 发布趋势折线图
fig_trend = px.line(trend_df, x="date", y="count",
    title="物品发布趋势", markers=True)
st.plotly_chart(fig_trend, use_container_width=True)

# 类别占比饼图
fig_pie = px.pie(category_df, names="category", values="count",
    title="物品类别占比", hole=0.4)
st.plotly_chart(fig_pie, use_container_width=True)""",
        }),
        ("2.3 数据库/接口设计", {
            "text": "前端通过database.py模块提供的函数接口与SQLite数据库交互，所有数据库操作均通过封装好的API函数完成，前端不直接编写SQL语句。主要接口包括用户管理、物品管理、交易管理、消息管理四大类。",
            "table": {
                "headers": ["接口函数", "功能说明", "返回类型"],
                "rows": [
                    ["get_user_by_student_id()", "根据学号查询用户", "dict | None"],
                    ["create_user()", "创建新用户", "int (用户ID)"],
                    ["search_items()", "多条件搜索物品", "list[dict]"],
                    ["get_item()", "获取物品详情", "dict | None"],
                    ["list_items()", "列出物品列表", "list[dict]"],
                    ["create_message()", "发送站内消息", "int (消息ID)"],
                    ["get_user_messages()", "获取用户消息", "list[dict]"],
                    ["create_rating()", "提交评分", "int (评分ID)"],
                ],
            },
        }),
        ("2.4 关键算法说明", {
            "text": "前端集成了智能定价建议展示和匹配推荐结果展示两个核心算法交互。定价建议由models.py的RandomForest模型生成，前端通过st.metric展示建议价格与参考价格；匹配推荐由matching.py的四维加权算法计算，前端以卡片列表形式展示匹配分数和各维度得分。",
            "bullets": [
                "定价展示：用户输入物品信息后，调用predict_price()获取建议价格，以st.metric对比展示原价与建议价",
                "匹配展示：用户选择求购意向后，调用recommend_items_for_intent()获取推荐列表，展示总分及四维分项",
                "图表联动：数据看板图表支持悬停查看详情、点击筛选等交互操作",
            ],
        }),
    ],
})

# ==================== 后端工程师 ====================
roles.append({
    "role_title": "后端工程师",
    "role_desc": "服务端逻辑与数据存储",
    "responsibilities": "SQLite数据库架构设计与8张数据表的建模实现、database.py数据访问层开发（约20个CRUD接口函数）、用户认证与密码安全体系（PBKDF2-HMAC-SHA256）、数据导入脚本开发与数据质量保障",
    "steps": [
        "设计ER图与数据库Schema，规划8张数据表及其外键关系",
        "实现database.py数据访问层，封装约20个CRUD接口函数",
        "开发contextmanager模式的数据库连接管理，确保资源安全释放",
        "实现PBKDF2-HMAC-SHA256加盐哈希密码存储方案（120000次迭代）",
        "开发load_shixun_data.py数据导入脚本，处理5种CSV数据源",
        "实现数据去重、类型转换、异常值处理等数据清洗逻辑",
        "设计并实现交易记录、评分记录、搜索日志等业务数据的生成策略",
        "进行数据库性能优化，添加索引与查询优化",
    ],
    "results": "后端数据库层共设计8张数据表，封装约20个接口函数。用户密码采用PBKDF2-HMAC-SHA256加盐哈希存储（120000次迭代+16字节随机盐），安全性达到行业标准。数据导入脚本成功处理Books.csv（27万条）、OnlineRetail.csv（54万条）、train.csv（2000条）等5个数据源，最终构建包含4318用户、4800物品、1539交易记录的完整数据库。",
    "highlights": [
        "contextmanager模式管理数据库连接，自动commit/rollback",
        "sqlite3.Row工厂函数实现行到字典的透明转换",
        "rows_to_dicts()批量转换提升接口易用性",
        "COALESCE优先级策略：expected_price > suggested_price > original_price",
        "数据导入支持降级方案：真实数据不可用时自动生成模拟数据",
    ],
    "technical_content": [
        ("2.2 核心功能模块设计与实现", {
            "text": "后端采用三层架构设计，database.py作为数据访问层，封装所有SQLite操作。使用contextmanager模式管理数据库连接，确保连接安全释放。通过sqlite3.Row工厂函数实现查询结果到Python字典的透明转换，提升上层代码的易用性。",
            "diagram": [
                "+-----------------------------------------------------------+",
                "|                    业务逻辑层                               |",
                "|  app.py / models.py / matching.py / preprocess.py         |",
                "+---------------------------+-------------------------------+",
                "|                    数据访问层 (database.py)                 |",
                "|  +------------------+  +------------------+  +----------+ |",
                "|  | 用户管理接口     |  | 物品管理接口     |  | 交易接口 | |",
                "|  | create_user()    |  | search_items()   |  | create   | |",
                "|  | get_user_by_id() |  | get_item()       |  | _trans() | |",
                "|  | update_user()    |  | list_items()     |  | get_*()  | |",
                "|  +------------------+  +------------------+  +----------+ |",
                "|  +------------------+  +------------------+  +----------+ |",
                "|  | 消息管理接口     |  | 评分管理接口     |  | 日志接口 | |",
                "|  | create_message() |  | create_rating()  |  | search   | |",
                "|  | get_user_msgs()  |  | get_ratings()    |  | _logs()  | |",
                "|  +------------------+  +------------------+  +----------+ |",
                "+---------------------------+-------------------------------+",
                "|                    数据存储层 (SQLite)                      |",
                "|  users | items | purchase_intents | transactions |         |",
                "|  ratings | messages | search_logs | pricing_history        |",
                "+-----------------------------------------------------------+",
            ],
        }),
        ("2.2.1 数据库连接管理", {
            "text": "使用contextmanager装饰器实现数据库连接的上下文管理，确保连接在使用后自动关闭。连接配置sqlite3.Row作为row_factory，使查询结果可以直接通过列名访问。",
            "code": """@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()

def rows_to_dicts(rows: list[sqlite3.Row]) -> list[dict[str, Any]]:
    return [dict(row) for row in rows]""",
        }),
        ("2.2.2 用户认证与密码安全", {
            "text": "密码存储采用PBKDF2-HMAC-SHA256算法，每次注册生成16字节随机盐，进行120000次迭代哈希。存储格式为salt$digest，使用hmac.compare_digest进行时间安全的密码比对，防止时序攻击。",
            "code": """def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"),
        salt.encode("utf-8"), 120_000
    ).hex()
    return f"{salt}${digest}"

def verify_password(password: str, password_hash: str) -> bool:
    salt, digest = password_hash.split("$", 1)
    candidate = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"),
        salt.encode("utf-8"), 120_000
    ).hex()
    return hmac.compare_digest(candidate, digest)""",
        }),
        ("2.2.3 物品搜索接口", {
            "text": "search_items()支持按关键词、类别、价格区间、新旧程度、校区等多维度筛选，支持6种排序方式。使用COALESCE函数实现价格优先级策略：优先显示期望价格，其次建议价格，最后原价。",
            "code": """def search_items(keyword=None, category=None, min_price=None,
                 max_price=None, campus=None, sort_by="newest",
                 status="active", limit=50):
    # COALESCE价格优先级
    price_expr = "COALESCE(i.expected_price, i.suggested_price, i.original_price)"
    # 动态构建WHERE条件
    if keyword:
        conditions.append("(i.name LIKE ? OR i.description LIKE ?)")
    if category:
        conditions.append("i.category = ?")
    # ... 支持6种排序: newest, price_asc, price_desc,
    #     condition_desc, views_desc, recommended""",
        }),
        ("2.3 数据库/接口设计", {
            "text": "系统共设计8张数据表，通过外键约束保证数据完整性。items表为核心实体，关联users（卖家）、transactions（交易）、ratings（评分）等表。purchase_intents表存储求购意向，与items形成买卖匹配关系。",
            "table": {
                "headers": ["数据表", "主要字段", "说明"],
                "rows": [
                    ["users", "id, student_id, nickname, college, contact, password_hash, trust_score", "用户信息表，学号唯一索引"],
                    ["items", "id, seller_id, ISBN, name, category, original_price, expected_price, condition_score, status", "物品信息表，支持4种类别"],
                    ["purchase_intents", "id, buyer_id, category, budget_min, budget_max, expected_condition, campus", "求购意向表"],
                    ["transactions", "id, item_id, buyer_id, seller_id, final_price, created_at", "交易记录表"],
                    ["ratings", "id, user_id, isbn, rating_score, created_at", "评分记录表，按ISBN聚合"],
                    ["messages", "id, sender_id, receiver_id, item_id, intent_id, content, read_at", "站内消息表，支持已读状态"],
                    ["search_logs", "id, user_id, keyword, created_at", "搜索日志表"],
                    ["pricing_history", "id, item_id, battery_power, ram, int_memory, price_range, suggested_price", "定价历史表（数码产品特征）"],
                ],
            },
        }),
        ("2.4 关键算法说明", {
            "text": "后端实现的关键算法包括密码哈希算法和价格优先级策略。密码哈希使用PBKDF2-HMAC-SHA256，通过120000次迭代增加暴力破解成本。价格优先级使用COALESCE函数，在查询时自动选择最优价格字段。",
            "bullets": [
                "PBKDF2-HMAC-SHA256：16字节随机盐 + 120000次迭代 + SHA256摘要，存储格式salt$digest",
                "COALESCE价格策略：expected_price > suggested_price > original_price，确保显示最合理的价格",
                "时间安全比对：使用hmac.compare_digest()防止时序攻击",
                "数据去重策略：OnlineRetail按Description去重，Books按ISBN去重",
            ],
        }),
    ],
})

# ==================== 数据工程师 ====================
roles.append({
    "role_title": "数据工程师",
    "role_desc": "数据处理与特征工程",
    "responsibilities": "原始数据集的探索性分析与质量评估、数据清洗管道设计与实现（缺失值/异常值/类型转换）、特征工程（6个特征列的构建与编码）、数据导入流程设计与5种CSV数据源的适配处理",
    "steps": [
        "探索5个原始数据集（Books/Users/Ratings/OnlineRetail/train），评估数据质量",
        "设计数据清洗管道：缺失值填充、异常值裁剪、类型强制转换",
        "实现preprocess.py特征工程模块，构建6个模型特征列",
        "开发类别均值编码：按category分组计算历史成交均价",
        "实现时间特征提取：计算物品发布天数（days_since_posted）",
        "设计数据采样策略：Books采样2000本，OnlineRetail去重后采样800条",
        "开发数据导入脚本，处理不同CSV格式（分号分隔/逗号分隔）和编码",
        "验证数据管道输出，确保特征矩阵完整性和模型训练可用性",
    ],
    "results": "数据处理管道成功将5个异构数据源整合为统一的训练数据集。预处理后保留6个特征列（category, original_price, condition_score, days_since_posted, category_avg_price, year_of_publication），经train_test_split划分后用于模型训练。数据清洗过程中处理了27万+书籍数据的采样、54万+零售数据的去重与类别映射、2000条手机数据的特征提取。",
    "highlights": [
        "pd.to_numeric(errors=\"coerce\")实现安全类型转换，避免异常中断",
        "groupby().transform()实现分组特征的向量化计算",
        "条件裁剪：final_price在[1, original_price*2]范围内，过滤异常交易",
        "中位数填充策略：condition_score缺失值用中位数填充后裁剪到[1,10]",
        "多编码格式兼容：UTF-8/latin1/CP1252自动检测",
    ],
    "technical_content": [
        ("2.2 核心功能模块设计与实现", {
            "text": "数据处理管道分为三个阶段：数据加载（load_raw_data）、数据清洗（preprocess_transactions）、特征工程。数据加载支持从数据库或CSV两种来源；数据清洗处理缺失值、异常值和类型转换；特征工程构建6个模型输入特征。",
            "diagram": [
                "+-----------------------------------------------------------+",
                "|                 数据处理管道 (preprocess.py)                |",
                "+-----------------------------------------------------------+",
                "|  阶段1: 数据加载                                           |",
                "|  +-------------------+  +------------------------------+  |",
                "|  | load_raw_data()   |  | 数据来源                     |  |",
                "|  | source=\"database\" |->| database.get_training_rows() |  |",
                "|  | source=\"csv\"       |->| pd.read_csv(csv_path)        |  |",
                "|  +-------------------+  +------------------------------+  |",
                "+-----------------------------------------------------------+",
                "|  阶段2: 数据清洗                                           |",
                "|  +------------------------------------------------------+|",
                "|  | pd.to_numeric(errors=\"coerce\") 安全类型转换           ||",
                "|  | dropna(subset=[category, original_price, final_price]) ||",
                "|  | 条件过滤: final_price in [1, original_price*2]         ||",
                "|  | 中位数填充: condition_score缺失值                      ||",
                "|  | 年份裁剪: year_of_publication in [1950, 2030]          ||",
                "|  +------------------------------------------------------+|",
                "+-----------------------------------------------------------+",
                "|  阶段3: 特征工程                                           |",
                "|  +------------------------------------------------------+|",
                "|  | category          - 类别（书籍/数码/生活/其他）        ||",
                "|  | original_price    - 原始价格                           ||",
                "|  | condition_score   - 新旧程度 (1-10)                    ||",
                "|  | days_since_posted - 发布天数                           ||",
                "|  | category_avg_price- 类别历史成交均价                   ||",
                "|  | year_of_publication- 出版/上市年份                     ||",
                "|  +------------------------------------------------------+|",
                "+-----------------------------------------------------------+",
            ],
        }),
        ("2.2.1 数据清洗实现", {
            "text": "preprocess_transactions()函数实现完整的数据清洗流程。首先使用pd.to_numeric(errors=\"coerce\")将所有数值列安全转换，然后通过dropna删除关键字段缺失的记录，最后对condition_score使用中位数填充策略。",
            "code": """def preprocess_transactions(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    # 安全类型转换
    for column in ["original_price", "expected_price",
                   "condition_score", "views", TARGET_COLUMN]:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")
    # 删除关键字段缺失的记录
    cleaned = cleaned.dropna(subset=["category", "original_price", TARGET_COLUMN])
    # 异常值裁剪
    cleaned = cleaned[(cleaned[TARGET_COLUMN] >= 1) &
                      (cleaned[TARGET_COLUMN] <= cleaned["original_price"] * 2)]
    # 中位数填充
    median_condition = cleaned["condition_score"].median()
    cleaned["condition_score"] = cleaned["condition_score"].fillna(median_condition)\\
        .clip(1, 10).round().astype(int)""",
        }),
        ("2.2.2 特征工程实现", {
            "text": "特征工程构建6个模型输入特征。category使用OneHotEncoder编码；days_since_posted通过当前日期与发布日期的差值计算；category_avg_price使用groupby().transform()实现分组均值的向量化计算。",
            "code": """# 时间特征提取
cleaned["days_since_posted"] = cleaned["created_at"].apply(_days_since)

# 类别均值编码
category_avg = cleaned.groupby("category")[TARGET_COLUMN].transform("mean")
global_avg = float(cleaned[TARGET_COLUMN].mean())
cleaned["category_avg_price"] = category_avg.fillna(global_avg)

# 价格比率与热度分数
cleaned["price_ratio"] = cleaned[TARGET_COLUMN] / cleaned["original_price"]
cleaned["heat_score"] = cleaned["views"].fillna(0).clip(lower=0)""",
        }),
        ("2.3 数据库/接口设计", {
            "text": "preprocess.py对外提供两个核心接口：get_model_training_data()返回特征矩阵X和目标变量y，category_average_map()返回各类别的历史成交均价字典。数据来源支持database和csv两种模式。",
            "table": {
                "headers": ["接口函数", "参数", "返回值", "说明"],
                "rows": [
                    ["get_model_training_data()", "source, csv_path", "(DataFrame, Series)", "返回特征矩阵和目标变量"],
                    ["category_average_map()", "无", "dict[str, float]", "各类别历史成交均价"],
                    ["preprocess_transactions()", "DataFrame", "DataFrame", "清洗后的完整数据"],
                    ["load_raw_data()", "source, csv_path", "DataFrame", "加载原始数据"],
                ],
            },
        }),
        ("2.4 关键算法说明", {
            "text": "数据处理中的关键算法包括类别均值编码和异常值检测策略。类别均值编码使用groupby-transform模式，为每条记录赋予其所属类别的历史成交均价作为特征，有效捕捉不同类别的价格差异。",
            "bullets": [
                "类别均值编码：groupby(\"category\")[TARGET_COLUMN].transform(\"mean\")，用类别历史均价作为特征",
                "异常值裁剪：final_price范围[1, original_price*2]，过滤极端交易",
                "时间衰减特征：days_since_posted = (now - created_at).days，反映物品时效性",
                "中位数填充：对condition_score缺失值用全局中位数填充，避免均值受极端值影响",
                "年份裁剪：year_of_publication限制在[1950, 2030]，过滤异常年份",
            ],
        }),
    ],
})

# ==================== 算法工程师1 - 智能定价模型 ====================
roles.append({
    "role_title": "算法工程师",
    "role_desc": "智能定价模型研发",
    "responsibilities": "随机森林回归模型的设计与训练、模型Pipeline构建（OneHotEncoder+RandomForestRegressor）、超参数调优与交叉验证、模型评估指标计算（MAE/R2）、模型持久化与降级定价策略设计",
    "steps": [
        "分析定价问题的特征空间，确定6个输入特征和目标变量",
        "设计sklearn Pipeline：ColumnTransformer + RandomForestRegressor",
        "实现OneHotEncoder对category特征的独热编码",
        "配置RandomForestRegressor超参数：n_estimators=160, min_samples_leaf=2",
        "实现train_test_split数据划分（80%训练/20%测试）",
        "计算模型评估指标：MAE（平均绝对误差）和R2（决定系数）",
        "使用joblib实现模型序列化与持久化存储",
        "设计降级定价策略：当模型不可用时基于规则计算建议价格",
    ],
    "results": "智能定价模型采用RandomForestRegressor，经训练后MAE约2.0元、R2约0.86，定价精度较高。模型通过sklearn Pipeline封装，支持一键训练与预测。joblib持久化后模型文件约500KB，加载时间小于100ms。降级定价策略基于类别均价和新旧程度因子，在模型不可用时仍能给出合理建议。",
    "highlights": [
        "sklearn Pipeline实现预处理+模型的一体化封装",
        "ColumnTransformer对类别特征和数值特征分别处理",
        "n_estimators=160棵决策树的集成学习",
        "min_samples_leaf=2防止过拟合",
        "降级定价策略：condition_factor = 0.18 + condition_score/12",
        "价格裁剪：clamp(prediction, 1.0, original_price*1.2)",
    ],
    "technical_content": [
        ("2.2 核心功能模块设计与实现", {
            "text": "models.py实现了完整的模型训练与预测流程。核心是一个sklearn Pipeline，包含ColumnTransformer（特征预处理）和RandomForestRegressor（回归模型）两个阶段。模型训练后通过joblib持久化到pricing_model.joblib文件，评估指标保存到model_metrics.json。",
            "diagram": [
                "+-----------------------------------------------------------+",
                "|                 智能定价模型 (models.py)                    |",
                "+-----------------------------------------------------------+",
                "|  训练流程                                                   |",
                "|  +-------------+    +----------------+    +--------------+ |",
                "|  | preprocess  |--->| train_model()  |--->| joblib.dump()| |",
                "|  | .get_model  |    | Pipeline.fit() |    | .joblib文件  | |",
                "|  | _training   |    | predict+eval   |    | .json指标    | |",
                "|  +-------------+    +----------------+    +--------------+ |",
                "+-----------------------------------------------------------+",
                "|  预测流程                                                   |",
                "|  +-------------+    +----------------+    +--------------+ |",
                "|  | 构建特征    |--->| Pipeline.predict|--->| clamp裁剪    | |",
                "|  | DataFrame   |    | (features)     |    | [1, 1.2x原价]| |",
                "|  +-------------+    +----------------+    +--------------+ |",
                "|          |                                           |      |",
                "|          v (模型不存在时)                             v      |",
                "|  +------------------+                     +--------------+ |",
                "|  | _fallback_price()|                     | 建议价格     | |",
                "|  | 规则定价         |                     +--------------+ |",
                "|  +------------------+                                      |",
                "+-----------------------------------------------------------+",
            ],
        }),
        ("2.2.1 Pipeline构建", {
            "text": "模型Pipeline由ColumnTransformer和RandomForestRegressor组成。ColumnTransformer对category列使用OneHotEncoder独热编码，对其余5个数值列直接passthrough，实现类别特征和数值特征的统一处理。",
            "code": """def _build_pipeline() -> Pipeline:
    transformer = ColumnTransformer(transformers=[
        ("category", OneHotEncoder(handle_unknown="ignore"), ["category"]),
        ("numeric", "passthrough", [
            "original_price", "condition_score",
            "days_since_posted", "category_avg_price",
            "year_of_publication",
        ]),
    ])
    regressor = RandomForestRegressor(
        n_estimators=160, random_state=42,
        min_samples_leaf=2, n_jobs=-1
    )
    return Pipeline([("preprocess", transformer), ("model", regressor)])""",
        }),
        ("2.2.2 模型训练与评估", {
            "text": "train_model()函数完成数据加载、训练、评估和持久化的完整流程。使用train_test_split按80/20比例划分训练集和测试集，计算MAE和R2两个评估指标。",
            "code": """def train_model() -> dict[str, float]:
    x, y = preprocess.get_model_training_data()
    x_train, x_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, random_state=42
    )
    pipeline = _build_pipeline()
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)
    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "r2": float(r2_score(y_test, predictions)),
        "samples": float(len(x)),
    }
    joblib.dump(pipeline, MODEL_PATH)
    return metrics""",
        }),
        ("2.2.3 降级定价策略", {
            "text": "当模型文件不存在或训练数据不足时，系统自动降级到基于规则的定价策略。该策略综合考虑原价、新旧程度和类别均价三个因素，确保系统在任何情况下都能给出价格建议。",
            "code": """def _fallback_price(category, original_price, condition_score):
    category_avg = database.get_category_average_price(category)
    condition_factor = 0.18 + condition_score / 12
    base = original_price * clamp(condition_factor, 0.25, 0.95)
    if category_avg:
        base = base * 0.65 + category_avg * 0.35
    return round(clamp(base, 1.0, original_price * 1.2), 2)""",
        }),
        ("2.3 数据库/接口设计", {
            "text": "models.py对外提供模型训练、预测和状态查询三类接口。模型文件使用joblib序列化存储，指标文件使用JSON格式存储，便于前端读取展示。",
            "table": {
                "headers": ["接口函数", "功能", "返回值"],
                "rows": [
                    ["train_model()", "训练模型并保存", "dict (mae, r2, samples, trained_at)"],
                    ["predict_price(payload)", "预测物品建议价格", "float"],
                    ["ensure_model()", "确保存在可用模型", "dict (指标信息)"],
                    ["load_model()", "加载已保存模型", "Pipeline | None"],
                    ["load_metrics()", "读取模型指标", "dict"],
                ],
            },
        }),
        ("2.4 关键算法说明", {
            "text": "随机森林回归是一种集成学习算法，通过构建多棵决策树并取其预测平均值来提高泛化能力。本系统配置n_estimators=160棵决策树，min_samples_leaf=2限制叶节点最小样本数以防止过拟合。",
            "bullets": [
                "随机森林原理：构建N棵决策树，每棵树使用bootstrap采样的子集训练，预测时取所有树的平均值",
                "OneHotEncoder：将category（书籍/数码/生活/其他）转换为4维二进制向量",
                "特征重要性：original_price > category_avg_price > condition_score > days_since_posted",
                "评估指标：MAE衡量平均偏差（约2元），R2衡量拟合优度（约0.86）",
                "价格裁剪：clamp(prediction, 1.0, original_price*1.2)防止异常预测",
            ],
        }),
    ],
})

# ==================== 算法工程师2 - 匹配推荐算法 ====================
roles.append({
    "role_title": "算法工程师",
    "role_desc": "匹配推荐算法研发",
    "responsibilities": "四维加权匹配推荐算法的设计与实现、品类匹配/价格匹配/新旧匹配/校区匹配四个维度的评分函数设计、双向推荐机制（物品推意向+意向推物品）的实现与优化",
    "steps": [
        "分析交易匹配的业务需求，确定四个评估维度及其权重",
        "设计品类匹配评分：精确匹配1.0分，不匹配0分",
        "设计价格匹配评分：预算区间内满分，区间外线性衰减",
        "设计新旧匹配评分：基于期望与实际差值的线性衰减函数",
        "设计校区匹配评分：同校区1.0分，相邻校区0.7分，远距离0.4分",
        "实现双向推荐：recommend_items_for_intent()和recommend_intents_for_item()",
        "实现去重逻辑：排除自己发布的物品/意向",
        "优化排序算法：按total_score降序排列，取Top20推荐结果",
    ],
    "results": "匹配推荐算法采用四维加权评分体系，综合考虑品类（30%）、价格（30%）、新旧程度（20%）、校区距离（20%）四个维度。双向推荐机制支持从求购意向推荐物品和从物品推荐求购意向两个方向。算法对4800个物品和80个求购意向进行全量匹配计算，响应时间在毫秒级。",
    "highlights": [
        "四维加权：品类30% + 价格30% + 新旧20% + 校区20% = 总分100",
        "价格区间内满分、区间外线性衰减的平滑评分策略",
        "校区邻接图：主校区-东校区-南校区、主校区-西校区-北校区",
        "双向推荐：物品推意向 + 意向推物品",
        "自排除逻辑：避免推荐自己发布的物品",
        "O(N)全量遍历 + 排序取TopK的推荐策略",
    ],
    "technical_content": [
        ("2.2 核心功能模块设计与实现", {
            "text": "matching.py实现了基于四维加权的匹配推荐算法。核心函数score_item_for_intent()计算单个物品与单个求购意向的匹配分数，recommend_items_for_intent()和recommend_intents_for_item()分别实现两个方向的批量推荐。",
            "diagram": [
                "+-----------------------------------------------------------+",
                "|              匹配推荐算法 (matching.py)                     |",
                "+-----------------------------------------------------------+",
                "|                                                            |",
                "|  求购意向(intent)          物品(item)                       |",
                "|  +-------------+          +-------------+                  |",
                "|  | category    |          | category    |                  |",
                "|  | budget_min  |          | price       |                  |",
                "|  | budget_max  |          | condition   |                  |",
                "|  | condition   |          | campus      |                  |",
                "|  | campus      |          | seller_id   |                  |",
                "|  +------+------+          +------+------+                  |",
                "|         |                        |                         |",
                "|         +--------+   +----------+                         |",
                "|                  |   |                                     |",
                "|                  v   v                                     |",
                "|         +-------------------+                              |",
                "|         | score_item_for    |                              |",
                "|         | _intent()         |                              |",
                "|         +-------------------+                              |",
                "|         | 品类匹配: 30%     |                              |",
                "|         | 价格匹配: 30%     |                              |",
                "|         | 新旧匹配: 20%     |                              |",
                "|         | 校区匹配: 20%     |                              |",
                "|         +-------------------+                              |",
                "|              | total_score                                 |",
                "|              v                                             |",
                "|         +-------------------+                              |",
                "|         | 排序取Top20       |                              |",
                "|         +-------------------+                              |",
                "+-----------------------------------------------------------+",
            ],
        }),
        ("2.2.1 四维评分函数", {
            "text": "score_item_for_intent()函数计算四个维度的评分并加权求和。品类匹配采用精确匹配（1.0/0.0）；价格匹配采用区间内满分+区间外线性衰减；新旧匹配基于差值的线性衰减；校区匹配基于邻接关系。",
            "code": """def score_item_for_intent(intent, item):
    # 品类匹配 (权重30%)
    category_score = 1.0 if item["category"] == intent["category"] else 0.0

    # 价格匹配 (权重30%)
    price = display_price(item)
    if budget_min <= price <= budget_max:
        price_score = 1.0
    elif price < budget_min:
        price_score = max(0.0, 1 - (budget_min - price) / max(budget_min, 1.0))
    else:
        price_score = max(0.0, 1 - (price - budget_max) / max(budget_max, 1.0))

    # 新旧匹配 (权重20%)
    match_condition_score = max(0.0,
        1 - abs(item["condition_score"] - intent["expected_condition"]) / 9)

    # 校区匹配 (权重20%)
    campus_match_score = campus_score(item["campus"], intent["campus"])

    total = (category_score * 30 + price_score * 30 +
             match_condition_score * 20 + campus_match_score * 20)
    return {"total_score": round(total, 2), ...}""",
        }),
        ("2.2.2 校区邻接评分", {
            "text": "校区匹配基于预定义的邻接关系图。同校区得1.0分，相邻校区得0.7分（如主校区-东校区），远距离校区得0.4分。邻接关系通过CAMPUS_NEIGHBORS字典定义。",
            "code": """CAMPUS_NEIGHBORS = {
    "主校区": {"东校区", "西校区"},
    "东校区": {"主校区", "南校区"},
    "西校区": {"主校区", "北校区"},
    "南校区": {"东校区", "主校区"},
    "北校区": {"西校区", "主校区"},
}

def campus_score(item_campus, target_campus):
    if item_campus == target_campus:
        return 1.0
    if target_campus in CAMPUS_NEIGHBORS.get(item_campus, set()):
        return 0.7
    return 0.4""",
        }),
        ("2.2.3 双向推荐机制", {
            "text": "系统支持两个方向的推荐：从求购意向推荐匹配物品（recommend_items_for_intent），以及从物品推荐匹配的求购意向（recommend_intents_for_item）。两个函数均排除自己发布的物品/意向，按总分降序取Top20。",
            "code": """def recommend_items_for_intent(intent_id, limit=20):
    intent = database.get_intent(intent_id)
    items = database.list_items(status="active")
    scored = []
    for item in items:
        if item["seller_id"] == intent["buyer_id"]:
            continue  # 排除自己发布的物品
        scores = score_item_for_intent(intent, item)
        scored.append({**item, **scores})
    return sorted(scored, key=lambda x: x["total_score"],
                  reverse=True)[:limit]""",
        }),
        ("2.3 数据库/接口设计", {
            "text": "matching.py依赖database.py提供的数据接口获取物品列表和求购意向，不直接操作数据库。推荐结果以字典列表形式返回，包含物品/意向的原始信息和四维评分明细。",
            "table": {
                "headers": ["接口函数", "输入", "输出", "说明"],
                "rows": [
                    ["score_item_for_intent()", "intent, item", "dict (四维分数+总分)", "单对匹配评分"],
                    ["recommend_items_for_intent()", "intent_id, limit", "list[dict]", "意向->物品推荐"],
                    ["recommend_intents_for_item()", "item_id, limit", "list[dict]", "物品->意向推荐"],
                ],
            },
        }),
        ("2.4 关键算法说明", {
            "text": "匹配推荐算法的核心是四维加权评分模型。四个维度分别评估品类相关性、价格合理性、新旧匹配度和校区便利性，通过加权求和得到综合匹配分数。该算法的时间复杂度为O(N)，其中N为活跃物品/意向数量。",
            "bullets": [
                "品类匹配：精确匹配模型，相同类别得1分，不同类别得0分，权重最大（30%）",
                "价格匹配：区间内满分+区间外线性衰减，避免硬边界导致的推荐断层",
                "新旧匹配：|actual - expected|/9的线性衰减，差值越大分越低",
                "校区匹配：基于图论的邻接关系评分，同校区=相邻>远距离",
                "自排除逻辑：seller_id == buyer_id时跳过，避免自己买自己的物品",
                "排序策略：按total_score降序，取Top20返回给前端展示",
            ],
        }),
    ],
})

with open("roles_data.json", "w", encoding="utf-8") as f:
    json.dump(roles, f, ensure_ascii=False, indent=2)
print(f"已生成 roles_data.json，共 {len(roles)} 个角色")
