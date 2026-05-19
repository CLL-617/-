# -*- coding: utf-8 -*-
import json, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

sys.stdout.reconfigure(encoding="utf-8")
OUTPUT_DIR = "e:/claude code"


def sf(run, name="宋体", size=12, bold=False, color=None):
    run.font.size = Pt(size)
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)


def hp(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for r in h.runs:
        r.font.name = "黑体"
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")


def ap(doc, text, bold=False, fs=12, align=None, sa=6, indent=False):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.space_after = Pt(sa)
    p.paragraph_format.line_spacing = Pt(22)
    r = p.add_run(text)
    sf(r, size=fs, bold=bold)


def ab(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = Pt(22)
    p.clear()
    r = p.add_run(text)
    sf(r, size=12)


def acode(doc, code):
    for line in code.strip().split("\n"):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = Pt(16)
        p.paragraph_format.left_indent = Cm(1)
        r = p.add_run(line if line else " ")
        sf(r, name="Consolas", size=9, color=(30, 30, 30))
        sh = r._element.get_or_add_rPr()
        shd = sh.makeelement(qn("w:shd"), {
            qn("w:val"): "clear", qn("w:color"): "auto", qn("w:fill"): "F0F0F0"
        })
        sh.append(shd)


def adiag(doc, lines):
    for line in lines:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = Pt(18)
        r = p.add_run(line)
        sf(r, name="Consolas", size=10, color=(37, 99, 235))


def atbl(doc, headers, rows):
    t = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    t.style = "Light Grid Accent 1"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        c = t.rows[0].cells[i]
        c.text = ""
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        sf(r, size=10, bold=True)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            c = t.rows[ri + 1].cells[ci]
            c.text = ""
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(str(val))
            sf(r, size=10)


def build_cover(doc, rt, rd):
    for _ in range(3):
        doc.add_paragraph()
    ap(doc, "《智能应用软件开发》课程", bold=True, fs=18, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    ap(doc, "基 于 Streamlit 的 实 训 作 品 开 发", bold=True, fs=22, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    ap(doc, "校园二手图书智能定价与交易匹配系统", bold=True, fs=16, align=WD_ALIGN_PARAGRAPH.CENTER)
    for _ in range(2):
        doc.add_paragraph()
    fields = [
        ("院    系", "（请自行填写）"), ("专    业", "（请自行填写）"),
        ("班    级", "（请自行填写）"), ("小组名称", "（请自行填写）"),
        ("角色分工", f"{rt}（{rd}）"),
        ("姓    名", "（请自行填写）"), ("学    号", "（请自行填写）"),
        ("完成时间", "（请自行填写）"),
    ]
    tbl = doc.add_table(rows=len(fields), cols=2)
    tbl.style = "Table Grid"
    for i, (l, v) in enumerate(fields):
        cl, cr = tbl.cell(i, 0), tbl.cell(i, 1)
        cl.width, cr.width = Cm(4), Cm(10)
        pl = cl.paragraphs[0]
        pl.alignment = WD_ALIGN_PARAGRAPH.CENTER
        sf(pl.add_run(l), size=14, bold=True)
        sf(cr.paragraphs[0].add_run(v), size=14)
    doc.add_page_break()


def build_s1(doc, rt, resp):
    hp(doc, "一、作品简介", 1)
    ap(doc, "1.1 项目背景", bold=True, fs=14)
    ap(doc,
       "随着高校学生群体的扩大，校园内二手物品的流通需求日益增长，尤其是二手图书的交易。"
       "然而，传统的校园二手交易方式存在信息不对称、定价不合理、匹配效率低等问题。"
       "本项目旨在利用人工智能技术和Web应用开发框架，构建一个集智能定价、精准匹配、"
       "在线交易于一体的校园二手图书智能交易系统。",
       indent=True)
    ap(doc, "1.2 系统功能概述", bold=True, fs=14)
    for f in [
        "用户注册与登录：PBKDF2-HMAC-SHA256加盐哈希存储",
        "物品发布与管理：随机森林模型自动生成智能建议价格",
        "物品浏览与搜索：多维度筛选+6种排序方式",
        "求购意向发布：预算范围、类别、新旧程度、校区偏好",
        "智能匹配推荐：四维加权（品类30%、价格30%、新旧20%、校区20%）",
        "消息中心：站内消息，支持关联物品或求购意向",
        "评分系统：0-5分评分，按ISBN聚合",
        "数据看板：Plotly交互式图表实时统计",
    ]:
        ab(doc, f)
    ap(doc, "1.3 个人职责", bold=True, fs=14)
    ap(doc, f"本作品中，本人担任团队的{rt}，主要负责以下工作：{resp}。", indent=True)
    ap(doc, "1.4 开发环境与技术栈", bold=True, fs=14)
    atbl(doc, ["类别", "技术/工具", "版本/说明"], [
        ["操作系统", "Windows 11", "开发与运行环境"],
        ["编程语言", "Python", "3.12"],
        ["Web框架", "Streamlit", "响应式单页应用"],
        ["数据库", "SQLite3", "嵌入式关系数据库"],
        ["机器学习", "Scikit-learn", "RandomForestRegressor"],
        ["数据处理", "Pandas/NumPy", "特征工程"],
        ["可视化", "Plotly Express", "交互式图表"],
        ["模型持久化", "Joblib", "Pipeline序列化"],
        ["开发工具", "VS Code+Claude Code", "AI辅助编程"],
    ])
    doc.add_page_break()


def build_s2(doc, tc):
    hp(doc, "二、技术方案", 1)
    ap(doc, "2.1 系统总体架构", bold=True, fs=14)
    ap(doc,
       "本系统采用三层架构设计，由7个Python模块组成，总代码量约1500行。"
       "启动时自动完成数据库初始化、数据导入和模型训练。",
       indent=True)
    adiag(doc, [
        "+-----------------------------------------------------------------+",
        "|                       表示层(Streamlit)                          |",
        "|  app.py - 前端入口/页面路由/状态管理/CSS主题/Plotly图表         |",
        "+-----------------------------------------------------------------+",
        "|                       业务逻辑层                                  |",
        "|  +--------------+  +--------------+  +----------------------+   |",
        "|  |  models.py   |  | matching.py  |  |     utils.py         |   |",
        "|  | 智能定价模型  |  | 交易匹配算法 |  | 密码/校验/格式化     |   |",
        "|  +------+-------+  +------+-------+  +----------------------+   |",
        "|  +------+-------+                                                 |",
        "|  |preprocess.py |                                                 |",
        "|  |数据预处理管道|                                                 |",
        "|  +------+-------+                                                 |",
        "+-----------------------------------------------------------------+",
        "|                       数据层                                      |",
        "|  +-----------------------------------------------------------+  |",
        "|  |              database.py (SQLite)                          |  |",
        "|  |  users/items/purchase_intents/transactions/ratings/        |  |",
        "|  |  messages/search_logs/pricing_history                      |  |",
        "|  +-----------------------------------------------------------+  |",
        "|  +---------------------+  +---------------------------------+  |",
        "|  | load_shixun_data.py |  |    generate_mock_data.py        |  |",
        "|  | 真实数据导入        |  |    模拟数据生成(降级方案)       |  |",
        "|  +---------------------+  +---------------------------------+  |",
        "+-----------------------------------------------------------------+",
    ])
    for sub, content in tc:
        ap(doc, sub, bold=True, fs=14)
        if isinstance(content, str):
            ap(doc, content, indent=True)
        elif isinstance(content, dict):
            if "text" in content:
                ap(doc, content["text"], indent=True)
            if "diagram" in content:
                adiag(doc, content["diagram"])
            if "code" in content:
                acode(doc, content["code"])
            if "table" in content:
                t = content["table"]
                atbl(doc, t["headers"], t["rows"])
            if "bullets" in content:
                for b in content["bullets"]:
                    ab(doc, b)
    doc.add_page_break()


def build_s3(doc, steps, results, highlights=None):
    hp(doc, "三、作品相关说明", 1)
    ap(doc, "3.1 实现步骤", bold=True, fs=14)
    for i, step in enumerate(steps, 1):
        ap(doc, f"({i}) {step}")
    ap(doc, "3.2 实现效果与测试结果", bold=True, fs=14)
    ap(doc, results, indent=True)
    if highlights:
        ap(doc, "3.3 技术亮点", bold=True, fs=14)
        for h in highlights:
            ab(doc, h)
    hp(doc, "四、总结与展望", 1)
    ap(doc, "4.1 项目总结", bold=True, fs=14)
    ap(doc,
       "本项目成功构建了功能完整的校园二手图书智能交易系统，涵盖用户管理、物品发布、"
       "智能定价、求购匹配、消息通信、数据看板等核心功能。采用Streamlit+SQLite+Scikit-learn"
       "技术栈，实现全链路开发。定价模型MAE约2.0元、R2约0.86，匹配算法综合四维度评分。"
       "系统启动自动导入2000+条数据并训练模型，开箱即用。",
       indent=True)
    ap(doc, "4.2 不足与展望", bold=True, fs=14)
    for item in [
        "引入深度学习模型进一步提升定价精度",
        "基于用户行为数据实现个性化协同过滤推荐",
        "接入微信小程序或移动端提升交易便捷性",
        "增加图片上传和OCR识别功能",
        "引入信用评分机制增强交易信任度",
    ]:
        ab(doc, item)
    doc.add_page_break()


def generate_all():
    with open("roles_data.json", "r", encoding="utf-8") as f:
        roles = json.load(f)

    for role in roles:
        doc = Document()
        style = doc.styles["Normal"]
        style.font.name = "宋体"
        style.font.size = Pt(12)
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
        section = doc.sections[0]
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(3.18)
        section.right_margin = Cm(3.18)

        build_cover(doc, role["role_title"], role["role_desc"])
        build_s1(doc, role["role_title"], role["responsibilities"])
        build_s2(doc, role["technical_content"])
        build_s3(doc, role["steps"], role["results"], role.get("highlights"))

        filename = f"实训报告_{role['role_title']}_{role['role_desc']}.docx"
        filepath = f"{OUTPUT_DIR}/{filename}"
        doc.save(filepath)
        print(f"已生成：{filename}")

    print(f"\n共生成 {len(roles)} 份文档")


if __name__ == "__main__":
    generate_all()
