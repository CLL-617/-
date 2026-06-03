# 中科院二手市场 — 接口文档

## 1. 概述

本文档描述中科院校园二手交易系统所有后端模块的接口规范。系统采用 Python 模块化架构，前端通过 Streamlit 渲染，后端核心逻辑分布在以下模块中：

| 模块 | 文件 | 职责 |
|------|------|------|
| database | backend/database.py | SQLite 数据访问层，提供所有 CRUD 操作 |
| matching | backend/matching.py | 买卖双方智能匹配算法 |
| models | backend/models.py | 基于 RandomForest 的智能定价模型 |
| preprocess | backend/preprocess.py | 数据清洗与特征工程 |
| utils | backend/utils.py | 密码哈希、数据验证、格式化工具 |
| data_loader | backend/data_loader.py | 数据加载与初始化 |

---

## 2. 数据库表结构

### 2.1 users 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 用户 ID |
| student_id | TEXT | NOT NULL, UNIQUE | 学号（6-12 位数字） |
| nickname | TEXT | NOT NULL | 昵称 |
| age | INTEGER | — | 年龄 |
| college | TEXT | NOT NULL | 学院 |
| contact | TEXT | NOT NULL | 联系方式 |
| password_hash | TEXT | NOT NULL | PBKDF2-SHA256 哈希 |
| trust_score | INTEGER | DEFAULT 100 | 信用分 |
| created_at | TEXT | NOT NULL | 注册时间 |

### 2.2 items 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 物品 ID |
| seller_id | INTEGER | NOT NULL, FK→users | 卖家 ID |
| ISBN | TEXT | — | ISBN（书籍） |
| name | TEXT | NOT NULL | 物品名称 |
| category | TEXT | NOT NULL, DEFAULT '书籍' | 类别：书籍/数码/生活/其他 |
| author | TEXT | — | 作者 |
| publisher | TEXT | — | 出版社 |
| year_of_publication | INTEGER | — | 出版年份 |
| original_price | REAL | NOT NULL | 原价 |
| expected_price | REAL | — | 卖家期望价 |
| suggested_price | REAL | — | 系统建议价 |
| description | TEXT | NOT NULL | 描述 |
| campus | TEXT | NOT NULL | 交易校区 |
| condition_score | INTEGER | NOT NULL | 新旧程度 1-10 |
| negotiable | INTEGER | NOT NULL, DEFAULT 1 | 是否接受议价 |
| status | TEXT | NOT NULL, DEFAULT 'active' | 状态：active/inactive/sold |
| views | INTEGER | NOT NULL, DEFAULT 0 | 浏览次数 |
| created_at | TEXT | NOT NULL | 发布时间 |
| updated_at | TEXT | NOT NULL | 更新时间 |

### 2.3 purchase_intents 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 意向 ID |
| buyer_id | INTEGER | NOT NULL, FK→users | 买家 ID |
| category | TEXT | NOT NULL | 求购类别 |
| budget_min | REAL | NOT NULL | 最低预算 |
| budget_max | REAL | NOT NULL | 最高预算 |
| expected_condition | INTEGER | NOT NULL | 期望新旧 1-10 |
| campus | TEXT | NOT NULL | 期望校区 |
| description | TEXT | NOT NULL | 求购描述 |
| status | TEXT | NOT NULL, DEFAULT 'active' | 状态：active/closed |
| created_at | TEXT | NOT NULL | 创建时间 |

### 2.4 transactions 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 成交 ID |
| item_id | INTEGER | NOT NULL, FK→items | 物品 ID |
| buyer_id | INTEGER | NOT NULL, FK→users | 买家 ID |
| seller_id | INTEGER | NOT NULL, FK→users | 卖家 ID |
| final_price | REAL | NOT NULL | 成交价 |
| created_at | TEXT | NOT NULL | 成交时间 |

### 2.5 ratings 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 评分 ID |
| user_id | INTEGER | NOT NULL, FK→users | 评分用户 |
| isbn | TEXT | NOT NULL | ISBN |
| rating_score | INTEGER | NOT NULL | 评分 0-5 |
| created_at | TEXT | NOT NULL | 评分时间 |

### 2.6 messages 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 消息 ID |
| sender_id | INTEGER | NOT NULL, FK→users | 发送者 |
| receiver_id | INTEGER | NOT NULL, FK→users | 接收者 |
| item_id | INTEGER | FK→items | 关联物品 |
| intent_id | INTEGER | FK→purchase_intents | 关联意向 |
| content | TEXT | NOT NULL | 消息内容 |
| created_at | TEXT | NOT NULL | 发送时间 |
| read_at | TEXT | — | 已读时间 |

### 2.7 search_logs 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 日志 ID |
| user_id | INTEGER | FK→users | 搜索用户 |
| keyword | TEXT | NOT NULL | 搜索关键词 |
| created_at | TEXT | NOT NULL | 搜索时间 |

### 2.8 pricing_history 表

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | INTEGER | PK, 自增 | 记录 ID |
| item_id | INTEGER | FK→items | 物品 ID |
| suggested_price | REAL | — | 建议价 |
| battery_power | REAL | — | 电池容量 |
| blue | INTEGER | — | 蓝牙支持 |
| clock_speed | REAL | — | 时钟速度 |
| dual_sim | INTEGER | — | 双卡支持 |
| fc | REAL | — | 前置摄像头 |
| four_g | INTEGER | — | 4G 支持 |
| int_memory | REAL | — | 内存 |
| m_dep | REAL | — | 厚度 |
| mobile_wt | REAL | — | 重量 |
| n_cores | INTEGER | — | 核心数 |
| pc | REAL | — | 后置摄像头 |
| px_height | REAL | — | 屏幕高度 |
| px_width | REAL | — | 屏幕宽度 |
| ram | REAL | — | 运行内存 |
| sc_h | REAL | — | 屏幕高度 |
| sc_w | REAL | — | 屏幕宽度 |
| talk_time | REAL | — | 通话时长 |
| three_g | INTEGER | — | 3G 支持 |
| touch_screen | INTEGER | — | 触屏支持 |
| wifi | INTEGER | — | WiFi 支持 |
| price_range | INTEGER | — | 价格区间 |
| created_at | TEXT | NOT NULL | 记录时间 |

---

## 3. database 模块接口

### 3.1 初始化

#### `init_db() -> None`

初始化数据库，创建所有 8 张表（如不存在）。

#### `table_count(table_name: str) -> int`

获取指定表的记录数。

**参数：**
- `table_name` — 表名，仅允许：`users`, `items`, `purchase_intents`, `transactions`, `messages`, `search_logs`, `ratings`, `pricing_history`

**返回：** 记录数（int）

**异常：** `ValueError` — 未知表名

---

### 3.2 用户管理

#### `create_user(student_id, nickname, college, contact, password_hash, age=None) -> int`

创建新用户。

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| student_id | str | 是 | 学号（6-12 位数字） |
| nickname | str | 是 | 昵称（≤40 字符） |
| college | str | 是 | 学院 |
| contact | str | 是 | 联系方式（≤80 字符） |
| password_hash | str | 是 | PBKDF2 哈希值 |
| age | int | 否 | 年龄 |

**返回：** 新用户的 `id`（int）

**示例：**

```python
from backend import database, utils

user_id = database.create_user(
    "2026000001", "张三", "计算机学院",
    "zhangsan@ucas.ac.cn", utils.hash_password("123456"), 21
)
```

#### `get_user_by_student_id(student_id: str) -> dict | None`

按学号查询用户。

**返回：** 用户字典或 None。字典包含字段：`id`, `student_id`, `nickname`, `age`, `college`, `contact`, `password_hash`, `trust_score`, `created_at`

#### `get_user_by_id(user_id: int) -> dict | None`

按 ID 查询用户。返回字段同上。

#### `update_user(user_id, nickname, college, contact) -> None`

更新用户昵称、学院、联系方式。

#### `list_users() -> list[dict]`

列出所有用户（按 id 排序）。

---

### 3.3 物品管理

#### `create_item(...) -> int`

发布新物品。

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| seller_id | int | 是 | 卖家 ID |
| name | str | 是 | 物品名称（≤80 字符） |
| category | str | 是 | 类别：书籍/数码/生活/其他 |
| original_price | float | 是 | 原价（>0） |
| expected_price | float | 否 | 期望价格 |
| suggested_price | float | 否 | 系统建议价 |
| description | str | 是 | 描述（≤500 字符） |
| campus | str | 是 | 交易校区 |
| condition_score | int | 是 | 新旧程度 1-10 |
| negotiable | bool | 是 | 是否接受议价 |
| isbn | str | 否 | ISBN（书籍） |
| author | str | 否 | 作者 |
| publisher | str | 否 | 出版社 |
| year_of_publication | int | 否 | 出版年份 |

**返回：** 新物品的 `id`（int）

**示例：**

```python
item_id = database.create_item(
    seller_id=1, name="高等数学（第七版）", category="书籍",
    original_price=59.8, expected_price=25.0, suggested_price=22.5,
    description="同济大学版，上下册，有少量笔记", campus="主校区",
    condition_score=7, negotiable=True, isbn="9787040396638",
    author="同济大学数学系", publisher="高等教育出版社",
    year_of_publication=2014
)
```

#### `update_item(item_id, seller_id, name, expected_price, description, campus, condition_score, negotiable, status) -> None`

更新物品信息。验证 `seller_id` 匹配。

#### `get_item(item_id: int) -> dict | None`

获取物品详情（含卖家昵称和联系方式）。

**返回字段：** `id`, `seller_id`, `ISBN`, `name`, `category`, `author`, `publisher`, `year_of_publication`, `original_price`, `expected_price`, `suggested_price`, `description`, `campus`, `condition_score`, `negotiable`, `status`, `views`, `created_at`, `updated_at`, `seller_name`, `seller_contact`

#### `list_items(status=None, seller_id=None) -> list[dict]`

列出物品，支持按状态和卖家筛选。按发布时间倒序。

#### `search_items(keyword="", category=None, campus=None, min_price=None, max_price=None, sort_by="最新发布") -> list[dict]`

搜索物品。

**参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| keyword | str | 关键词（匹配名称、描述、作者、ISBN） |
| category | str | 类别筛选，`"全部"` 或 `None` 表示不限 |
| campus | str | 校区筛选，`"全部"` 或 `None` 表示不限 |
| min_price | float | 最低价 |
| max_price | float | 最高价 |
| sort_by | str | 排序方式（见下表） |

**sort_by 可选值：**

| 值 | 排序规则 |
|----|----------|
| `"最新发布"` | 按 created_at DESC |
| `"价格从低到高"` | 按 display_price ASC |
| `"价格从高到低"` | 按 display_price DESC |
| `"新旧程度最高"` | 按 condition_score DESC |
| `"浏览最多"` | 按 views DESC |
| `"出版年份最新"` | 按 year_of_publication DESC |

#### `increment_item_views(item_id: int) -> None`

浏览量 +1。

---

### 3.4 求购意向

#### `create_purchase_intent(buyer_id, category, budget_min, budget_max, expected_condition, campus, description) -> int`

创建求购意向。返回意向 ID。

**参数：**

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| buyer_id | int | 是 | 买家 ID |
| category | str | 是 | 求购类别 |
| budget_min | float | 是 | 最低预算 |
| budget_max | float | 是 | 最高预算 |
| expected_condition | int | 是 | 期望新旧 1-10 |
| campus | str | 是 | 期望校区 |
| description | str | 是 | 求购描述 |

#### `update_intent_status(intent_id, buyer_id, status) -> None`

更新意向状态。验证 `buyer_id`。`status` 可选：`"active"`, `"closed"`。

#### `get_intent(intent_id: int) -> dict | None`

获取意向详情（含买家昵称和联系方式）。

#### `list_intents(status=None, buyer_id=None) -> list[dict]`

列出意向，支持按状态和买家筛选。

---

### 3.5 交易管理

#### `create_transaction(item_id, buyer_id, seller_id, final_price) -> int`

创建成交记录，同时将物品状态设为 `"sold"`。返回成交 ID。

**参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| item_id | int | 物品 ID |
| buyer_id | int | 买家 ID |
| seller_id | int | 卖家 ID |
| final_price | float | 成交价 |

#### `list_transactions(limit=None) -> list[dict]`

列出成交记录（含物品名、类别、买卖家昵称）。按时间倒序。

---

### 3.6 消息系统

#### `create_message(sender_id, receiver_id, item_id, intent_id, content) -> int`

发送站内消息。返回消息 ID。

**参数：**

| 参数 | 类型 | 说明 |
|------|------|------|
| sender_id | int | 发送者 ID |
| receiver_id | int | 接收者 ID |
| item_id | int \| None | 关联物品 ID |
| intent_id | int \| None | 关联意向 ID |
| content | str | 消息内容 |

#### `list_messages(user_id: int) -> list[dict]`

列出用户的所有收发消息（含发送者/接收者昵称、物品名、意向类别）。

---

### 3.7 搜索日志

#### `log_search(user_id, keyword) -> None`

记录搜索关键词。空关键词静默返回。

---

### 3.8 统计分析

#### `get_dashboard_stats() -> dict`

返回看板统计。

**返回字段：**

| 字段 | 类型 | 说明 |
|------|------|------|
| active_items | int | 在售物品数 |
| today_new | int | 今日新增 |
| month_transactions | int | 本月成交数 |
| total_users | int | 总用户数 |
| total_ratings | int | 总评分数 |
| total_books | int | 物品总数 |

#### `get_publish_trend(days=7) -> list[dict]`

近 N 天发布趋势。每条记录含 `day`（日期字符串）和 `count`（发布数）。

#### `get_category_counts() -> list[dict]`

活跃物品按类别分组计数。含 `category` 和 `count`。

#### `get_active_prices() -> list[float]`

所有活跃物品的展示价格列表。

#### `get_top_search_terms(limit=10) -> list[dict]`

热门搜索词 Top N。含 `keyword` 和 `count`。

#### `get_recent_items(limit=5) -> list[dict]`

最近发布的物品。

#### `get_recent_intents(limit=3) -> list[dict]`

最近的求购意向。

---

### 3.9 评分系统

#### `get_ratings_for_isbn(isbn: str) -> list[dict]`

获取某 ISBN 的所有评分（含评分者昵称）。

#### `get_user_rating_count(user_id: int) -> int`

获取用户的评分总数。

---

### 3.10 模型训练数据

#### `get_training_rows() -> list[dict]`

获取成交记录与物品信息的关联数据，用于定价模型训练。返回字段：`item_id`, `category`, `original_price`, `expected_price`, `condition_score`, `views`, `ISBN`, `author`, `publisher`, `year_of_publication`, `created_at`, `final_price`, `sold_at`

#### `get_category_average_price(category: str) -> float | None`

获取某类别的历史平均成交价。

#### `get_pricing_history(limit=100) -> list[dict]`

获取定价历史记录。

---

## 4. matching 模块接口

### 4.1 评分计算

#### `score_item_for_intent(intent, item) -> dict`

计算单个物品对单个求购意向的匹配得分。

**参数：**
- `intent` — 求购意向字典（需含 `category`, `budget_min`, `budget_max`, `expected_condition`, `campus`）
- `item` — 物品字典（需含 `category`, `display_price`, `condition_score`, `campus`）

**返回：**

| 字段 | 类型 | 权重 | 说明 |
|------|------|------|------|
| category_score | float | 30% | 品类匹配（0 或 100） |
| price_score | float | 30% | 价格匹配（0-100，线性衰减） |
| condition_match_score | float | 20% | 新旧匹配（0-100） |
| campus_score | float | 20% | 校区匹配（40/70/100） |
| total_score | float | — | 加权总分（0-100） |

### 4.2 推荐接口

#### `recommend_items_for_intent(intent_id, limit=20) -> list[dict]`

为求购意向推荐匹配物品。跳过卖家=买家的物品。

**返回：** 物品字段 + `display_price` + 各维度得分 + `total_score`，按 `total_score` 降序。

#### `recommend_intents_for_item(item_id, limit=20) -> list[dict]`

为在售物品推荐匹配的求购意向。跳过买家=卖家的意向。

**返回：** 意向字段 + 各维度得分 + `total_score`，按 `total_score` 降序。

---

## 5. models 模块接口

### 5.1 预测

#### `predict_price(item_payload) -> float`

智能定价预测。

**参数：**

| 字段 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| category | str | — | 类别 |
| original_price | float | — | 原价 |
| condition_score | int | — | 新旧程度 1-10 |
| days_since_posted | int | 0 | 发布天数 |
| year_of_publication | int | 2000 | 出版年份 |

**返回：** 建议价格（float），范围 `[1.0, original_price × 1.2]`

**逻辑：** 优先使用 RandomForest 模型预测，模型不可用时回退到规则定价（基于新旧程度因子 + 类别均价混合）。

**示例：**

```python
from backend.models import predict_price

price = predict_price({
    "category": "书籍",
    "original_price": 59.8,
    "condition_score": 7,
    "year_of_publication": 2014,
})
```

### 5.2 训练

#### `train_model() -> dict`

训练定价模型。

**返回：** `{"mae": float, "r2": float, "samples": int, "trained_at": str}`

**异常：** `RuntimeError` — 训练样本少于 20 条

#### `ensure_model() -> dict`

确保模型可用（不存在则训练）。返回模型指标。

#### `load_metrics() -> dict`

加载已保存的模型指标。返回空字典（如文件不存在）。

---

## 6. utils 模块接口

### 6.1 常量

| 常量 | 值 |
|------|-----|
| `CATEGORIES` | `["书籍", "数码", "生活", "其他"]` |
| `CAMPUSES` | `["东校区", "西校区", "南校区", "北校区", "主校区"]` |
| `COLLEGES` | `["计算机学院", "经济管理学院", "外国语学院", "机械工程学院", "艺术学院", "法学院", "医学院", "数学学院", "文学院", "物理学院"]` |

### 6.2 密码安全

#### `hash_password(password: str) -> str`

PBKDF2-HMAC-SHA256 哈希（120,000 次迭代，16 字节盐）。返回格式：`"{salt}${digest}"`

#### `verify_password(password: str, password_hash: str) -> bool`

验证密码。使用 `hmac.compare_digest` 进行时序安全比较。

### 6.3 数据验证

#### `validate_student_id(student_id) -> tuple[bool, str]`

验证学号（纯数字，6-12 位）。返回 `(True, "")` 或 `(False, error_message)`。

#### `validate_required_text(value, field_name, max_length=200) -> tuple[bool, str]`

验证必填文本（非空，≤max_length 字符）。

#### `validate_price(value, field_name="价格", allow_zero=False) -> tuple[bool, str]`

验证价格（≥0.01，≤1,000,000）。

#### `validate_item_payload(name, original_price, expected_price, description, condition_score) -> list[str]`

验证物品发布数据。返回错误列表（空列表表示通过）。

**校验规则：**
- 名称非空（≤80 字符）
- 描述非空（≤500 字符）
- 原价 > 0
- 期望价 > 0（如提供）
- 期望价 ≤ 2 × 原价
- 新旧程度在 1-10 范围内

#### `validate_intent_payload(budget_min, budget_max, expected_condition, description) -> list[str]`

验证求购意向数据。返回错误列表。

**校验规则：**
- 最低预算 ≥ 0
- 最高预算 > 0
- 最低预算 ≤ 最高预算
- 期望新旧在 1-10 范围内
- 描述非空（≤500 字符）

### 6.4 校区匹配

#### `campus_score(item_campus, target_campus) -> float`

校区距离得分。

| 条件 | 得分 |
|------|------|
| 同校区 | 1.0 |
| 相邻校区 | 0.7 |
| 远距校区 | 0.4 |

**相邻关系：**
- 主校区 ↔ 东校区、西校区
- 东校区 ↔ 主校区、南校区
- 西校区 ↔ 主校区、北校区
- 南校区 ↔ 东校区
- 北校区 ↔ 西校区

### 6.5 格式化

#### `format_price(value) -> str`

格式化价格为 `"¥X,XXX.XX"`。`None` 或无效值返回 `"未填写"`。

#### `short_time(value) -> str`

格式化时间为 `"MM-DD HH:MM"`。无法解析返回 `"未知时间"`。

#### `display_price(item) -> float`

获取物品展示价格。优先级：`expected_price` > `suggested_price` > `original_price`。全为 `None` 时返回 `0.0`。

#### `clamp(value, min_value, max_value) -> float`

标准钳制函数，将值限制在 `[min_value, max_value]` 范围内。

---

## 7. data_loader 模块接口

#### `load_data(sample_size=2000) -> None`

加载数据到数据库。

**逻辑：**
1. 如数据库已有 ≥10 条用户记录，跳过
2. 优先使用 `load_shixun_data` 导入真实数据
3. 失败时回退到 `generate_mock_data` 生成模拟数据
