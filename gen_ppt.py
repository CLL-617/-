# -*- coding: utf-8 -*-
"""生成校园二手图书智能定价与交易匹配系统 — 答辩 PPT"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

OUTPUT = "C:/Users/lenovo/Desktop/1/系统答辩PPT.pptx"

# 颜色方案
BLUE_DARK = RGBColor(0x1D, 0x4E, 0xD8)    # 深蓝
BLUE_MID = RGBColor(0x25, 0x63, 0xEB)     # 中蓝
BLUE_LIGHT = RGBColor(0xDB, 0xEA, 0xFE)   # 浅蓝背景
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x17, 0x20, 0x33)
GRAY = RGBColor(0x64, 0x74, 0x8B)
GREEN = RGBColor(0x05, 0x96, 0x69)
ORANGE = RGBColor(0xEA, 0x58, 0x0C)


def set_slide_bg(slide, color):
    """设置幻灯片背景色。"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape_with_text(slide, left, top, width, height, text, font_size=18,
                         font_color=BLACK, bold=False, alignment=PP_ALIGN.LEFT,
                         fill_color=None, font_name="微软雅黑"):
    """添加带文字的矩形形状。"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.line.fill.background()
    if fill_color:
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    else:
        shape.fill.background()

    tf = shape.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    p = tf.paragraphs[0]
    p.alignment = alignment
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = font_color
    run.font.bold = bold
    run.font.name = font_name
    return shape


def add_text_box(slide, left, top, width, height, lines, default_size=16,
                  default_color=BLACK, line_spacing=1.5):
    """添加多行文本框。lines 是 (text, size, color, bold) 元组列表或字符串列表。"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, line in enumerate(lines):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        if isinstance(line, str):
            text, size, color, bold = line, default_size, default_color, False
        else:
            text = line[0]
            size = line[1] if len(line) > 1 else default_size
            color = line[2] if len(line) > 2 else default_color
            bold = line[3] if len(line) > 3 else False

        p.space_after = Pt(4)
        run = p.add_run()
        run.text = text
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.font.bold = bold
        run.font.name = "微软雅黑"

    return txBox


def add_bullet_list(slide, left, top, width, height, items, title=None,
                     item_size=14, title_size=18):
    """添加带标题的项目符号列表。"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    if title:
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = title
        run.font.size = Pt(title_size)
        run.font.color.rgb = BLUE_DARK
        run.font.bold = True
        run.font.name = "微软雅黑"
        p.space_after = Pt(8)

    for i, item in enumerate(items):
        if isinstance(item, tuple):
            text, color = item
        else:
            text, color = item, BLACK

        p = tf.add_paragraph() if (title or i > 0) else tf.paragraphs[0]
        p.space_after = Pt(4)
        p.level = 0
        run = p.add_run()
        run.text = f"  {text}"
        run.font.size = Pt(item_size)
        run.font.color.rgb = color
        run.font.name = "微软雅黑"

    return txBox


def add_page_number(slide, num, total):
    """添加页码。"""
    txBox = slide.shapes.add_textbox(Inches(8.8), Inches(7.0), Inches(1), Inches(0.3))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.RIGHT
    run = p.add_run()
    run.text = f"{num}/{total}"
    run.font.size = Pt(10)
    run.font.color.rgb = GRAY
    run.font.name = "微软雅黑"


def add_section_header(slide, left, top, width, text):
    """添加章节标题条。"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = BLUE_DARK
    shape.line.fill.background()
    tf = shape.text_frame
    tf.margin_left = Inches(0.2)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.size = Pt(20)
    run.font.color.rgb = WHITE
    run.font.bold = True
    run.font.name = "微软雅黑"
    return shape


def add_card(slide, left, top, width, height, title, content_lines,
              title_color=BLUE_DARK, bg_color=RGBColor(0xF8, 0xFA, 0xFC)):
    """添加卡片样式的内容块。"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg_color
    shape.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    shape.line.width = Pt(1)
    shape.shadow.inherit = False

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.1)

    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(14)
    run.font.color.rgb = title_color
    run.font.bold = True
    run.font.name = "微软雅黑"
    p.space_after = Pt(6)

    for line in content_lines:
        p = tf.add_paragraph()
        run = p.add_run()
        run.text = line
        run.font.size = Pt(11)
        run.font.color.rgb = BLACK
        run.font.name = "微软雅黑"
        p.space_after = Pt(2)

    return shape


def build_ppt():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    TOTAL_SLIDES = 16

    # ============================================================
    # Slide 1: 封面
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    set_slide_bg(slide, WHITE)

    # 顶部蓝色条
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE_DARK
    bar.line.fill.background()

    # 标题
    add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1), [
        ("《智能应用软件开发》课程", 22, GRAY, False),
    ], line_spacing=1.2)

    add_text_box(slide, Inches(1), Inches(2.2), Inches(11), Inches(1.2), [
        ("校园二手图书智能定价与交易匹配系统", 40, BLUE_DARK, True),
    ])

    add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.8), [
        ("基于 Streamlit + RandomForest + 四维加权匹配", 20, GRAY, False),
    ])

    # 成员信息卡片
    info_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                         Inches(1), Inches(4.8), Inches(5.5), Inches(1.8))
    info_card.fill.solid()
    info_card.fill.fore_color.rgb = BLUE_LIGHT
    info_card.line.fill.background()

    add_text_box(slide, Inches(1.3), Inches(4.95), Inches(5), Inches(1.5), [
        ("小组成员", 16, BLUE_DARK, True),
        ("前端工程师 · 李靖（用户界面与交互设计）", 13, BLACK, False),
        ("后端工程师 · 陈磊磊（服务端逻辑与数据存储）", 13, BLACK, False),
        ("数据工程师 · 范传勋（数据处理与特征工程）", 13, BLACK, False),
        ("算法工程师 · 王晶晶、夏俊才（匹配推荐 + 智能定价）", 13, BLACK, False),
    ])

    add_text_box(slide, Inches(7), Inches(5.3), Inches(4), Inches(0.5), [
        ("2026 年 5 月", 16, GRAY, False),
    ])

    add_page_number(slide, 1, TOTAL_SLIDES)

    # ============================================================
    # Slide 2: 目录
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(3), "目 录")

    toc_items = [
        ("01", "系统设计", "整体架构 · 数据库设计 · 接口设计"),
        ("02", "核心算法", "智能定价 · 四维匹配 · 校区邻接模型"),
        ("03", "实现过程", "数据导入 · 前端页面 · 安全实现"),
        ("04", "创新性", "三级价格 · 双向推荐 · 模型降级 · 数据闭环"),
    ]

    for i, (num, title, desc) in enumerate(toc_items):
        y = Inches(1.5 + i * 1.4)

        # 编号圆圈
        circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1), y, Inches(0.7), Inches(0.7))
        circle.fill.solid()
        circle.fill.fore_color.rgb = BLUE_DARK
        circle.line.fill.background()
        tf = circle.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = num
        run.font.size = Pt(20)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

        add_text_box(slide, Inches(2), y + Inches(0.05), Inches(3), Inches(0.4), [
            (title, 22, BLUE_DARK, True),
        ])
        add_text_box(slide, Inches(2), y + Inches(0.45), Inches(8), Inches(0.3), [
            (desc, 14, GRAY, False),
        ])

    add_page_number(slide, 2, TOTAL_SLIDES)

    # ============================================================
    # Slide 3: 系统设计 — 整体架构
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "一、系统设计 — 整体架构")

    layers = [
        ("展示层", "Streamlit 组件 + 自定义 CSS 主题 + Plotly 可视化", BLUE_DARK),
        ("业务层", "9 个功能页面：看板 / 发布 / 浏览 / 求购 / 匹配 / 消息 / 评分 / 个人资料", BLUE_MID),
        ("算法层", "RandomForest 智能定价模型 + 四维加权匹配推荐算法", GREEN),
        ("数据层", "SQLite 数据库（8 张表）+ CSV 数据导入管线", ORANGE),
    ]

    for i, (name, desc, color) in enumerate(layers):
        y = Inches(1.5 + i * 1.3)

        # 层名称
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                         Inches(0.8), y, Inches(1.8), Inches(0.9))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        tf = shape.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = name
        run.font.size = Pt(18)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

        # 箭头连接线
        arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                        Inches(2.8), y + Inches(0.25), Inches(0.5), Inches(0.4))
        arrow.fill.solid()
        arrow.fill.fore_color.rgb = color
        arrow.line.fill.background()

        # 描述
        add_text_box(slide, Inches(3.5), y + Inches(0.15), Inches(9), Inches(0.6), [
            (desc, 15, BLACK, False),
        ])

    # 优势卡片
    add_card(slide, Inches(0.8), Inches(6.0), Inches(11.5), Inches(1), "架构优势", [
        "开发效率高 · 部署简单 · 算法与业务天然集成 · 一个 Python 文件完成从数据输入到可视化输出的完整链路"
    ])

    add_page_number(slide, 3, TOTAL_SLIDES)

    # ============================================================
    # Slide 4: 系统设计 — 数据库设计
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "一、系统设计 — 数据库设计")

    tables = [
        ("users", "学号 · 昵称 · 学院 · PBKDF2密码哈希 · 信用分"),
        ("items", "原价 · 期望价 · 建议价（三级价格体系）"),
        ("purchase_intents", "预算范围 · 品类 · 新旧期望 · 校区偏好"),
        ("transactions", "关联买卖双方 · 成交价 · 自动标记已售"),
        ("messages", "支持物品关联和意向关联两种消息类型"),
        ("ratings", "按 ISBN 维度评分 · 支持多用户评分"),
        ("search_logs", "搜索关键词记录 · 热门词统计"),
        ("pricing_history", "22 维数码产品特征 · 价格区间标注"),
    ]

    # 左侧 4 表
    for i, (name, desc) in enumerate(tables[:4]):
        y = Inches(1.5 + i * 1.15)
        add_card(slide, Inches(0.5), y, Inches(5.8), Inches(0.9), name, [desc])

    # 右侧 4 表
    for i, (name, desc) in enumerate(tables[4:]):
        y = Inches(1.5 + i * 1.15)
        add_card(slide, Inches(6.8), y, Inches(5.8), Inches(0.9), name, [desc])

    # 三级价格说明
    add_card(slide, Inches(0.5), Inches(6.0), Inches(12.1), Inches(1),
             "三级价格体系（items 表核心设计）", [
                 "original_price（原价） → expected_price（卖家期望价） → suggested_price（系统建议价）",
                 "展示时：COALESCE(expected_price, suggested_price, original_price) 自动选择最优价格"
             ])

    add_page_number(slide, 4, TOTAL_SLIDES)

    # ============================================================
    # Slide 5: 系统设计 — 接口设计
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "一、系统设计 — 接口设计")

    modules = [
        ("database.py", "~30 个 CRUD 函数", "用户 · 物品 · 意向 · 交易 · 消息 · 统计"),
        ("matching.py", "3 个核心函数", "单对单评分 · 为意向推荐物品 · 为物品推荐意向"),
        ("models.py", "预测 + 训练接口", "模型热加载 · 自动降级 · 训练与评估"),
        ("utils.py", "工具函数集", "密码哈希 · 数据验证 · 格式化 · 校区匹配"),
    ]

    for i, (file, func_count, desc) in enumerate(modules):
        x = Inches(0.5 + i * 3.1)
        add_card(slide, x, Inches(1.5), Inches(2.8), Inches(2.2), file, [
            func_count, "", desc
        ])

    # 验证规则
    add_card(slide, Inches(0.5), Inches(4.2), Inches(12.1), Inches(2.8),
             "参数校验规则（validate_item_payload）", [
                 "✓ 名称非空且 ≤ 80 字符",
                 "✓ 描述非空且 ≤ 500 字符",
                 "✓ 原价 > 0",
                 "✓ 期望价 > 0 且 ≤ 2 × 原价",
                 "✓ 新旧程度在 1-10 范围内",
                 "",
                 "校验失败 → 返回错误列表 → 前端逐条展示 → 不写入数据库"
             ])

    add_page_number(slide, 5, TOTAL_SLIDES)

    # ============================================================
    # Slide 6: 核心算法 — 智能定价
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "二、核心算法 — 智能定价")

    add_text_box(slide, Inches(0.5), Inches(1.3), Inches(6), Inches(0.5), [
        ("RandomForestRegressor 随机森林回归", 20, BLUE_DARK, True),
    ])

    # 特征工程
    add_card(slide, Inches(0.5), Inches(2.0), Inches(5.8), Inches(3.5),
             "特征工程（6 维输入）", [
                 "category     — 类别（OneHot 编码）",
                 "original_price — 原价",
                 "condition_score — 新旧程度 1-10",
                 "days_since_posted — 发布天数（时间衰减）",
                 "category_avg_price — 品类历史均价",
                 "year_of_publication — 出版年份",
                 "",
                 "Pipeline: ColumnTransformer + RF(160棵树)"
             ])

    # 模型表现
    add_card(slide, Inches(6.8), Inches(2.0), Inches(5.8), Inches(1.5),
             "模型表现", [
                 "MAE = 1.98 元（平均偏差不到 2 元）",
                 "R² = 0.855（解释 85.5% 的价格方差）",
                 "训练样本：821 条成交数据",
             ], title_color=GREEN)

    # 降级策略
    add_card(slide, Inches(6.8), Inches(3.8), Inches(5.8), Inches(1.7),
             "降级策略（模型不可用时）", [
                 "建议价 = 原价 × (0.18 + 新旧程度/12)",
                 "与品类均价按 65:35 混合",
                 "最终 clamp 到 [1.0, 原价×1.2]",
                 "确保系统始终能给出合理建议价",
             ], title_color=ORANGE)

    add_page_number(slide, 6, TOTAL_SLIDES)

    # ============================================================
    # Slide 7: 核心算法 — 四维匹配
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "二、核心算法 — 四维加权匹配")

    add_text_box(slide, Inches(0.5), Inches(1.3), Inches(12), Inches(0.5), [
        ("总分 = 品类得分×30% + 价格得分×30% + 新旧匹配×20% + 校区匹配×20%", 18, BLUE_DARK, True),
    ])

    dims = [
        ("品类得分", "30%", "完全匹配 100 分\n否则 0 分", "硬匹配，买家明确指定品类"),
        ("价格得分", "30%", "区间内 100 分\n超出线性衰减", "预算 50-100，卖 120 → 80 分"),
        ("新旧匹配", "20%", "1 - |差值|/9\n× 100", "期望 8 成新，物品 7 成新 → 89 分"),
        ("校区匹配", "20%", "同校区 100\n相邻 70 · 远距 40", "邻接图建模五校区地理关系"),
    ]

    for i, (name, weight, formula, example) in enumerate(dims):
        x = Inches(0.5 + i * 3.1)

        # 维度名称
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                         x, Inches(2.2), Inches(2.8), Inches(0.6))
        shape.fill.solid()
        shape.fill.fore_color.rgb = BLUE_DARK
        shape.line.fill.background()
        tf = shape.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = f"{name}（{weight}）"
        run.font.size = Pt(15)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

        add_card(slide, x, Inches(3.0), Inches(2.8), Inches(1.5), "计算公式", formula.split("\n"))
        add_card(slide, x, Inches(4.7), Inches(2.8), Inches(1.0), "示例", [example])

    # 双向推荐
    add_card(slide, Inches(0.5), Inches(6.0), Inches(12.1), Inches(1),
             "双向推荐机制", [
                 "为我的求购推荐物品（遍历所有活跃物品） ← → 为我的物品推荐买家（遍历所有活跃意向）",
                 "复用同一评分函数 · 自动排除卖家=买家的无效匹配 · 返回 Top 20 推荐结果"
             ])

    add_page_number(slide, 7, TOTAL_SLIDES)

    # ============================================================
    # Slide 8: 核心算法 — 校区邻接模型
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "二、核心算法 — 校区邻接模型")

    add_text_box(slide, Inches(0.5), Inches(1.3), Inches(12), Inches(0.5), [
        ('不是简单的"同/不同"二元判断，而是建模校区间的实际距离关系', 16, GRAY, False),
    ])

    # 邻接图可视化
    campuses = [
        ("主校区", Inches(5.5), Inches(2.5)),
        ("东校区", Inches(3.0), Inches(3.8)),
        ("西校区", Inches(8.0), Inches(3.8)),
        ("南校区", Inches(1.5), Inches(5.2)),
        ("北校区", Inches(9.5), Inches(5.2)),
    ]

    # 画连接线
    connections = [
        ("主校区", "东校区"), ("主校区", "西校区"),
        ("东校区", "南校区"), ("西校区", "北校区"),
    ]

    campus_pos = {name: (x, y) for name, x, y in campuses}

    for c1, c2 in connections:
        x1, y1 = campus_pos[c1]
        x2, y2 = campus_pos[c2]
        # 使用简单的线条形状
        connector = slide.shapes.add_connector(
            1,  # straight connector
            x1 + Inches(0.6), y1 + Inches(0.3),
            x2 + Inches(0.6), y2 + Inches(0.3)
        )
        connector.line.color.rgb = BLUE_MID
        connector.line.width = Pt(2)

    # 画校区节点
    for name, x, y in campuses:
        color = BLUE_DARK if name == "主校区" else BLUE_MID
        shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, x, y, Inches(1.2), Inches(0.6))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        tf = shape.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = name
        run.font.size = Pt(13)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

    # 评分规则
    add_card(slide, Inches(0.5), Inches(6.0), Inches(4), Inches(1), "评分规则", [
        "同校区 → 1.0 分（100 分）",
        "相邻校区 → 0.7 分（70 分）",
        "远距校区 → 0.4 分（40 分）",
    ])

    add_card(slide, Inches(5.0), Inches(6.0), Inches(7.5), Inches(1), "设计意义", [
        "相邻校区骑车 5 分钟，交易成本低 → 高分",
        "远距校区需要跨校区，交易意愿低 → 低分",
        "比二元判断更符合实际场景"
    ])

    add_page_number(slide, 8, TOTAL_SLIDES)

    # ============================================================
    # Slide 9: 实现过程 — 数据导入
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "三、实现过程 — 数据导入管线")

    add_card(slide, Inches(0.5), Inches(1.5), Inches(5.8), Inches(4.5),
             "主路径：真实数据导入", [
                 "5 个数据源：",
                 "  • Books.csv — Book-Crossing 书籍数据",
                 "  • Users.csv — 用户信息（年龄、位置）",
                 "  • Ratings.csv — 评分数据",
                 "  • OnlineRetail.csv — UCI 在线零售数据",
                 "  • train.csv — 移动设备价格数据",
                 "",
                 "难点：",
                 "  • 编码不同（utf-8 / latin-1 / gbk）",
                 "  • 分隔符不同（逗号 / 分号）",
                 "  • 字段名不统一",
                 "",
                 "解决方案：自适应 CSV 读取器",
                 "依次尝试多种编码和分隔符组合",
             ])

    add_card(slide, Inches(6.8), Inches(1.5), Inches(5.8), Inches(2.0),
             "备选路径：模拟数据生成", [
                 "120 个用户（学号 2026000001 起）",
                 "1100 件物品（4 类别随机生成）",
                 "80 条求购意向",
                 "300 条搜索日志",
                 "62% 物品标记为已售（含成交记录）",
             ], title_color=ORANGE)

    add_card(slide, Inches(6.8), Inches(3.8), Inches(5.8), Inches(2.2),
             "触发机制", [
                 "首次启动 → 检测数据库是否为空",
                 "  ↓",
                 "优先尝试真实数据导入",
                 "  ↓ 失败时",
                 "自动回退到模拟数据生成",
                 "",
                 "全程对用户透明，无需手动干预",
             ], title_color=GREEN)

    add_page_number(slide, 9, TOTAL_SLIDES)

    # ============================================================
    # Slide 10: 实现过程 — 前端页面
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "三、实现过程 — 前端页面")

    pages = [
        ("实况看板", "5 个指标卡片 + 4 个 Plotly 图表\n发布趋势 · 类别占比 · 价格分布 · 热搜词"),
        ("发布物品", "表单输入 → 定价模型 → 建议价 → 入库\n一气呵成的发布体验"),
        ("浏览物品", "关键词 + 类别 + 校区 + 价格区间筛选\n6 种排序方式 · 浏览量统计"),
        ("智能匹配", "两个 Tab：为意向找物品 / 为物品找意向\n展示匹配得分和各维度明细"),
        ("消息中心", "买卖双方站内意向联系\n关联物品和求购意向"),
        ("评分记录", "按 ISBN 维度评分\n平均分展示 · 评分统计"),
    ]

    for i, (name, desc) in enumerate(pages):
        col = i % 3
        row = i // 3
        x = Inches(0.5 + col * 4.1)
        y = Inches(1.5 + row * 2.8)
        add_card(slide, x, y, Inches(3.8), Inches(2.3), name, desc.split("\n"))

    add_page_number(slide, 10, TOTAL_SLIDES)

    # ============================================================
    # Slide 11: 实现过程 — 安全实现
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "三、实现过程 — 安全实现")

    add_card(slide, Inches(0.5), Inches(1.5), Inches(5.8), Inches(3.5),
             "密码安全：PBKDF2-HMAC-SHA256", [
                 "16 字节随机盐（hex 编码）",
                 "120,000 次迭代（OWASP 推荐值）",
                 "时序安全比较（hmac.compare_digest）",
                 "防止时序攻击和暴力破解",
                 "",
                 "存储格式：{salt}${digest}",
                 "",
                 "示例：",
                 "a1b2c3...f0$5d6e7f8a9b0c1d2e3f..."
             ])

    add_card(slide, Inches(6.8), Inches(1.5), Inches(5.8), Inches(2.5),
             "输入验证", [
                 "学号格式：纯数字，6-12 位",
                 "文本长度：名称≤80，描述≤500",
                 "价格范围：> 0，≤ 1,000,000",
                 "期望价约束：≤ 2 × 原价",
                 "新旧程度：1-10 整数",
                 "",
                 "校验失败不写入数据库",
             ])

    add_card(slide, Inches(6.8), Inches(4.3), Inches(5.8), Inches(2.0),
             "数据库安全", [
                 "上下文管理器确保连接释放",
                 "事务机制：成功时提交，失败时回滚",
                 "SQLite 文件权限控制",
                 "避免将 .db 文件提交到公开仓库",
             ])

    add_page_number(slide, 11, TOTAL_SLIDES)

    # ============================================================
    # Slide 12: 创新性 — 三级价格体系
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(5), "四、创新性 — 三级价格体系")

    add_text_box(slide, Inches(0.5), Inches(1.3), Inches(12), Inches(0.5), [
        ('传统平台只有"卖家定价"一种方式，本系统创新性地设计了三级价格体系', 16, GRAY, False),
    ])

    # 三级价格流程
    levels = [
        ("原价", "卖家填写\noriginal_price", GRAY),
        ("期望价", "卖家可选填写\nexpected_price", BLUE_MID),
        ("建议价", "系统自动生成\nsuggested_price", GREEN),
    ]

    for i, (name, desc, color) in enumerate(levels):
        x = Inches(1.0 + i * 4.0)

        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                         x, Inches(2.2), Inches(2.5), Inches(1.2))
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        tf = shape.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = name
        run.font.size = Pt(22)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

        if i < 2:
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW,
                                            x + Inches(2.6), Inches(2.5), Inches(0.8), Inches(0.5))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = BLUE_LIGHT
            arrow.line.fill.background()

        add_text_box(slide, x, Inches(3.6), Inches(2.5), Inches(0.8), [
            (desc, 13, BLACK, False),
        ])

    add_card(slide, Inches(0.5), Inches(4.8), Inches(5.8), Inches(2.2),
             "展示逻辑", [
                 "COALESCE 函数自动选择最优价格：",
                 "",
                 "优先级：期望价 > 建议价 > 原价",
                 "",
                 "既尊重卖家定价自由，",
                 "又通过算法提供数据驱动的参考",
             ])

    add_card(slide, Inches(6.8), Inches(4.8), Inches(5.8), Inches(2.2),
             "实际效果", [
                 '减少"漫天要价"的情况',
                 "卖家有参考依据定价",
                 "买家能看到更合理的价格",
                 "",
                 "定价模型 MAE = 1.98 元",
                 "建议价与实际成交价偏差极小",
             ], title_color=GREEN)

    add_page_number(slide, 12, TOTAL_SLIDES)

    # ============================================================
    # Slide 13: 创新性 — 双向推荐 + 语义匹配
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(6), "四、创新性 — 语义级双向推荐")

    add_card(slide, Inches(0.5), Inches(1.5), Inches(5.8), Inches(3.0),
             "vs 传统关键词搜索", [
                 "传统方式：",
                 "  用户输入关键词 → 模糊匹配文字 → 结果列表",
                 "",
                 "本系统：",
                 "  四维量化匹配 → 加权评分 → 排序推荐",
                 "",
                 '不是匹配文字，而是匹配"需求"',
                 "品类 · 价格区间 · 新旧程度 · 校区距离",
             ])

    add_card(slide, Inches(6.8), Inches(1.5), Inches(5.8), Inches(3.0),
             "双向推荐机制", [
                 "方向一：为我的求购推荐物品",
                 "  遍历所有活跃物品 → 评分 → Top 20",
                 "",
                 "方向二：为我的物品推荐买家",
                 "  遍历所有活跃意向 → 评分 → Top 20",
                 "",
                 "复用同一评分函数",
                 "自动排除卖家=买家的无效匹配",
             ], title_color=BLUE_DARK)

    add_card(slide, Inches(0.5), Inches(4.8), Inches(12.1), Inches(2.2),
             "权重可调，持续优化", [
                 "当前权重：品类 30% + 价格 30% + 新旧 20% + 校区 20%",
                 "",
                 "未来可以根据用户反馈动态调整权重：",
                 "  • 如果用户更关注价格 → 提高价格权重",
                 "  • 如果用户更关注新旧 → 提高新旧权重",
                 "  • 通过 A/B 测试找到最优权重组合",
             ])

    add_page_number(slide, 13, TOTAL_SLIDES)

    # ============================================================
    # Slide 14: 创新性 — 模型降级 + 数据闭环
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(6), "四、创新性 — 模型降级与数据闭环")

    # 双层降级
    add_card(slide, Inches(0.5), Inches(1.5), Inches(5.8), Inches(2.5),
             "双层降级策略", [
                 "数据层降级：",
                 "  真实数据（5 个 CSV） → 模拟数据（自动生成）",
                 "",
                 "模型层降级：",
                 "  RandomForest 预测 → 规则定价",
                 "",
                 "确保系统在任何阶段都能给出合理建议价",
             ])

    # 数据闭环
    add_card(slide, Inches(6.8), Inches(1.5), Inches(5.8), Inches(2.5),
             "全链路数据闭环", [
                 "用户搜索 → 记录搜索日志 → 热门词看板",
                 "用户发布 → 定价建议 → 成交记录 → 反哺模型",
                 "用户求购 → 匹配推荐 → 站内消息 → 达成交易",
                 "",
                 "每一步产生数据，数据又优化系统",
                 "数据飞轮效应：运行越久越智能",
             ], title_color=GREEN)

    add_card(slide, Inches(0.5), Inches(4.3), Inches(12.1), Inches(2.8),
             "数据飞轮示意", [
                 "  搜索数据 ──→ 热门推荐 ──→ 更多曝光 ──→ 更多成交",
                 "     ↑                                                    ↓",
                 "  模型优化 ←── 成交数据 ←── 交易撮合 ←── 匹配推荐",
                 "",
                 "  系统运行 → 积累数据 → 模型更准 → 建议更合理 → 用户信任度提升 → 更多使用",
             ])

    add_page_number(slide, 14, TOTAL_SLIDES)

    # ============================================================
    # Slide 15: 创新性 — 零前端代码
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    add_section_header(slide, Inches(0.5), Inches(0.4), Inches(6), "四、创新性 — 零前端代码的全栈实现")

    add_text_box(slide, Inches(0.5), Inches(1.3), Inches(12), Inches(0.5), [
        ("用纯 Python 实现包含 9 个页面、4 种图表、自定义主题的完整 Web 应用", 18, BLUE_DARK, True),
    ])

    add_card(slide, Inches(0.5), Inches(2.2), Inches(3.8), Inches(4.0),
             "传统前后端分离", [
                 "前端：HTML + CSS + JS",
                 "后端：Python / Java / Go",
                 "通信：REST API + JSON",
                 "部署：Nginx + Gunicorn",
                 "",
                 "需要 2-3 种语言",
                 "前后端联调成本高",
                 "部署配置复杂",
             ])

    add_card(slide, Inches(4.8), Inches(2.2), Inches(3.8), Inches(4.0),
             "本系统 Streamlit 架构", [
                 "前端：Streamlit 组件",
                 "后端：Python 函数",
                 "通信：直接函数调用",
                 "部署：streamlit run",
                 "",
                 "只需 Python 一种语言",
                 "算法直接展示结果",
                 "一行命令启动",
             ], title_color=GREEN)

    add_card(slide, Inches(9.1), Inches(2.2), Inches(3.8), Inches(4.0),
             "适用场景", [
                 "✓ 课程实训 / 毕业设计",
                 "✓ 快速原型验证",
                 "✓ 数据科学项目",
                 "✓ 内部工具",
                 "",
                 "✗ 高并发生产环境",
                 "✗ 复杂前端交互",
                 "✗ 移动端适配",
             ], title_color=ORANGE)

    add_page_number(slide, 15, TOTAL_SLIDES)

    # ============================================================
    # Slide 16: 总结
    # ============================================================
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, WHITE)

    # 顶部蓝色条
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = BLUE_DARK
    bar.line.fill.background()

    add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1), [
        ("总 结", 36, BLUE_DARK, True),
    ])

    summary = [
        ("系统设计", "四层架构（展示→业务→算法→数据） · 8 张数据表 · 三级价格体系 · ~30 个接口函数"),
        ("核心算法", "RandomForest 定价（MAE=1.98, R²=0.855） · 四维加权匹配 · 校区邻接模型"),
        ("实现过程", "双路数据导入 · 9 个功能页面 · PBKDF2 密码安全 · 自适应 CSV 读取"),
        ("创新性", "三级价格体系 · 语义级双向推荐 · 双层模型降级 · 全链路数据闭环 · 零前端代码"),
    ]

    for i, (title, desc) in enumerate(summary):
        y = Inches(2.8 + i * 1.0)

        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                         Inches(1), y, Inches(2), Inches(0.6))
        shape.fill.solid()
        shape.fill.fore_color.rgb = BLUE_DARK
        shape.line.fill.background()
        tf = shape.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = title
        run.font.size = Pt(16)
        run.font.color.rgb = WHITE
        run.font.bold = True
        run.font.name = "微软雅黑"

        add_text_box(slide, Inches(3.3), y + Inches(0.05), Inches(9), Inches(0.5), [
            (desc, 14, BLACK, False),
        ])

    add_text_box(slide, Inches(1), Inches(6.5), Inches(11), Inches(0.5), [
        ("感谢聆听！", 28, BLUE_DARK, True),
    ])

    add_page_number(slide, 16, TOTAL_SLIDES)

    # 保存
    prs.save(OUTPUT)
    print(f"Done! Saved to {OUTPUT}")
    print(f"Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    build_ppt()
