# -*- coding: utf-8 -*-
"""将 5 份角色实训报告合并为一份完整的小组作品报告。"""

from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os, copy

DESKTOP = "C:/Users/lenovo/Desktop/1/"
OUTPUT = "C:/Users/lenovo/Desktop/1/小组作品报告_合并版.docx"

# 角色文件和对应的章节标题
FILES = [
    ("实训报告_前端工程师_用户界面与交互设计.docx", "前端工程师", "用户界面与交互设计"),
    ("实训报告_后端工程师_服务端逻辑与数据存储.docx", "后端工程师", "服务端逻辑与数据存储"),
    ("实训报告_数据工程师_数据处理与特征工程.docx", "数据工程师", "数据处理与特征工程"),
    ("实训报告_算法工程师_匹配推荐算法研发.docx", "算法工程师", "匹配推荐算法研发"),
    ("实训报告_算法工程师_智能定价模型研发.docx", "算法工程师", "智能定价模型研发"),
]


def set_cell_font(cell, text, font_name="宋体", size=Pt(12), bold=False):
    """设置单元格文字格式。"""
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = size
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)


def copy_paragraph(source_para, target_doc):
    """将源段落完整复制到目标文档（保留格式）。"""
    new_para = target_doc.add_paragraph()

    # 复制段落格式
    if source_para.paragraph_format.alignment is not None:
        new_para.paragraph_format.alignment = source_para.paragraph_format.alignment
    if source_para.paragraph_format.first_line_indent is not None:
        new_para.paragraph_format.first_line_indent = source_para.paragraph_format.first_line_indent
    if source_para.paragraph_format.space_before is not None:
        new_para.paragraph_format.space_before = source_para.paragraph_format.space_before
    if source_para.paragraph_format.space_after is not None:
        new_para.paragraph_format.space_after = source_para.paragraph_format.space_after
    if source_para.paragraph_format.line_spacing is not None:
        new_para.paragraph_format.line_spacing = source_para.paragraph_format.line_spacing

    # 设置样式
    style_name = source_para.style.name if source_para.style else "Normal"
    try:
        new_para.style = target_doc.styles[style_name]
    except KeyError:
        new_para.style = target_doc.styles["Normal"]

    # 复制每个 run
    for run in source_para.runs:
        new_run = new_para.add_run(run.text)
        if run.font.name:
            new_run.font.name = run.font.name
        if run.font.size:
            new_run.font.size = run.font.size
        if run.font.bold is not None:
            new_run.font.bold = run.font.bold
        if run.font.italic is not None:
            new_run.font.italic = run.font.italic
        if run.font.color and run.font.color.rgb:
            new_run.font.color.rgb = run.font.color.rgb
        # 设置中文字体
        rpr = run._element.find(qn("w:rPr"))
        if rpr is not None:
            rFonts = rpr.find(qn("w:rFonts"))
            if rFonts is not None:
                ea = rFonts.get(qn("w:eastAsia"))
                if ea:
                    new_rpr = new_run._element.get_or_add_rPr()
                    new_rFonts = new_rpr.get_or_add_rFonts()
                    new_rFonts.set(qn("w:eastAsia"), ea)

    return new_para


def copy_table(source_table, target_doc):
    """复制表格到目标文档。"""
    rows = len(source_table.rows)
    cols = len(source_table.columns)
    new_table = target_doc.add_table(rows=rows, cols=cols)
    new_table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # 尝试复制表格样式
    try:
        new_table.style = source_table.style
    except Exception:
        pass

    for i, row in enumerate(source_table.rows):
        for j, cell in enumerate(row.cells):
            target_cell = new_table.cell(i, j)
            # 清空目标单元格
            for p in target_cell.paragraphs:
                p.clear()
            # 复制内容
            for k, para in enumerate(cell.paragraphs):
                if k == 0:
                    target_para = target_cell.paragraphs[0]
                else:
                    target_para = target_cell.add_paragraph()
                for run in para.runs:
                    new_run = target_para.add_run(run.text)
                    if run.font.name:
                        new_run.font.name = run.font.name
                    if run.font.size:
                        new_run.font.size = run.font.size
                    if run.font.bold is not None:
                        new_run.font.bold = run.font.bold

    return new_table


def extract_sections(doc):
    """提取文档的各章节内容，返回字典。"""
    sections = {}
    current_section = "cover"
    current_content = []

    heading_keywords = [
        "一、作品简介", "二、技术方案", "三、作品相关说明", "四、总结与展望",
        "参考文献",
    ]
    sub_keywords = [
        "1.1 项目背景", "1.2 系统功能概述", "1.3 个人职责", "1.4 开发环境与技术栈",
        "2.1 系统总体架构", "2.2 核心功能模块设计与实现",
        "2.3 数据库/接口设计", "2.4 关键算法说明",
        "2.5 用户认证", "2.6数据导入与看板",
        "3.1 实现步骤", "3.2 实现效果与测试结果", "3.3 技术亮点",
        "4.1 项目总结", "4.2 不足与展望",
    ]

    for para in doc.paragraphs:
        text = para.text.strip()

        # 检测主标题
        is_main_heading = False
        for kw in heading_keywords:
            if text == kw or (para.style and para.style.name == "Heading 1" and kw in text):
                sections[current_section] = current_content
                current_section = kw
                current_content = []
                is_main_heading = True
                break

        if not is_main_heading:
            current_content.append(para)

    sections[current_section] = current_content
    return sections


def find_cover_end(doc):
    """找到封面结束位置（第一个 Heading 1 之前）。"""
    for i, para in enumerate(doc.paragraphs):
        if para.style and para.style.name == "Heading 1":
            return i
        text = para.text.strip()
        if text.startswith("一、"):
            return i
    return 10


def main():
    # 读取所有文档
    docs = {}
    for filename, role, specialty in FILES:
        path = os.path.join(DESKTOP, filename)
        docs[filename] = Document(path)
        print(f"Loaded: {filename}")

    # 创建输出文档
    out = Document()

    # 设置默认字体
    style = out.styles["Normal"]
    font = style.font
    font.name = "宋体"
    font.size = Pt(12)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    # ========== 封面 ==========
    # 使用第一份文档的封面作为模板
    first_doc = docs[FILES[0][0]]
    cover_end = find_cover_end(first_doc)

    # 复制封面段落
    for i in range(cover_end):
        para = first_doc.paragraphs[i]
        copy_paragraph(para, out)

    # 修改小组成员信息（从后端工程师文档获取）
    backend_doc = docs[FILES[1][0]]
    for para in backend_doc.paragraphs[:15]:
        text = para.text.strip()
        if "小组成员" in text:
            # 这段已经在封面中，跳过
            pass

    out.add_page_break()

    # ========== 一、作品简介 ==========
    # 从第一份文档提取（所有文档共享相同的作品简介）
    first_sections = extract_sections(first_doc)

    h1 = out.add_heading("一、作品简介", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    # 1.1 ~ 1.4 从第一份文档复制
    for sub in ["1.1 项目背景", "1.2 系统功能概述", "1.3 个人职责", "1.4 开发环境与技术栈"]:
        found = False
        for para in first_doc.paragraphs:
            if para.text.strip().startswith(sub):
                found = True
                copy_paragraph(para, out)
                continue
            if found:
                text = para.text.strip()
                # 遇到下一个子标题或主标题则停止
                if any(text.startswith(s) for s in ["1.1 ", "1.2 ", "1.3 ", "1.4 ", "二、", "2.1 "]):
                    break
                if text:
                    copy_paragraph(para, out)

    # 汇总所有角色的个人职责
    out.add_paragraph()
    p = out.add_paragraph()
    run = p.add_run("各成员职责汇总：")
    run.font.bold = True
    run.font.name = "宋体"
    run.font.size = Pt(14)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    for filename, role, specialty in FILES:
        doc = docs[filename]
        in_duty = False
        for para in doc.paragraphs:
            text = para.text.strip()
            if text.startswith("1.3 个人职责"):
                in_duty = True
                continue
            if in_duty:
                if text.startswith("1.4 ") or text.startswith("二、") or text.startswith("2.1 "):
                    break
                if text:
                    p = out.add_paragraph(style="List Bullet")
                    run = p.add_run(f"【{role}·{specialty}】{text}")
                    run.font.name = "宋体"
                    run.font.size = Pt(12)
                    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    out.add_page_break()

    # ========== 二、技术方案 ==========
    h1 = out.add_heading("二、技术方案", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    # 2.1 系统总体架构 — 从第一份文档复制（所有文档共享）
    in_section = False
    for para in first_doc.paragraphs:
        text = para.text.strip()
        if text.startswith("2.1 系统总体架构"):
            in_section = True
            copy_paragraph(para, out)
            continue
        if in_section:
            if text.startswith("2.2 ") or text.startswith("二、") or text.startswith("三、"):
                break
            if text:
                copy_paragraph(para, out)

    out.add_page_break()

    # 2.2 核心功能模块 — 合并各角色的核心内容
    p = out.add_paragraph()
    run = p.add_run("2.2 核心功能模块设计与实现")
    run.font.bold = True
    run.font.name = "宋体"
    run.font.size = Pt(14)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    for filename, role, specialty in FILES:
        doc = docs[filename]

        # 添加角色分隔标题
        p = out.add_paragraph()
        run = p.add_run(f"——{role}（{specialty}）")
        run.font.bold = True
        run.font.name = "宋体"
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x25, 0x63, 0xEB)
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

        # 提取 2.2 核心功能模块到 2.3 之间的内容
        in_22 = False
        for para in doc.paragraphs:
            text = para.text.strip()
            if text.startswith("2.2 核心功能模块"):
                in_22 = True
                continue
            if in_22:
                if text.startswith("2.3 ") or text.startswith("2.4 ") or text.startswith("三、"):
                    break
                if text:
                    copy_paragraph(para, out)

        # 也复制 2.4 关键算法说明及之后的所有 2.x 章节
        in_later = False
        for para in doc.paragraphs:
            text = para.text.strip()
            if text.startswith("2.4 关键算法"):
                in_later = True
            if in_later:
                if text.startswith("三、") or text.startswith("3.1 "):
                    break
                if text:
                    copy_paragraph(para, out)

    out.add_page_break()

    # 2.3 数据库/接口设计 — 从第一份文档复制（共享）
    in_23 = False
    for para in first_doc.paragraphs:
        text = para.text.strip()
        if text.startswith("2.3 数据库") or text.startswith("2.3接口"):
            in_23 = True
            copy_paragraph(para, out)
            continue
        if in_23:
            if text.startswith("2.4 ") or text.startswith("三、"):
                break
            if text:
                copy_paragraph(para, out)

    out.add_page_break()

    # ========== 三、作品相关说明 ==========
    h1 = out.add_heading("三、作品相关说明", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    # 3.1 ~ 3.3 从第一份文档复制
    in_3 = False
    for para in first_doc.paragraphs:
        text = para.text.strip()
        if text.startswith("3.1 实现步骤"):
            in_3 = True
        if in_3:
            if text.startswith("四、") or text.startswith("4.1 "):
                break
            if text:
                copy_paragraph(para, out)

    out.add_page_break()

    # ========== 四、总结与展望 ==========
    h1 = out.add_heading("四、总结与展望", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    # 4.1 项目总结 — 从第一份文档
    in_4 = False
    for para in first_doc.paragraphs:
        text = para.text.strip()
        if text.startswith("4.1 项目总结"):
            in_4 = True
        if in_4:
            if text.startswith("4.2 ") or text.startswith("参考文献"):
                break
            if text:
                copy_paragraph(para, out)

    # 4.2 不足与展望 — 合并所有角色的
    p = out.add_paragraph()
    run = p.add_run("4.2 不足与展望")
    run.font.bold = True
    run.font.name = "宋体"
    run.font.size = Pt(14)
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")

    for filename, role, specialty in FILES:
        doc = docs[filename]
        in_42 = False
        for para in doc.paragraphs:
            text = para.text.strip()
            if text.startswith("4.2 不足与展望"):
                in_42 = True
                continue
            if in_42:
                if text.startswith("参考文献"):
                    break
                if text:
                    copy_paragraph(para, out)

    out.add_page_break()

    # ========== 参考文献 ==========
    h1 = out.add_heading("参考文献", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    # 从后端文档提取参考文献（它有完整的参考文献部分）
    in_ref = False
    for para in backend_doc.paragraphs:
        text = para.text.strip()
        if text == "参考文献":
            in_ref = True
            continue
        if in_ref and text:
            copy_paragraph(para, out)

    # ========== 复制所有表格（从第一份文档） ==========
    # 注：表格已在正文段落之后，按顺序追加
    # 这里不在段落间插入表格，而是追加到文末作为附录
    out.add_page_break()
    h1 = out.add_heading("附录：系统架构图与数据表", level=1)
    for run in h1.runs:
        run.font.name = "黑体"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

    for table in first_doc.tables:
        copy_table(table, out)
        out.add_paragraph()  # 表格间空行

    # 保存
    out.save(OUTPUT)
    print(f"\nDone! Output: {OUTPUT}")
    print(f"Total paragraphs: {len(out.paragraphs)}")
    print(f"Total tables: {len(out.tables)}")


if __name__ == "__main__":
    main()
