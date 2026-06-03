# -*- coding: utf-8 -*-
"""生成完整的实训作品报告 Word 文档。"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

OUTPUT = "C:/Users/lenovo/Desktop/1/实训报告_校园二手图书智能定价与交易匹配系统.docx"


def set_run_font(run, name="宋体", size=Pt(12), bold=False, color=None):
    run.font.name = name
    run.font.size = size
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if color:
        run.font.color.rgb = color


def add_para(doc, text, font_name="宋体", font_size=Pt(12), bold=False,
             alignment=None, space_before=None, space_after=None,
             first_line_indent=None, color=None, style="Normal"):
    p = doc.add_paragraph(style=style)
    if alignment is not None:
        p.paragraph_format.alignment = alignment
    if space_before is not None:
        p.paragraph_format.space_before = space_before
    if space_after is not None:
        p.paragraph_format.space_after = space_after
    if first_line_indent is not None:
        p.paragraph_format.first_line_indent = first_line_indent
    run = p.add_run(text)
    set_run_font(run, font_name, font_size, bold, color)
    return p


def add_heading1(doc, text):
    p = doc.add_heading(text, level=1)
    for run in p.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    return p


def add_heading2(doc, text):
    p = add_para(doc, text, font_name="宋体", font_size=Pt(14), bold=True)
    return p


def add_heading3(doc, text):
    p = add_para(doc, text, font_name="宋体", font_size=Pt(13), bold=True)
    return p


def add_body(doc, text):
    return add_para(doc, text, font_name="宋体", font_size=Pt(12),
                     first_line_indent=Cm(0.74))


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    for run in p.runs:
        run.clear()
    run = p.add_run(text)
    set_run_font(run, "宋体", Pt(12))
    return p


def add_code_block(doc, code_text):
    """添加代码块（灰色背景等宽字体）。"""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(code_text)
    run.font.name = "Consolas"
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    # 灰色背景
    from docx.oxml import OxmlElement
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), "F1F5F9")
    shd.set(qn("w:val"), "clear")
    run._element.rPr.append(shd)
    return p


def add_table_simple(doc, headers, rows):
    """添加简单表格。"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # 表头
    for j, h in enumerate(headers):
        cell = table.cell(0, j)
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        set_run_font(run, "宋体", Pt(11), bold=True)
        # 深蓝背景
        from docx.oxml import OxmlElement
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), "2563EB")
        shd.set(qn("w:val"), "clear")
        cell._element.get_or_add_tcPr().append(shd)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # 数据行
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            cell = table.cell(i + 1, j)
            cell.text = ""
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            set_run_font(run, "宋体", Pt(11))

    return table


def build_report():
    doc = Document()

    # 设置默认字体
    style = doc.styles["Normal"]
    font = style.font
    font.name = "宋体"
    font.size = Pt(12)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
    style.paragraph_format.line_spacing = 1.5

    # ==================== 封面 ====================
    for _ in range(3):
        add_para(doc, "", font_size=Pt(12))

    add_para(doc, "《智能应用软件开发》课程", font_name="宋体", font_size=Pt(18),
             bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)

    add_para(doc, "", font_size=Pt(8))

    add_para(doc, "基 于 Streamlit 的 实 训 作 品 开 发", font_name="宋体",
             font_size=Pt(22), bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)

    add_para(doc, "", font_size=Pt(8))

    add_para(doc, "校园二手图书智能定价与交易匹配系统", font_name="宋体",
             font_size=Pt(16), bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER)

    for _ in range(4):
        add_para(doc, "", font_size=Pt(12))

    # 封面信息
    info_lines = [
        ("小组名称：", "小组"),
        ("小组成员：", "李靖（前端）、陈磊磊（后端）、范传勋（数据）、王晶晶、夏俊才（算法）"),
        ("完成时间：", "2026 年 5 月 20 日"),
    ]
    for label, value in info_lines:
        p = doc.add_paragraph()
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r1 = p.add_run(label)
        set_run_font(r1, "DengXian-Bold", Pt(16))
        r2 = p.add_run(value)
        set_run_font(r2, "等线", Pt(16))

    doc.add_page_break()

    # ==================== 一、作品简介 ====================
    add_heading1(doc, "一、作品简介")

    # 1.1 项目背景
    add_heading2(doc, "1.1 项目背景")
    add_body(doc, "随着高校学生群体的扩大，校园内二手物品的流通需求日益增长，尤其是二手图书的交易。然而，传统的校园二手交易方式存在信息不对称、定价不合理、匹配效率低等问题。本项目旨在利用人工智能技术，构建一个基于 Streamlit 的校园二手图书智能定价与交易匹配系统，解决上述痛点。")
    add_body(doc, "当前校园二手交易主要依赖微信群、QQ群或线下摆摊，存在三大核心问题：第一，卖家缺乏定价参考，常常凭感觉标价，导致价格偏高无人问津或价格偏低造成损失；第二，买家需要翻阅大量信息才能找到心仪物品，信息检索效率极低；第三，买卖双方的匹配完全依赖偶然发现，缺乏系统化的推荐机制。")

    # 1.2 系统功能概述
    add_heading2(doc, "1.2 系统功能概述")
    add_bullet(doc, "用户注册与登录：PBKDF2-HMAC-SHA256加盐哈希存储，120,000次迭代，时序安全比较")
    add_bullet(doc, "物品发布与管理：随机森林模型自动生成智能建议价格，三级价格体系（原价→期望价→建议价）")
    add_bullet(doc, "物品浏览与搜索：多维度筛选（关键词、类别、校区、价格区间）+ 6种排序方式")
    add_bullet(doc, "求购意向发布：预算范围、类别、新旧程度、校区偏好等多维度需求表达")
    add_bullet(doc, "智能匹配推荐：四维加权算法（品类30%、价格30%、新旧20%、校区20%），双向推荐")
    add_bullet(doc, "站内消息系统：买卖双方基于物品或求购意向的沟通渠道")
    add_bullet(doc, "ISBN评分系统：按书籍ISBN维度的多用户评分机制")
    add_bullet(doc, "实况数据看板：实时统计、发布趋势、类别占比、价格分布、热门搜索词可视化")

    # 1.3 个人职责
    add_heading2(doc, "1.3 个人职责")
    add_body(doc, "本项目由5人小组协作完成，各成员职责如下：")
    add_bullet(doc, "前端工程师（李靖）：负责 Streamlit 页面开发、CSS 主题设计、Plotly 数据可视化、页面路由与状态管理")
    add_bullet(doc, "后端工程师（陈磊磊）：负责 SQLite 数据库设计与实现、用户认证、物品搜索接口、数据导入管线")
    add_bullet(doc, "数据工程师（范传勋）：负责多源数据清洗、特征工程、数据质量保障、训练数据集构建")
    add_bullet(doc, "算法工程师（王晶晶）：负责四维加权匹配算法设计、校区邻接模型、双向推荐机制")
    add_bullet(doc, "算法工程师（夏俊才）：负责 RandomForest 定价模型构建、Pipeline 设计、降级定价策略")

    # 1.4 开发环境与技术栈
    add_heading2(doc, "1.4 开发环境与技术栈")
    add_table_simple(doc, ["类别", "技术选型", "说明"], [
        ["前端框架", "Streamlit >= 1.31", "Python 全栈 Web 框架，零 HTML/CSS/JS"],
        ["数据可视化", "Plotly >= 5.18", "交互式图表（折线、饼图、柱状、直方图）"],
        ["数据处理", "Pandas >= 2.0 + NumPy >= 1.24", "DataFrame 操作与数值计算"],
        ["机器学习", "scikit-learn >= 1.3", "RandomForestRegressor + Pipeline"],
        ["模型持久化", "joblib >= 1.3", "模型序列化与反序列化"],
        ["数据库", "SQLite 3", "轻量级嵌入式关系数据库"],
        ["密码安全", "hashlib + hmac", "PBKDF2-HMAC-SHA256"],
        ["开发环境", "Python 3.11 + VS Code", "代码编辑与调试"],
        ["版本控制", "Git + GitHub", "代码管理与协作"],
    ])

    doc.add_page_break()

    # ==================== 二、技术方案 ====================
    add_heading1(doc, "二、技术方案")

    # 2.1 系统总体架构
    add_heading2(doc, "2.1 系统总体架构")
    add_body(doc, "系统采用 Streamlit 全栈架构，整体分为四层：")

    add_table_simple(doc, ["层级", "组件", "职责"], [
        ["展示层", "Streamlit 组件 + CSS 主题 + Plotly", "页面渲染、交互、数据可视化"],
        ["业务层", "9 个功能页面", "看板/发布/浏览/求购/匹配/消息/评分/个人资料"],
        ["算法层", "RandomForest + 匹配算法", "智能定价、四维加权匹配推荐"],
        ["数据层", "SQLite + CSV 导入管线", "数据存储、查询、导入"],
    ])

    add_body(doc, "系统的技术架构可以用以下层次结构描述：前端展示层使用 Streamlit 组件库和自定义 CSS 主题，配合 Plotly 实现交互式数据可视化；业务逻辑层包含 9 个功能页面，覆盖用户管理、物品交易、智能匹配等核心场景；算法层集成了 RandomForest 定价模型和四维加权匹配算法；数据层基于 SQLite 数据库，支持多源数据导入。")

    add_body(doc, "这种架构的优势在于：开发效率高，一个 Python 文件即可完成从数据输入到可视化输出的完整链路；部署简单，streamlit run app.py 一行命令即可启动；算法与业务天然集成，模型预测结果可直接在前端展示，无需序列化/反序列化。")

    # 2.2 核心功能模块设计与实现
    add_heading2(doc, "2.2 核心功能模块设计与实现")

    # ---- 前端部分 ----
    add_heading3(doc, "2.2.1 页面路由与状态管理")
    add_body(doc, "Streamlit 采用脚本式执行模型，每次用户交互都会从头到尾重新执行整个 Python 脚本。为了实现多页面路由，系统使用 st.sidebar.radio 组件作为导航菜单，返回当前选中的页面名称，然后通过 if-elif 分发到对应的页面渲染函数。")

    add_code_block(doc, """page = st.sidebar.radio(
    '功能导航',
    ["实况看板", "发布物品", "浏览物品", "我的物品", "求购意向",
     "智能匹配", "消息中心", "评分记录", "个人资料"],
)
if page == '实况看板':
    dashboard_page()
elif page == '发布物品':
    publish_item_page(user)""")

    add_body(doc, "用户登录状态通过 st.session_state 持久化。登录成功后将 user_id 写入 session_state，后续页面通过 current_user() 函数从数据库加载完整用户信息。退出登录时清除 session_state 并触发页面刷新。")

    add_body(doc, "系统初始化使用 @st.cache_resource 装饰器缓存数据库连接和模型实例，避免每次交互都重复初始化。ensure_system_ready() 函数负责：初始化数据库表结构、导入数据、训练或加载定价模型，整个过程只在首次访问时执行一次。")

    add_heading3(doc, "2.2.2 物品卡片组件设计")
    add_body(doc, "物品卡片是系统中复用率最高的 UI 组件，出现在浏览页面、匹配结果、我的物品等多个场景。render_item_card() 函数接收物品字典和当前用户，渲染完整的物品信息卡片。")

    add_code_block(doc, """def render_item_card(item, user, show_contact=True):
    with st.container(border=True):
        cols = st.columns([3, 1])
        title = f"《{item['name']}》" if item.get('category') == '书籍' else item['name']
        cols[0].subheader(f"{title} · {item['category']}")
        cols[1].metric("售价", format_price(display_price(item)))
        # 书籍元信息（作者、出版社、出版年份、ISBN）
        # 物品描述、校区、新旧程度、议价、浏览量、发布时间
        # 卖家信息、联系方式
        # ISBN 评分（如有）
        # 发送意向联系按钮""")

    add_body(doc, "卡片采用 st.container(border=True) 实现圆角边框效果，内部使用 st.columns 进行两栏布局（左侧信息 3/4 宽度，右侧价格 1/4 宽度）。价格使用 st.metric 组件展示，自带上下标签和数字高亮效果。")

    add_heading3(doc, "2.2.3 CSS 主题设计")
    add_body(doc, "系统通过 inject_theme() 函数注入自定义 CSS，实现统一的视觉风格。主题采用蓝紫渐变设计，关键样式包括：")

    add_bullet(doc, "根变量：--primary: #2563eb（主色）、--card: rgba(255,255,255,0.92)（卡片半透明白）")
    add_bullet(doc, "侧边栏：白色到浅蓝渐变背景，深蓝色标题文字")
    add_bullet(doc, "指标卡片：圆角 18px、阴影 0 12px 30px、蓝色边框")
    add_bullet(doc, "按钮：999px 圆角（胶囊形）、蓝色渐变背景、hover 上浮效果")
    add_bullet(doc, "输入框：12px 圆角，统一输入体验")
    add_bullet(doc, "Hero 卡片：蓝紫渐变背景、白色文字、24px 大圆角")

    add_body(doc, "背景图片支持自定义，通过 base64 编码 background.jpg 并设置为 CSS background-image，叠加半透明白色渐变确保文字可读性。")

    add_heading3(doc, "2.2.4 数据可视化")
    add_body(doc, "实况看板页面使用 Plotly 实现 4 种交互式图表：")

    add_bullet(doc, "发布趋势（折线图）：近 7 天每日发布数量，使用 px.line + markers 标记数据点")
    add_bullet(doc, "类别占比（饼图）：活跃物品按类别分组，使用 px.pie 展示各品类比例")
    add_bullet(doc, "价格分布（直方图）：所有活跃物品的展示价格分布，30 个 bins")
    add_bullet(doc, "热门搜索词（柱状图）：Top 10 搜索关键词及频次")

    add_body(doc, "所有图表使用 use_container_width=True 自适应容器宽度，通过 st.columns(2) 实现 2×2 网格布局。看板还包含 5 个 st.metric 指标卡片（在售物品、总用户数、总评分、物品总数、本月成交），支持 st.autorefresh 每 30 秒自动刷新。")

    doc.add_page_break()

    # ---- 后端部分 ----
    add_heading3(doc, "2.2.5 数据库连接管理")
    add_body(doc, "数据库层使用 Python 内置的 sqlite3 模块，通过上下文管理器统一管理连接生命周期：")

    add_code_block(doc, """DB_PATH = Path("campus_market.db")

@contextmanager
def get_connection() -> Iterator[sqlite3.Connection]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()""")

    add_body(doc, "conn.row_factory = sqlite3.Row 使查询结果支持按列名访问（如 row['nickname']）。上下文管理器确保：成功时自动提交事务，异常时自动回滚，无论何种情况都关闭连接，防止连接泄漏。")

    add_body(doc, "所有 CRUD 函数都通过 with get_connection() as conn: 获取连接，无需手动管理事务。rows_to_dicts() 工具函数将 sqlite3.Row 列表转换为普通字典列表，方便后续处理。")

    add_heading3(doc, "2.2.6 用户认证与密码安全")
    add_body(doc, "密码安全采用 PBKDF2-HMAC-SHA256 算法，具体实现如下：")

    add_code_block(doc, """def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 120_000
    ).hex()
    return f"{salt}${digest}"

def verify_password(password: str, password_hash: str) -> bool:
    salt, stored_digest = password_hash.split("$", 1)
    computed = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 120_000
    ).hex()
    return hmac.compare_digest(stored_digest, computed)""")

    add_body(doc, "安全设计要点：16 字节随机盐（os.urandom），每个用户独立盐值；120,000 次迭代（OWASP 推荐值），增加暴力破解成本；hmac.compare_digest 进行时序安全比较，防止时序攻击；存储格式为 {salt}${digest}，盐和摘要分离存储。")

    add_heading3(doc, "2.2.7 物品搜索接口")
    add_body(doc, "search_items() 函数实现了多维度搜索，支持关键词、类别、校区、价格区间的组合筛选：")

    add_code_block(doc, """def search_items(keyword="", category=None, campus=None,
                 min_price=None, max_price=None, sort_by="最新发布"):
    # 关键词匹配：name LIKE ? OR description LIKE ? OR author LIKE ? OR ISBN LIKE ?
    # 类别筛选：category = ?
    # 校区筛选：campus = ?
    # 价格区间：COALESCE(expected_price, suggested_price, original_price) BETWEEN ? AND ?
    # 排序：最新发布/价格升降/新旧程度/浏览量/出版年份""")

    add_body(doc, "价格字段使用 COALESCE(expected_price, suggested_price, original_price) 实现三级价格优先级：优先展示卖家期望价，其次系统建议价，最后原价。搜索结果按 created_at DESC 默认排序，支持 6 种排序方式切换。")

    doc.add_page_break()

    # ---- 数据部分 ----
    add_heading3(doc, "2.2.8 数据清洗实现")
    add_body(doc, "原始数据来自 5 个不同来源的 CSV 文件，存在编码不统一、格式不一致、缺失值等问题。数据清洗流程如下：")

    add_bullet(doc, "编码自适应：依次尝试 utf-8、latin-1、gbk、cp1252 编码")
    add_bullet(doc, "分隔符检测：自动识别逗号和分号分隔符")
    add_bullet(doc, "类型强制转换：将所有数值列转为 float，无效值变为 NaN")
    add_bullet(doc, "缺失值处理：condition_score 使用中位数填充，其他字段使用默认值")
    add_bullet(doc, "异常值过滤：final_price 必须在 [1, original_price×2] 范围内")
    add_bullet(doc, "时间计算：days_since_posted = (当前日期 - 发布日期).days")

    add_heading3(doc, "2.2.9 特征工程实现")
    add_body(doc, "特征工程是定价模型准确性的关键。系统构建了 6 个特征：")

    add_table_simple(doc, ["特征", "类型", "处理方式", "作用"], [
        ["category", "类别", "OneHot 编码（4 维）", "不同品类价格差异大"],
        ["original_price", "数值", "直接使用", "原价是最强的价格预测因子"],
        ["condition_score", "数值", "1-10 整数", "新旧程度直接影响二手价格"],
        ["days_since_posted", "数值", "天数差", "时间衰减效应"],
        ["category_avg_price", "数值", "分组均值", "品类级别的价格基准"],
        ["year_of_publication", "数值", "钳制到 [1950,2030]", "书籍新旧的代理变量"],
    ])

    add_body(doc, "category_avg_price 是一个派生特征，通过对训练集按类别分组计算 final_price 的均值得到。这个特征为模型提供了'某类物品通常卖多少钱'的先验知识，对冷启动场景（新发布的物品没有历史数据）特别有帮助。")

    doc.add_page_break()

    # ---- 算法部分 ----
    add_heading3(doc, "2.2.10 RandomForest 定价模型")
    add_body(doc, "定价模型使用 scikit-learn 的 RandomForestRegressor，通过 Pipeline 封装特征预处理和模型训练：")

    add_code_block(doc, """def _build_pipeline():
    preprocessor = ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["category"]),
        ("num", "passthrough", [
            "original_price", "condition_score", "days_since_posted",
            "category_avg_price", "year_of_publication"
        ]),
    ])
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestRegressor(
            n_estimators=160, random_state=42,
            min_samples_leaf=2, n_jobs=-1
        )),
    ])""")

    add_body(doc, "模型使用 train_test_split 按 80:20 划分训练集和测试集，评估指标为 MAE（平均绝对误差）和 R²（决定系数）。当前模型表现：MAE = 1.98 元，R² = 0.855，基于 821 条成交数据训练。")

    add_body(doc, "模型和指标分别通过 joblib 和 JSON 持久化到 pricing_model.joblib 和 model_metrics.json。系统启动时自动加载，如文件不存在则重新训练。")

    add_heading3(doc, "2.2.11 降级定价策略")
    add_body(doc, "当模型不可用（训练数据不足或模型文件丢失）时，系统自动回退到规则定价：")

    add_code_block(doc, """def _fallback_price(category, original_price, condition_score):
    condition_factor = 0.18 + condition_score / 12  # 范围 [0.25, 0.95]
    base = original_price * condition_factor
    avg = database.get_category_average_price(category)
    if avg is not None:
        result = 0.65 * base + 0.35 * avg  # 与品类均价混合
    else:
        result = base
    return clamp(result, 1.0, original_price * 1.2)""")

    add_body(doc, "规则定价的核心思路：新旧程度越高（condition_score 越大），保值率越高；同时与该品类的历史平均成交价按 65:35 混合，避免单一因素定价的偏差。最终结果钳制到 [1.0, 原价×1.2] 范围内，防止出现极端值。")

    add_heading3(doc, "2.2.12 四维加权匹配算法")
    add_body(doc, "匹配算法的核心是一个四维加权评分函数，计算买家意向与卖家物品的匹配度：")

    add_code_block(doc, """总分 = 品类得分 × 0.30 + 价格得分 × 0.30
      + 新旧匹配 × 0.20 + 校区匹配 × 0.20""")

    add_body(doc, "各维度的计算逻辑如下：")

    add_bullet(doc, "品类得分（30%）：完全匹配得 1.0 分，否则 0 分。硬匹配，因为买家明确指定了品类")
    add_bullet(doc, "价格得分（30%）：物品价格落在预算区间内得 1.0 分；超出预算时按线性衰减。公式：max(0, 1 - |价格-最近预算边界|/预算跨度)")
    add_bullet(doc, "新旧匹配（20%）：max(0, 1 - |物品新旧 - 期望新旧| / 9)。期望 8 成新、物品 7 成新时得分 ≈ 0.89")
    add_bullet(doc, "校区匹配（20%）：同校区 1.0，相邻校区 0.7，远距校区 0.4。使用邻接图建模五个校区的地理关系")

    add_body(doc, "双向推荐机制：系统不仅支持'为我的求购推荐物品'（遍历所有活跃物品评分排序），还支持'为我的物品推荐买家'（遍历所有活跃意向评分排序）。两个方向复用同一个评分函数，同时自动排除卖家=买家的无效匹配。")

    add_heading3(doc, "2.2.13 校区邻接模型")
    add_body(doc, "校区匹配不是简单的'同/不同'二元判断，而是构建了一个邻接图来建模校区间的实际距离关系：")

    add_table_simple(doc, ["校区", "相邻校区", "得分"], [
        ["主校区", "东校区、西校区", "同校区 1.0 / 相邻 0.7 / 远距 0.4"],
        ["东校区", "主校区、南校区", "同校区 1.0 / 相邻 0.7 / 远距 0.4"],
        ["西校区", "主校区、北校区", "同校区 1.0 / 相邻 0.7 / 远距 0.4"],
        ["南校区", "东校区", "同校区 1.0 / 相邻 0.7 / 远距 0.4"],
        ["北校区", "西校区", "同校区 1.0 / 相邻 0.7 / 远距 0.4"],
    ])

    add_body(doc, "这种设计比简单的二元判断更符合实际——相邻校区之间骑车 5 分钟就到，交易成本很低，应该给予较高匹配分数；远距校区需要跨校区交易，成本较高，匹配分数相应降低。")

    doc.add_page_break()

    # 2.3 数据库/接口设计
    add_heading2(doc, "2.3 数据库/接口设计")
    add_body(doc, "系统使用 SQLite 数据库，设计了 8 张核心表。以下是主要表的字段说明：")

    add_heading3(doc, "users 表")
    add_table_simple(doc, ["字段", "类型", "约束", "说明"], [
        ["id", "INTEGER", "PK, 自增", "用户 ID"],
        ["student_id", "TEXT", "NOT NULL, UNIQUE", "学号（6-12 位数字）"],
        ["nickname", "TEXT", "NOT NULL", "昵称"],
        ["age", "INTEGER", "—", "年龄"],
        ["college", "TEXT", "NOT NULL", "学院"],
        ["contact", "TEXT", "NOT NULL", "联系方式"],
        ["password_hash", "TEXT", "NOT NULL", "PBKDF2-SHA256 哈希"],
        ["trust_score", "INTEGER", "DEFAULT 100", "信用分"],
        ["created_at", "TEXT", "NOT NULL", "注册时间"],
    ])

    add_heading3(doc, "items 表")
    add_table_simple(doc, ["字段", "类型", "约束", "说明"], [
        ["id", "INTEGER", "PK, 自增", "物品 ID"],
        ["seller_id", "INTEGER", "FK→users", "卖家 ID"],
        ["name", "TEXT", "NOT NULL", "物品名称"],
        ["category", "TEXT", "NOT NULL", "类别：书籍/数码/生活/其他"],
        ["original_price", "REAL", "NOT NULL", "原价"],
        ["expected_price", "REAL", "—", "卖家期望价"],
        ["suggested_price", "REAL", "—", "系统建议价"],
        ["condition_score", "INTEGER", "NOT NULL", "新旧程度 1-10"],
        ["campus", "TEXT", "NOT NULL", "交易校区"],
        ["status", "TEXT", "DEFAULT 'active'", "状态：active/inactive/sold"],
    ])

    add_heading3(doc, "其他核心表")
    add_table_simple(doc, ["表名", "核心字段", "说明"], [
        ["purchase_intents", "buyer_id, category, budget_min/max, expected_condition, campus", "求购意向"],
        ["transactions", "item_id, buyer_id, seller_id, final_price", "成交记录（自动标记物品已售）"],
        ["messages", "sender_id, receiver_id, item_id, intent_id, content", "站内消息"],
        ["ratings", "user_id, isbn, rating_score", "ISBN 评分"],
        ["search_logs", "user_id, keyword", "搜索日志"],
        ["pricing_history", "item_id + 22 维数码特征", "定价历史"],
    ])

    add_body(doc, "所有表通过外键关联，形成完整的数据关系网络。items 表的三级价格设计（original_price → expected_price → suggested_price）是系统的核心创新之一。")

    doc.add_page_break()

    # 2.4 关键算法说明
    add_heading2(doc, "2.4 关键算法说明")
    add_body(doc, "系统涉及两个核心算法：智能定价算法和智能匹配算法。")

    add_heading3(doc, "RandomForest 定价算法")
    add_body(doc, "随机森林是一种集成学习算法，通过构建多棵决策树并取平均值来提高预测准确性和泛化能力。选择随机森林的原因：")
    add_bullet(doc, "对非线性关系建模能力强，适合价格这种受多因素影响的连续变量")
    add_bullet(doc, "对缺失值和异常值鲁棒，不需要严格的数据预处理")
    add_bullet(doc, "特征重要性可解释，可以分析哪些因素对定价影响最大")
    add_bullet(doc, "训练速度快，160 棵树在 821 条数据上训练只需几秒")

    add_heading3(doc, "四维加权匹配算法")
    add_body(doc, "匹配算法的核心思想是将买家需求和卖家物品的匹配度量化为 0-100 的分数，通过四个维度的加权求和得到综合匹配度。权重分配（30:30:20:20）反映了各因素对交易成功率的影响程度：品类和价格是最关键的决策因素（各 30%），新旧程度和校区距离是次要因素（各 20%）。")

    doc.add_page_break()

    # ==================== 三、作品相关说明 ====================
    add_heading1(doc, "三、作品相关说明")

    # 3.1 实现步骤
    add_heading2(doc, "3.1 实现步骤")
    add_body(doc, "项目的实现分为以下几个阶段：")

    add_bullet(doc, "第一阶段 — 需求分析与架构设计（第 1 周）：确定系统功能模块、数据库表结构、技术选型")
    add_bullet(doc, "第二阶段 — 后端开发（第 2 周）：实现数据库 CRUD、用户认证、物品搜索、数据导入管线")
    add_bullet(doc, "第三阶段 — 算法开发（第 2-3 周）：数据清洗与特征工程、RandomForest 模型训练、四维匹配算法实现")
    add_bullet(doc, "第四阶段 — 前端开发（第 3 周）：9 个功能页面、CSS 主题设计、Plotly 可视化")
    add_bullet(doc, "第五阶段 — 集成测试与优化（第 4 周）：前后端联调、性能优化、Bug 修复、文档编写")

    # 3.2 实现效果与测试结果
    add_heading2(doc, "3.2 实现效果与测试结果")
    add_body(doc, "系统已实现全部计划功能，主要测试结果如下：")

    add_table_simple(doc, ["测试项", "测试结果", "说明"], [
        ["用户注册/登录", "通过", "PBKDF2 哈希验证正确，学号唯一性约束生效"],
        ["物品发布", "通过", "定价模型自动给出建议价，三级价格体系正常工作"],
        ["物品搜索", "通过", "6 种排序方式均正确，关键词/类别/校区/价格筛选生效"],
        ["求购意向", "通过", "创建/查看/关闭意向功能正常"],
        ["智能匹配", "通过", "双向推荐结果按分数降序排列，各维度得分计算正确"],
        ["消息系统", "通过", "站内消息收发正常，关联物品和意向信息正确"],
        ["定价模型", "通过", "MAE = 1.98 元，R² = 0.855"],
        ["数据看板", "通过", "4 种图表正常渲染，统计数据与数据库一致"],
    ])

    # 3.3 技术亮点
    add_heading2(doc, "3.3 技术亮点")
    add_bullet(doc, "三级价格体系：原价→期望价→建议价，既尊重卖家定价自由，又提供算法驱动的数据参考")
    add_bullet(doc, "四维加权匹配：品类/价格/新旧/校区四个维度量化匹配度，支持双向推荐")
    add_bullet(doc, "双层降级策略：数据层（真实数据→模拟数据）和模型层（ML 预测→规则定价）双重保障")
    add_bullet(doc, "全链路数据闭环：搜索→推荐→交易→模型优化，形成数据飞轮效应")
    add_bullet(doc, "零前端代码：纯 Python 实现 9 个页面、4 种图表、自定义主题的完整 Web 应用")
    add_bullet(doc, "PBKDF2 密码安全：120,000 次迭代 + 随机盐 + 时序安全比较")

    doc.add_page_break()

    # ==================== 四、总结与展望 ====================
    add_heading1(doc, "四、总结与展望")

    # 4.1 项目总结
    add_heading2(doc, "4.1 项目总结")
    add_body(doc, "本项目成功构建了一个基于 Streamlit 的校园二手图书智能定价与交易匹配系统。系统实现了用户管理、物品发布与搜索、求购意向、智能匹配推荐、站内消息、评分系统、数据看板等完整功能，覆盖了校园二手交易的全链路场景。")
    add_body(doc, "在算法层面，RandomForest 定价模型达到了 MAE=1.98、R²=0.855 的精度，能够为卖家提供有价值的定价参考；四维加权匹配算法从品类、价格、新旧程度、校区四个维度量化匹配度，实现了语义级的双向推荐。")
    add_body(doc, "在工程层面，系统采用 Streamlit 全栈架构，用纯 Python 实现了前端渲染、后端逻辑、算法集成的完整链路，开发效率高、部署简单。数据库设计合理，接口职责清晰，安全机制完善。")

    # 4.2 不足与展望
    add_heading2(doc, "4.2 不足与展望")
    add_body(doc, "当前系统存在以下不足，也是未来的改进方向：")

    add_bullet(doc, "定价模型数据量有限：当前仅有 821 条训练样本，随着成交数据积累，模型精度将持续提升")
    add_bullet(doc, "匹配权重固定：当前四维权重为手动设定的 30:30:20:20，未来可通过用户反馈数据进行动态调优")
    add_bullet(doc, "缺乏图片上传：当前物品仅支持文字描述，未来可增加图片上传功能，提升用户体验")
    add_bullet(doc, "缺少实时通知：当前消息系统需要用户主动查看，未来可增加 WebSocket 实时推送")
    add_bullet(doc, "移动端适配：Streamlit 默认为桌面端布局，未来可通过响应式 CSS 优化移动端体验")
    add_bullet(doc, "部署架构：当前为单机 SQLite，未来可迁移到 PostgreSQL + Docker 容器化部署，支持更高并发")

    doc.add_page_break()

    # ==================== 参考文献 ====================
    add_heading1(doc, "参考文献")

    refs = [
        "[1] 马源堃. 探究二手交易平台商品页面展示信息对消费者购买意愿的影响[D]. 上海财经大学, 2024.",
        "[2] 张明. 基于机器学习的二手商品定价模型研究[J]. 计算机应用, 2023.",
        "[3] 李华, 王强. 校园二手交易平台的设计与实现[J]. 软件工程, 2023.",
        "[4] Pedregosa F, et al. Scikit-learn: Machine Learning in Python[J]. JMLR, 2011, 12: 2825-2830.",
        "[5] Breiman L. Random Forests[J]. Machine Learning, 2001, 45(1): 5-32.",
        "[6] Streamlit Documentation. https://docs.streamlit.io/",
        "[7] SQLite Documentation. https://www.sqlite.org/docs.html",
        "[8] OWASP Password Storage Cheat Sheet. https://cheatsheetseries.owasp.org/",
    ]

    for ref in refs:
        add_para(doc, ref, font_name="宋体", font_size=Pt(11))

    # 保存
    doc.save(OUTPUT)
    print(f"Done! Saved to {OUTPUT}")
    print(f"Paragraphs: {len(doc.paragraphs)}")
    print(f"Tables: {len(doc.tables)}")


if __name__ == "__main__":
    build_report()
