# -*- coding: utf-8 -*-
"""生成中科院二手市场系统介绍视频（约3分钟）。"""

from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageSequenceClip
import numpy as np
import os

W, H = 1920, 1080
FPS = 24
OUTPUT = r"E:\claude code\系统介绍视频.mp4"

# ====== 字体 ======
def get_font(size, bold=False):
    """获取中文字体。"""
    candidates = [
        "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue
    return ImageFont.load_default()

# ====== 颜色 ======
BG_DARK   = (15, 23, 42)     # 深蓝背景
BG_CARD   = (30, 41, 59)     # 卡片背景
PRIMARY   = (37, 99, 235)    # 主色蓝
ACCENT    = (99, 102, 241)   # 紫色
GREEN     = (34, 197, 94)
ORANGE    = (249, 115, 22)
WHITE     = (255, 255, 255)
GRAY      = (148, 163, 184)
LIGHT     = (226, 232, 240)

# ====== 绘图工具 ======
def new_slide(bg=BG_DARK):
    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)
    return img, draw

def draw_rounded_rect(draw, xy, fill, radius=20):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle(xy, radius=radius, fill=fill)

def draw_gradient_bar(img, x, y, w, h, color1, color2):
    """画渐变横条。"""
    draw = ImageDraw.Draw(img)
    for i in range(w):
        ratio = i / w
        r = int(color1[0] + (color2[0] - color1[0]) * ratio)
        g = int(color1[1] + (color2[1] - color1[1]) * ratio)
        b = int(color1[2] + (color2[2] - color1[2]) * ratio)
        draw.line([(x + i, y), (x + i, y + h)], fill=(r, g, b))

def draw_text_center(draw, y, text, font, fill=WHITE):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) // 2, y), text, font=font, fill=fill)

def draw_bullet(draw, x, y, text, font, fill=WHITE, bullet_color=PRIMARY, spacing=45):
    """画带圆点的列表项。"""
    draw.ellipse([x, y + 12, x + 12, y + 24], fill=bullet_color)
    draw.text((x + 22, y), text, font=font, fill=fill)
    return y + spacing

def draw_bar_chart(draw, x, y, data, labels, bar_w=60, max_h=200, color=PRIMARY):
    """画简单柱状图。"""
    max_val = max(data) if data else 1
    for i, (val, label) in enumerate(zip(data, labels)):
        h = int(val / max_val * max_h)
        bx = x + i * (bar_w + 20)
        by = y + max_h - h
        draw_rounded_rect(draw, [bx, by, bx + bar_w, y + max_h], fill=color, radius=6)
        font_s = get_font(16)
        draw.text((bx + 5, y + max_h + 8), label, font=font_s, fill=GRAY)
        draw.text((bx + 10, by - 22), str(val), font=font_s, fill=WHITE)

def draw_pie_chart(img, cx, cy, r, data, colors):
    """画饼图。"""
    draw = ImageDraw.Draw(img)
    total = sum(data)
    start = 0
    for val, color in zip(data, colors):
        extent = int(val / total * 360)
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], start, start + extent, fill=color)
        start += extent
    # 中心白圆（甜甜圈效果）
    draw.ellipse([cx - r//2, cy - r//2, cx + r//2, cy + r//2], fill=BG_DARK)

def draw_progress_bar(draw, x, y, w, h, ratio, color=GREEN, bg=BG_CARD):
    """画进度条。"""
    draw_rounded_rect(draw, [x, y, x + w, y + h], fill=bg, radius=h//2)
    if ratio > 0:
        draw_rounded_rect(draw, [x, y, x + int(w * ratio), y + h], fill=color, radius=h//2)

# ====== 幻灯片生成函数 ======

def slide_title():
    """封面标题。"""
    img, draw = new_slide()
    # 装饰线条
    draw_gradient_bar(img, 0, 0, W, 6, PRIMARY, ACCENT)
    draw_gradient_bar(img, 0, H - 6, W, 6, PRIMARY, ACCENT)
    # 左侧装饰条
    draw.rectangle([100, 300, 108, 700], fill=PRIMARY)

    draw_text_center(draw, 280, "《智能应用软件开发》课程", get_font(30), GRAY)
    draw_text_center(draw, 350, "基 于 Streamlit 的 实 训 作 品 开 发", get_font(48, True))
    draw_text_center(draw, 440, "校园二手图书智能定价与交易匹配系统", get_font(36, True), LIGHT)

    # 分隔线
    draw_gradient_bar(img, W//2 - 200, 520, 400, 3, PRIMARY, ACCENT)

    info_font = get_font(22)
    draw_text_center(draw, 560, "小组成员：李靖（前端） 陈磊磊（后端） 范传勋（数据） 王晶晶 夏俊才（算法）", info_font, GRAY)
    draw_text_center(draw, 610, "完成时间：2026 年 5 月", info_font, GRAY)

    # 底部技术栈标签
    tags = ["Python", "Streamlit", "SQLite", "scikit-learn", "Plotly"]
    tag_font = get_font(18)
    total_w = len(tags) * 140 + (len(tags) - 1) * 15
    sx = (W - total_w) // 2
    for tag in tags:
        draw_rounded_rect(draw, [sx, 720, sx + 125, 755], fill=BG_CARD, radius=15)
        bbox = draw.textbbox((0, 0), tag, font=tag_font)
        tw = bbox[2] - bbox[0]
        draw.text((sx + (125 - tw) // 2, 725), tag, font=tag_font, fill=PRIMARY)
        sx += 140

    return img


def slide_overview():
    """系统概述。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)

    draw_text_center(draw, 60, "系统概述", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 120, 200, 3, PRIMARY, ACCENT)

    # 左侧：痛点
    draw_rounded_rect(draw, [80, 180, 900, 480], fill=BG_CARD, radius=16)
    draw.text((110, 195), "传统校园二手交易痛点", font=get_font(24, True), fill=ORANGE)
    y = 240
    pain_points = [
        "信息不对称 — 买卖双方难以高效对接",
        "定价不合理 — 缺乏数据支撑，漫天要价",
        "匹配效率低 — 仅靠关键词搜索，遗漏多",
        "信任缺失   — 无信用体系，交易风险高",
    ]
    for pp in pain_points:
        y = draw_bullet(draw, 120, y, pp, get_font(20), GRAY, ORANGE, 50)

    # 右侧：方案
    draw_rounded_rect(draw, [1020, 180, 1840, 480], fill=BG_CARD, radius=16)
    draw.text((1050, 195), "我们的解决方案", font=get_font(24, True), fill=GREEN)
    y = 240
    solutions = [
        "智能定价 — RandomForest 模型自动建议价格",
        "精准匹配 — 四维加权评分推荐交易对象",
        "全链路覆盖 — 发布→搜索→匹配→消息→成交",
        "数据闭环 — 成交数据反哺模型，越用越准",
    ]
    for sol in solutions:
        y = draw_bullet(draw, 1060, y, sol, get_font(20), GRAY, GREEN, 50)

    # 底部：核心指标
    draw_rounded_rect(draw, [80, 540, 1840, 700], fill=BG_CARD, radius=16)
    metrics = [
        ("9", "功能页面"),
        ("8", "数据库表"),
        ("~40", "后端接口"),
        ("MAE 1.98", "定价误差(元)"),
        ("R² 0.855", "模型精度"),
    ]
    mx = 130
    for val, label in metrics:
        draw.text((mx, 560), val, font=get_font(36, True), fill=PRIMARY)
        draw.text((mx, 610), label, font=get_font(18), fill=GRAY)
        mx += 340

    return img


def slide_architecture():
    """系统架构图。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "系统架构", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    # 四层架构
    layers = [
        ("展示层", "Streamlit 组件 + CSS 主题 + Plotly 图表", PRIMARY),
        ("业务层", "看板 / 发布 / 浏览 / 求购 / 匹配 / 消息 / 评分 / 个人资料", ACCENT),
        ("算法层", "RandomForest 定价模型 + 四维加权匹配推荐", GREEN),
        ("数据层", "SQLite (8表) + CSV 数据导入管线 + 模拟数据生成", ORANGE),
    ]

    y = 160
    for name, desc, color in layers:
        draw_rounded_rect(draw, [200, y, 1720, y + 130], fill=BG_CARD, radius=14)
        # 左侧色条
        draw.rectangle([200, y, 215, y + 130], fill=color)
        draw.text((240, y + 15), name, font=get_font(30, True), fill=color)
        draw.text((240, y + 60), desc, font=get_font(22), fill=LIGHT)
        y += 165

    # 箭头连接
    for i in range(3):
        ay = 295 + i * 165
        draw.text((940, ay), "▼", font=get_font(28), fill=GRAY)

    # 右侧：技术栈标签
    draw_rounded_rect(draw, [1400, 160, 1720, 290], fill=BG_CARD, radius=12)
    draw.text((1420, 170), "技术栈", font=get_font(20, True), fill=LIGHT)
    techs = ["Python 3.11", "Streamlit 1.31", "scikit-learn", "SQLite", "Plotly"]
    ty = 200
    for t in techs:
        draw.text((1430, ty), f"• {t}", font=get_font(17), fill=GRAY)
        ty += 28

    return img


def slide_features():
    """核心功能展示。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "核心功能", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    features = [
        ("实况看板", "实时统计在售物品、用户数、\n成交趋势、价格分布", "📊"),
        ("智能定价", "RandomForest 模型自动\n生成建议价格", "💰"),
        ("求购意向", "设置预算、品类、新旧\n期望，系统自动匹配", "🔎"),
        ("智能匹配", "四维加权评分，\n双向推荐交易对象", "🤝"),
        ("物品搜索", "多维度筛选 + 6种排序\n方式，快速定位", "🛍️"),
        ("站内消息", "买卖双方意向联系，\n关联物品与求购", "💬"),
    ]

    for i, (title, desc, icon) in enumerate(features):
        col = i % 3
        row = i // 3
        x = 80 + col * 610
        y = 170 + row * 300

        draw_rounded_rect(draw, [x, y, x + 570, y + 260], fill=BG_CARD, radius=16)
        # 图标
        draw.text((x + 30, y + 25), icon, font=get_font(48), fill=WHITE)
        draw.text((x + 100, y + 35), title, font=get_font(28, True), fill=WHITE)
        # 描述
        for j, line in enumerate(desc.split("\n")):
            draw.text((x + 30, y + 100 + j * 32), line, font=get_font(20), fill=GRAY)

    return img


def slide_pricing():
    """定价算法详解。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "智能定价算法", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    # 左侧：特征
    draw_rounded_rect(draw, [60, 160, 920, 520], fill=BG_CARD, radius=16)
    draw.text((90, 175), "输入特征（6维）", font=get_font(24, True), fill=PRIMARY)
    features = [
        ("category", "类别（OneHot 编码）"),
        ("original_price", "原价"),
        ("condition_score", "新旧程度 1-10"),
        ("days_since_posted", "发布天数（时间衰减）"),
        ("category_avg_price", "品类历史均价"),
        ("year_of_publication", "出版年份"),
    ]
    y = 220
    for name, desc in features:
        draw_rounded_rect(draw, [90, y, 400, y + 36], fill=(37, 99, 235, 40), radius=8)
        draw.text((100, y + 4), name, font=get_font(17), fill=PRIMARY)
        draw.text((420, y + 4), desc, font=get_font(18), fill=LIGHT)
        y += 45

    # 右侧：模型参数
    draw_rounded_rect(draw, [960, 160, 1860, 520], fill=BG_CARD, radius=16)
    draw.text((990, 175), "RandomForest 参数", font=get_font(24, True), fill=GREEN)
    params = [
        "n_estimators = 160（160棵决策树）",
        "min_samples_leaf = 2",
        "train_test_split = 80/20",
        "Pipeline: ColumnTransformer + RF",
    ]
    y = 220
    for p in params:
        y = draw_bullet(draw, 1000, y, p, get_font(20), LIGHT, GREEN, 48)

    # 模型指标
    draw.text((990, 430), "模型表现", font=get_font(22, True), fill=GREEN)
    draw.text((990, 465), "MAE = 1.98 元    R² = 0.855    训练样本 = 821", font=get_font(20), fill=WHITE)

    # 底部：降级策略
    draw_rounded_rect(draw, [60, 570, 1860, 730], fill=BG_CARD, radius=16)
    draw.text((90, 585), "降级策略（模型不可用时）", font=get_font(22, True), fill=ORANGE)
    draw.text((90, 625), "建议价 = 原价 × (0.18 + 新旧程度/12)，与品类均价按 65:35 混合", font=get_font(20), fill=LIGHT)
    draw.text((90, 660), "结果范围：[1.0, 原价 × 1.2]，确保任何阶段都能给出合理建议价", font=get_font(20), fill=GRAY)

    # 流程箭头
    draw.text((900, 350), "→", font=get_font(40), fill=PRIMARY)
    draw.text((900, 400), "RF", font=get_font(20), fill=PRIMARY)

    return img


def slide_matching():
    """匹配算法详解。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "智能匹配算法", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    # 公式
    draw_rounded_rect(draw, [200, 150, 1720, 220], fill=BG_CARD, radius=12)
    draw_text_center(draw, 160, "总分 = 品类得分×30% + 价格得分×30% + 新旧匹配×20% + 校区匹配×20%", get_font(26, True), PRIMARY)

    # 四个维度卡片
    dims = [
        ("品类匹配 30%", "完全匹配=100\n否则=0", "硬匹配", PRIMARY),
        ("价格匹配 30%", "预算内=100\n超出线性衰减", "软匹配", ACCENT),
        ("新旧匹配 20%", "1-|差值|/9×100\n连续衰减", "软匹配", GREEN),
        ("校区匹配 20%", "同校区=100\n相邻=70 远距=40", "邻接图", ORANGE),
    ]

    for i, (title, desc, tag, color) in enumerate(dims):
        x = 80 + i * 470
        draw_rounded_rect(draw, [x, 270, x + 430, 480], fill=BG_CARD, radius=16)
        draw.rectangle([x, 270, x + 430, 280], fill=color)
        draw.text((x + 20, 295), title, font=get_font(22, True), fill=color)
        for j, line in enumerate(desc.split("\n")):
            draw.text((x + 20, 340 + j * 30), line, font=get_font(20), fill=LIGHT)
        # 标签
        draw_rounded_rect(draw, [x + 20, 430, x + 110, 460], fill=color, radius=10)
        draw.text((x + 30, 434), tag, font=get_font(16), fill=WHITE)

    # 校区邻接图
    draw_rounded_rect(draw, [60, 530, 960, 800], fill=BG_CARD, radius=16)
    draw.text((90, 545), "校区邻接图", font=get_font(24, True), fill=ORANGE)
    # 画节点
    nodes = {
        "主校区": (500, 620),
        "东校区": (300, 700),
        "西校区": (700, 700),
        "南校区": (200, 770),
        "北校区": (800, 770),
    }
    edges = [("主校区", "东校区"), ("主校区", "西校区"), ("东校区", "南校区"), ("西校区", "北校区")]
    for n1, n2 in edges:
        x1, y1 = nodes[n1]
        x2, y2 = nodes[n2]
        draw.line([(x1, y1), (x2, y2)], fill=GRAY, width=2)
    for name, (cx, cy) in nodes.items():
        draw.ellipse([cx-25, cy-25, cx+25, cy+25], fill=PRIMARY)
        bbox = draw.textbbox((0, 0), name, font=get_font(16))
        tw = bbox[2] - bbox[0]
        draw.text((cx - tw//2, cy - 10), name, font=get_font(16), fill=WHITE)

    # 双向推荐
    draw_rounded_rect(draw, [1020, 530, 1860, 800], fill=BG_CARD, radius=16)
    draw.text((1050, 545), "双向推荐机制", font=get_font(24, True), fill=GREEN)
    draw.text((1050, 590), "为求购推荐物品：遍历所有活跃物品", font=get_font(20), fill=LIGHT)
    draw.text((1050, 625), "→ 按加权总分降序排列 Top 20", font=get_font(20), fill=GRAY)
    draw.text((1050, 675), "为物品推荐买家：遍历所有活跃意向", font=get_font(20), fill=LIGHT)
    draw.text((1050, 710), "→ 排除卖家=买家的无效匹配", font=get_font(20), fill=GRAY)
    draw.text((1050, 750), "→ 复用同一评分函数，遍历方向不同", font=get_font(20), fill=GRAY)

    return img


def slide_data_pipeline():
    """数据管线与数据库。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "数据管线与数据库设计", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    # 数据导入流程
    draw_rounded_rect(draw, [60, 160, 1860, 400], fill=BG_CARD, radius=16)
    draw.text((90, 175), "双路数据导入", font=get_font(24, True), fill=PRIMARY)

    # 主路径
    steps1 = ["CSV 数据源", "自适应解析\n(多编码/分隔符)", "数据清洗\n& 特征工程", "写入 SQLite"]
    sx = 120
    for i, step in enumerate(steps1):
        draw_rounded_rect(draw, [sx, 230, sx + 220, 320], fill=PRIMARY, radius=10)
        for j, line in enumerate(step.split("\n")):
            bbox = draw.textbbox((0, 0), line, font=get_font(17))
            tw = bbox[2] - bbox[0]
            draw.text((sx + (220 - tw)//2, 245 + j * 25), line, font=get_font(17), fill=WHITE)
        if i < len(steps1) - 1:
            draw.text((sx + 230, 260), "→", font=get_font(28), fill=PRIMARY)
        sx += 280

    draw.text((120, 340), "主路径：5 个真实数据集（Book-Crossing / UCI OnlineRetail / 移动设备价格）", font=get_font(18), fill=GRAY)

    # 备选路径
    steps2 = ["模拟数据生成器", "120 用户\n1100 物品", "80 意向\n300 搜索", "写入 SQLite"]
    sx = 120
    for i, step in enumerate(steps2):
        draw_rounded_rect(draw, [sx, 230, sx + 220, 320], fill=BG_CARD, radius=10)
        # 覆盖为虚线效果（简化处理）
        draw.text((120 + 280 * 3 + 230, 260), "", font=get_font(28), fill=ORANGE)

    # 数据库表
    draw_rounded_rect(draw, [60, 440, 960, 780], fill=BG_CARD, radius=16)
    draw.text((90, 455), "SQLite 数据库（8 张表）", font=get_font(22, True), fill=GREEN)
    tables = [
        ("users", "用户信息（学号、密码哈希、信用分）"),
        ("items", "物品信息（三级价格体系）"),
        ("purchase_intents", "求购意向（预算、品类、校区）"),
        ("transactions", "成交记录（关联买卖双方）"),
        ("messages", "站内消息（关联物品/意向）"),
        ("ratings", "ISBN 评分"),
        ("search_logs", "搜索日志"),
        ("pricing_history", "定价历史（22 维特征）"),
    ]
    y = 495
    for tname, tdesc in tables:
        draw_rounded_rect(draw, [90, y, 220, y + 30], fill=GREEN, radius=6)
        draw.text((100, y + 3), tname, font=get_font(15), fill=WHITE)
        draw.text((240, y + 3), tdesc, font=get_font(17), fill=LIGHT)
        y += 34

    # 三级价格体系
    draw_rounded_rect(draw, [1020, 440, 1860, 780], fill=BG_CARD, radius=16)
    draw.text((1050, 455), "三级价格体系（创新点）", font=get_font(22, True), fill=ORANGE)

    prices = [
        ("original_price", "原价", "卖家购入价", PRIMARY),
        ("expected_price", "期望价", "卖家期望售价", ACCENT),
        ("suggested_price", "建议价", "系统智能定价", GREEN),
    ]
    y = 510
    for field, name, desc, color in prices:
        draw_rounded_rect(draw, [1050, y, 1830, y + 60], fill=BG_CARD, radius=10)
        draw.rectangle([1050, y, 1060, y + 60], fill=color)
        draw.text((1080, y + 5), f"{name}（{field}）", font=get_font(18, True), fill=color)
        draw.text((1080, y + 32), desc, font=get_font(16), fill=GRAY)
        if y < 630:
            draw.text((1430, y + 45), "▼", font=get_font(20), fill=GRAY)
        y += 80

    draw.text((1050, 750), "展示优先级：期望价 > 建议价 > 原价", font=get_font(18), fill=LIGHT)
    draw.text((1050, 720), "COALESCE(expected, suggested, original)", font=get_font(16), fill=GRAY)

    return img


def slide_ui_demo():
    """UI 界面展示。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "系统界面展示", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    # 模拟看板界面
    draw_rounded_rect(draw, [60, 150, 940, 540], fill=(248, 250, 252), radius=12)
    # 侧边栏
    draw.rectangle([60, 150, 220, 540], fill=(240, 244, 255))
    draw.text((75, 165), "🏫 中科院二手市场", font=get_font(13, True), fill=BG_DARK)
    draw.text((75, 195), "当前用户：张三", font=get_font(12), fill=GRAY)
    nav_items = ["📊 实况看板", "📮 发布物品", "🛍️ 浏览物品", "🔎 求购意向", "🤝 智能匹配", "💬 消息中心"]
    ny = 230
    for item in nav_items:
        if "看板" in item:
            draw.rectangle([65, ny - 3, 215, ny + 20], fill=PRIMARY)
        draw.text((75, ny), item, font=get_font(12), fill=BG_DARK if "看板" not in item else WHITE)
        ny += 28

    # 主区域：指标卡片
    draw.text((240, 160), "📊 实况看板", font=get_font(20, True), fill=BG_DARK)
    metrics = [("在售物品", "386"), ("总用户", "120"), ("总评分", "1,247"), ("物品总数", "2,106"), ("本月成交", "52")]
    mx = 240
    for label, val in metrics:
        draw_rounded_rect(draw, [mx, 195, mx + 125, 250], fill=WHITE, radius=8)
        draw.text((mx + 10, 200), label, font=get_font(11), fill=GRAY)
        draw.text((mx + 10, 220), val, font=get_font(18, True), fill=BG_DARK)
        mx += 135

    # 图表区域（简化）
    draw_rounded_rect(draw, [240, 270, 580, 420], fill=WHITE, radius=8)
    draw.text((250, 275), "近7天发布趋势", font=get_font(13, True), fill=BG_DARK)
    points = [(270, 400), (310, 380), (350, 390), (390, 350), (430, 360), (470, 340), (510, 330)]
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill=PRIMARY, width=2)
    for px, py in points:
        draw.ellipse([px-3, py-3, px+3, py+3], fill=PRIMARY)

    # 饼图
    draw_rounded_rect(draw, [600, 270, 920, 420], fill=WHITE, radius=8)
    draw.text((610, 275), "类别占比", font=get_font(13, True), fill=BG_DARK)
    draw_pie_chart(img, 760, 360, 50, [45, 25, 20, 10], [PRIMARY, ACCENT, GREEN, ORANGE])

    # 模拟物品卡片
    draw_rounded_rect(draw, [60, 570, 940, 800], fill=(248, 250, 252), radius=12)
    draw.text((80, 580), "🛍️ 浏览在售物品", font=get_font(18, True), fill=BG_DARK)
    # 搜索栏
    draw_rounded_rect(draw, [80, 615, 920, 645], fill=WHITE, radius=8)
    draw.text((90, 620), "🔍 搜索关键词... | 类别：全部 | 校区：全部 | 排序：最新发布", font=get_font(13), fill=GRAY)

    # 物品卡片
    cards = [
        ("高等数学（第七版）· 书籍", "¥25.00", "同济大学 | 主校区 | 新旧 7/10"),
        ("MacBook Air M1 · 数码", "¥4,500", "Apple | 东校区 | 新旧 9/10"),
        ("台灯护眼灯 · 生活", "¥45.00", "LED | 西校区 | 新旧 6/10"),
    ]
    cy = 660
    for title, price, meta in cards:
        draw_rounded_rect(draw, [80, cy, 920, cy + 40], fill=WHITE, radius=6)
        draw.text((90, cy + 5), title, font=get_font(14, True), fill=BG_DARK)
        draw.text((650, cy + 5), price, font=get_font(16, True), fill=PRIMARY)
        draw.text((90, cy + 23), meta, font=get_font(12), fill=GRAY)
        cy += 48

    # 右侧：匹配界面
    draw_rounded_rect(draw, [1000, 150, 1860, 800], fill=(248, 250, 252), radius=12)
    draw.text((1020, 160), "🤝 智能匹配推荐", font=get_font(20, True), fill=BG_DARK)

    # Tab
    draw_rounded_rect(draw, [1020, 195, 1350, 225], fill=PRIMARY, radius=8)
    draw.text((1050, 199), "为我的求购推荐物品", font=get_font(14), fill=WHITE)
    draw_rounded_rect(draw, [1370, 195, 1650, 225], fill=WHITE, radius=8)
    draw.text((1400, 199), "为我的物品推荐买家", font=get_font(14), fill=BG_DARK)

    # 匹配结果
    matches = [
        ("高等数学同济版 · 匹配 92 分", "¥25 | 新旧 7/10 | 主校区",
         "品类 100 | 价格 85 | 新旧 92 | 校区 100"),
        ("线性代数 · 匹配 78 分", "¥18 | 新旧 6/10 | 东校区",
         "品类 100 | 价格 70 | 新旧 78 | 校区 70"),
        ("概率论 · 匹配 71 分", "¥30 | 新旧 8/10 | 西校区",
         "品类 100 | 价格 65 | 新旧 89 | 校区 40"),
    ]
    my = 250
    for title, info, scores in matches:
        draw_rounded_rect(draw, [1020, my, 1830, my + 100], fill=WHITE, radius=10)
        draw.text((1035, my + 8), title, font=get_font(16, True), fill=BG_DARK)
        draw.text((1035, my + 32), info, font=get_font(14), fill=GRAY)
        draw.text((1035, my + 55), scores, font=get_font(13), fill=PRIMARY)
        # 匹配度条
        score_val = int(title.split("匹配 ")[1].split(" ")[0]) / 100
        draw_progress_bar(draw, 1035, my + 78, 300, 8, score_val, GREEN)
        draw.text((1345, my + 72), f"{int(score_val*100)}%", font=get_font(13), fill=GREEN)
        # 联系按钮
        draw_rounded_rect(draw, [1700, my + 30, 1810, my + 60], fill=PRIMARY, radius=8)
        draw.text((1710, my + 35), "联系卖家", font=get_font(13), fill=WHITE)
        my += 115

    return img


def slide_innovation():
    """创新性总结。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 5, PRIMARY, ACCENT)
    draw_text_center(draw, 50, "创新亮点", get_font(42, True))
    draw_gradient_bar(img, W//2 - 100, 108, 200, 3, PRIMARY, ACCENT)

    innovations = [
        ("三级价格体系", "原价→期望价→建议价，既尊重卖家意愿，\n又通过算法提供数据驱动参考", "💰", PRIMARY),
        ("四维加权匹配", "品类/价格/新旧/校区四个维度量化匹配度，\n不是简单关键词搜索，而是语义级匹配", "🎯", ACCENT),
        ("双向推荐机制", "不仅帮买家找物品，也帮卖家找潜在买家，\n复用同一评分函数，提高交易撮合效率", "🔄", GREEN),
        ("模型降级策略", "RandomForest 不可用时自动回退到规则定价，\n确保系统在任何阶段都能给出合理建议价", "🛡️", ORANGE),
        ("数据闭环", "搜索→发布→成交→模型训练，\n每步产生数据反哺系统，越用越智能", "🔁", (236, 72, 153)),
    ]

    for i, (title, desc, icon, color) in enumerate(innovations):
        y = 160 + i * 160
        draw_rounded_rect(draw, [100, y, 1820, y + 140], fill=BG_CARD, radius=16)
        draw.rectangle([100, y, 112, y + 140], fill=color)
        draw.text((140, y + 15), icon, font=get_font(42), fill=WHITE)
        draw.text((210, y + 20), title, font=get_font(26, True), fill=color)
        for j, line in enumerate(desc.split("\n")):
            draw.text((210, y + 60 + j * 28), line, font=get_font(20), fill=LIGHT)

    return img


def slide_summary():
    """总结。"""
    img, draw = new_slide()
    draw_gradient_bar(img, 0, 0, W, 6, PRIMARY, ACCENT)
    draw_gradient_bar(img, 0, H - 6, W, 6, PRIMARY, ACCENT)

    draw_text_center(draw, 200, "感谢聆听", get_font(56, True))
    draw_gradient_bar(img, W//2 - 150, 290, 300, 3, PRIMARY, ACCENT)

    draw_text_center(draw, 340, "校园二手图书智能定价与交易匹配系统", get_font(30, True), LIGHT)

    # 核心成果
    results = [
        "基于 RandomForest 的智能定价模型（MAE=1.98, R²=0.855）",
        "四维加权匹配算法 + 双向推荐机制",
        "Streamlit 全栈实现，零前端代码",
        "完整数据闭环，系统越用越智能",
    ]
    y = 430
    for r in results:
        draw_text_center(draw, y, f"✓  {r}", get_font(22), GRAY)
        y += 45

    draw_text_center(draw, 700, "欢迎提问与交流", get_font(28, True), PRIMARY)

    return img


# ====== 主流程 ======
def main():
    print("正在生成幻灯片...")

    slides_info = [
        (slide_title, 12, "封面"),
        (slide_overview, 22, "系统概述"),
        (slide_architecture, 22, "系统架构"),
        (slide_features, 25, "核心功能"),
        (slide_pricing, 30, "定价算法"),
        (slide_matching, 30, "匹配算法"),
        (slide_data_pipeline, 22, "数据管线"),
        (slide_ui_demo, 28, "界面展示"),
        (slide_innovation, 22, "创新亮点"),
        (slide_summary, 12, "总结"),
    ]

    frames = []
    durations = []

    for gen_func, duration, name in slides_info:
        print(f"  生成: {name} ({duration}秒)")
        img = gen_func()
        # 转为 numpy 数组
        frame = np.array(img)
        # 为每秒生成 FPS 帧
        num_frames = duration * FPS
        for _ in range(num_frames):
            frames.append(frame)
        durations.append(duration)

    total_seconds = sum(durations)
    print(f"\n总时长: {total_seconds} 秒 ({total_seconds/60:.1f} 分钟)")
    print(f"总帧数: {len(frames)}")
    print(f"正在编码视频...")

    clip = ImageSequenceClip(frames, fps=FPS)
    clip.write_videofile(
        OUTPUT,
        fps=FPS,
        codec="libx264",
        audio=False,
        logger=None,
    )

    print(f"\n视频已保存: {OUTPUT}")
    print(f"文件大小: {os.path.getsize(OUTPUT) / 1024 / 1024:.1f} MB")


if __name__ == "__main__":
    main()
