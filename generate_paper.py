# -*- coding: utf-8 -*-
"""
生成《高校实验室设备管理系统设计》课程论文
"""

import os
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'KaiTi']
plt.rcParams['axes.unicode_minus'] = False

OUTPUT_DIR = r"D:\作业"
IMG_DIR = os.path.join(OUTPUT_DIR, "images")
os.makedirs(IMG_DIR, exist_ok=True)


def draw_system_architecture():
    """绘制系统架构图（B/S三层架构）"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 7))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    ax.set_title('图2-1 系统总体架构图', fontsize=14, fontweight='bold', pad=20)

    # 表示层
    box1 = FancyBboxPatch((1, 8.2), 8, 1.2, boxstyle="round,pad=0.1",
                           facecolor='#E3F2FD', edgecolor='#1565C0', linewidth=2)
    ax.add_patch(box1)
    ax.text(5, 8.8, '表示层（浏览器端）', ha='center', va='center', fontsize=13, fontweight='bold', color='#1565C0')

    # 子模块 - 表示层
    sub_boxes_1 = [('系统登录', 1.8), ('设备查询', 3.8), ('借用申请', 5.8), ('信息管理', 7.8)]
    for name, x in sub_boxes_1:
        box = FancyBboxPatch((x, 7.5), 1.4, 0.5, boxstyle="round,pad=0.05",
                              facecolor='#BBDEFB', edgecolor='#1565C0', linewidth=1)
        ax.add_patch(box)
        ax.text(x+0.7, 7.75, name, ha='center', va='center', fontsize=9)

    # 业务逻辑层
    box2 = FancyBboxPatch((1, 4.8), 8, 1.8, boxstyle="round,pad=0.1",
                           facecolor='#E8F5E9', edgecolor='#2E7D32', linewidth=2)
    ax.add_patch(box2)
    ax.text(5, 5.9, '业务逻辑层（服务器端）', ha='center', va='center', fontsize=13, fontweight='bold', color='#2E7D32')

    sub_boxes_2 = [('用户认证', 1.3), ('设备管理', 3.1), ('借用审批', 4.9), ('维修管理', 6.7), ('统计报表', 8.0)]
    for name, x in sub_boxes_2:
        box = FancyBboxPatch((x, 5.0), 1.2, 0.5, boxstyle="round,pad=0.05",
                              facecolor='#C8E6C9', edgecolor='#2E7D32', linewidth=1)
        ax.add_patch(box)
        ax.text(x+0.6, 5.25, name, ha='center', va='center', fontsize=9)

    # 数据访问层
    box3 = FancyBboxPatch((1, 2.5), 8, 1.2, boxstyle="round,pad=0.1",
                           facecolor='#FFF3E0', edgecolor='#E65100', linewidth=2)
    ax.add_patch(box3)
    ax.text(5, 3.1, '数据访问层（数据库）', ha='center', va='center', fontsize=13, fontweight='bold', color='#E65100')

    sub_boxes_3 = [('用户表', 1.8), ('设备表', 3.8), ('借用记录表', 5.8), ('维修记录表', 7.8)]
    for name, x in sub_boxes_3:
        box = FancyBboxPatch((x, 2.6), 1.4, 0.5, boxstyle="round,pad=0.05",
                              facecolor='#FFE0B2', edgecolor='#E65100', linewidth=1)
        ax.add_patch(box)
        ax.text(x+0.7, 2.85, name, ha='center', va='center', fontsize=9)

    # 箭头
    for y_start, y_end in [(7.5, 6.6), (5.0, 3.7)]:
        ax.annotate('', xy=(5, y_end), xytext=(5, y_start),
                    arrowprops=dict(arrowstyle='->', color='#555', lw=2))

    plt.tight_layout()
    path = os.path.join(IMG_DIR, 'system_architecture.png')
    plt.savefig(path, dpi=200, bbox_inches='tight')
    plt.close()
    return path


def draw_borrow_flowchart():
    """绘制设备借用流程图"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 12))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 14)
    ax.axis('off')
    ax.set_title('图3-1 设备借用流程图', fontsize=14, fontweight='bold', pad=20)

    def draw_rounded_box(x, y, w, h, text, color='#E3F2FD', edgecolor='#1565C0'):
        box = FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.08",
                              facecolor=color, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', fontsize=10)

    def draw_diamond(x, y, w, h, text, color='#FFF3E0', edgecolor='#E65100'):
        diamond = plt.Polygon([(x, y+h/2), (x+w/2, y), (x, y-h/2), (x-w/2, y)],
                               facecolor=color, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(diamond)
        ax.text(x, y, text, ha='center', va='center', fontsize=9)

    # 流程节点
    draw_rounded_box(4, 13.2, 2.5, 0.6, '用户登录系统', '#E8EAF6', '#283593')
    draw_rounded_box(4, 12.0, 2.5, 0.6, '浏览/搜索设备', '#E8EAF6', '#283593')
    draw_rounded_box(4, 10.8, 2.5, 0.6, '选择目标设备', '#E8EAF6', '#283593')
    draw_diamond(4, 9.5, 3.0, 1.0, '设备是否\n可用？', '#FFF3E0', '#E65100')
    draw_rounded_box(4, 8.0, 2.8, 0.6, '填写借用申请表', '#E3F2FD', '#1565C0')
    draw_diamond(4, 6.7, 3.0, 1.0, '管理员\n是否批准？', '#FFF3E0', '#E65100')
    draw_rounded_box(4, 5.2, 2.8, 0.6, '系统记录借用信息', '#E8F5E9', '#2E7D32')
    draw_rounded_box(4, 4.0, 2.8, 0.6, '用户领取设备', '#E8F5E9', '#2E7D32')
    draw_rounded_box(4, 2.8, 2.8, 0.6, '用户归还设备', '#E8F5E9', '#2E7D32')
    draw_diamond(4, 1.5, 3.0, 1.0, '设备是否\n完好？', '#FFF3E0', '#E65100')
    draw_rounded_box(4, 0.3, 2.8, 0.6, '完成归还流程', '#E8F5E9', '#2E7D32')

    # 右侧分支
    draw_rounded_box(7.2, 9.5, 1.8, 0.5, '提示不可用', '#FFCDD2', '#C62828')
    draw_rounded_box(7.2, 6.7, 1.8, 0.5, '申请被驳回', '#FFCDD2', '#C62828')
    draw_rounded_box(7.2, 1.5, 1.8, 0.5, '记录损坏\n进入维修', '#FFCDD2', '#C62828')

    # 箭头 - 主流程
    arrow_kw = dict(arrowstyle='->', color='#333', lw=1.5)
    for y1, y2 in [(12.9, 12.3), (11.7, 11.1), (10.5, 10.05), (9.0, 8.3),
                   (7.7, 7.05), (6.35, 5.5), (4.9, 4.3), (3.7, 3.1), (2.5, 1.85), (1.15, 0.6)]:
        ax.annotate('', xy=(4, y2), xytext=(4, y1), arrowprops=arrow_kw)

    # 右侧箭头
    ax.annotate('', xy=(6.3, 9.5), xytext=(5.5, 9.5), arrowprops=arrow_kw)
    ax.annotate('否', xy=(6.3, 9.5), xytext=(5.3, 9.8), fontsize=9, color='#C62828')

    ax.annotate('', xy=(6.3, 6.7), xytext=(5.5, 6.7), arrowprops=arrow_kw)
    ax.annotate('否', xy=(6.3, 6.7), xytext=(5.3, 7.0), fontsize=9, color='#C62828')

    ax.annotate('', xy=(6.3, 1.5), xytext=(5.5, 1.5), arrowprops=arrow_kw)
    ax.annotate('否', xy=(6.3, 1.5), xytext=(5.3, 1.8), fontsize=9, color='#C62828')

    # 是标签
    ax.annotate('是', xy=(4.3, 9.0), fontsize=9, color='#2E7D32')
    ax.annotate('是', xy=(4.3, 6.35), fontsize=9, color='#2E7D32')
    ax.annotate('是', xy=(4.3, 1.15), fontsize=9, color='#2E7D32')

    plt.tight_layout()
    path = os.path.join(IMG_DIR, 'borrow_flowchart.png')
    plt.savefig(path, dpi=200, bbox_inches='tight')
    plt.close()
    return path


def draw_use_case_diagram():
    """绘制用例图"""
    fig, ax = plt.subplots(1, 1, figsize=(10, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis('off')
    ax.set_title('图2-2 系统用例图', fontsize=14, fontweight='bold', pad=20)

    # 系统边界
    rect = plt.Rectangle((1.5, 0.5), 7, 8.5, fill=False, edgecolor='#1565C0',
                           linewidth=2, linestyle='--')
    ax.add_patch(rect)
    ax.text(5, 8.7, '高校实验室设备管理系统', ha='center', va='center',
            fontsize=12, fontweight='bold', color='#1565C0')

    # 参与者
    def draw_actor(x, y, label):
        # 头
        circle = plt.Circle((x, y+0.4), 0.15, fill=False, edgecolor='#333', linewidth=1.5)
        ax.add_patch(circle)
        # 身体
        ax.plot([x, x], [y+0.25, y-0.1], color='#333', linewidth=1.5)
        # 手臂
        ax.plot([x-0.25, x+0.25], [y+0.15, y+0.15], color='#333', linewidth=1.5)
        # 腿
        ax.plot([x, x-0.2], [y-0.1, y-0.4], color='#333', linewidth=1.5)
        ax.plot([x, x+0.2], [y-0.1, y-0.4], color='#333', linewidth=1.5)
        ax.text(x, y-0.6, label, ha='center', va='center', fontsize=10, fontweight='bold')

    draw_actor(0.6, 5, '普通用户')
    draw_actor(0.6, 2, '实验室管理员')
    draw_actor(9.4, 5, '系统管理员')

    # 用例椭圆
    def draw_usecase(x, y, text):
        ellipse = matplotlib.patches.Ellipse((x, y), 2.0, 0.6, facecolor='#E8F5E9',
                                              edgecolor='#2E7D32', linewidth=1.5)
        ax.add_patch(ellipse)
        ax.text(x, y, text, ha='center', va='center', fontsize=9)

    # 普通用户用例
    draw_usecase(3.5, 7.5, '用户注册与登录')
    draw_usecase(3.5, 6.3, '设备信息查询')
    draw_usecase(3.5, 5.1, '提交借用申请')
    draw_usecase(3.5, 3.9, '查看借用记录')
    draw_usecase(3.5, 2.7, '归还设备')

    # 管理员用例
    draw_usecase(6.5, 7.5, '设备入库登记')
    draw_usecase(6.5, 6.3, '借用审批管理')
    draw_usecase(6.5, 5.1, '设备维修管理')
    draw_usecase(6.5, 3.9, '设备报废处理')
    draw_usecase(6.5, 2.7, '数据统计报表')
    draw_usecase(6.5, 1.5, '用户权限管理')

    # 连线 - 普通用户
    for y in [7.5, 6.3, 5.1, 3.9, 2.7]:
        ax.plot([1.6, 2.5], [5, y], color='#666', linewidth=0.8, linestyle='-')

    # 连线 - 实验室管理员
    for y in [6.3, 5.1, 3.9, 2.7, 1.5]:
        ax.plot([1.6, 5.5], [2, y], color='#666', linewidth=0.8, linestyle='-')

    # 连线 - 系统管理员
    for y in [7.5, 6.3, 5.1, 3.9, 2.7, 1.5]:
        ax.plot([8.4, 7.5], [5, y], color='#666', linewidth=0.8, linestyle='-')

    plt.tight_layout()
    path = os.path.join(IMG_DIR, 'use_case_diagram.png')
    plt.savefig(path, dpi=200, bbox_inches='tight')
    plt.close()
    return path


def draw_equipment_manage_flowchart():
    """绘制设备管理流程图"""
    fig, ax = plt.subplots(1, 1, figsize=(8, 10))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 12)
    ax.axis('off')
    ax.set_title('图3-2 设备管理流程图', fontsize=14, fontweight='bold', pad=20)

    def draw_rounded_box(x, y, w, h, text, color='#E3F2FD', edgecolor='#1565C0'):
        box = FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.08",
                              facecolor=color, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(box)
        ax.text(x, y, text, ha='center', va='center', fontsize=10)

    def draw_diamond(x, y, w, h, text, color='#FFF3E0', edgecolor='#E65100'):
        diamond = plt.Polygon([(x, y+h/2), (x+w/2, y), (x, y-h/2), (x-w/2, y)],
                               facecolor=color, edgecolor=edgecolor, linewidth=1.5)
        ax.add_patch(diamond)
        ax.text(x, y, text, ha='center', va='center', fontsize=9)

    # 流程节点
    draw_rounded_box(4, 11.2, 2.5, 0.6, '管理员登录', '#E8EAF6', '#283593')
    draw_rounded_box(4, 10.0, 2.5, 0.6, '选择操作类型', '#E8EAF6', '#283593')

    # 分支 - 三个操作
    draw_rounded_box(1.8, 8.5, 1.6, 0.6, '设备入库', '#E8F5E9', '#2E7D32')
    draw_rounded_box(4.0, 8.5, 1.6, 0.6, '设备维护', '#FFF3E0', '#E65100')
    draw_rounded_box(6.2, 8.5, 1.6, 0.6, '设备报废', '#FFCDD2', '#C62828')

    # 入库流程
    draw_rounded_box(1.8, 7.2, 1.8, 0.5, '填写设备信息', '#E8F5E9', '#2E7D32')
    draw_rounded_box(1.8, 6.2, 1.8, 0.5, '生成设备编号', '#E8F5E9', '#2E7D32')
    draw_rounded_box(1.8, 5.2, 1.8, 0.5, '录入数据库', '#E8F5E9', '#2E7D32')

    # 维护流程
    draw_rounded_box(4.0, 7.2, 1.8, 0.5, '选择待维护设备', '#FFF3E0', '#E65100')
    draw_rounded_box(4.0, 6.2, 1.8, 0.5, '记录维护内容', '#FFF3E0', '#E65100')
    draw_rounded_box(4.0, 5.2, 1.8, 0.5, '更新设备状态', '#FFF3E0', '#E65100')

    # 报废流程
    draw_rounded_box(6.2, 7.2, 1.8, 0.5, '选择报废设备', '#FFCDD2', '#C62828')
    draw_diamond(6.2, 6.0, 2.0, 0.8, '确认报废？', '#FFCDD2', '#C62828')
    draw_rounded_box(6.2, 4.8, 1.8, 0.5, '标记为已报废', '#FFCDD2', '#C62828')

    # 箭头
    arrow_kw = dict(arrowstyle='->', color='#333', lw=1.5)
    ax.annotate('', xy=(4, 10.3), xytext=(4, 10.9), arrowprops=arrow_kw)

    # 到三个分支
    ax.annotate('', xy=(1.8, 8.8), xytext=(2.8, 9.7), arrowprops=arrow_kw)
    ax.annotate('', xy=(4.0, 8.8), xytext=(4.0, 9.7), arrowprops=arrow_kw)
    ax.annotate('', xy=(6.2, 8.8), xytext=(5.2, 9.7), arrowprops=arrow_kw)

    # 入库箭头
    for y1, y2 in [(8.2, 7.5), (6.95, 6.5), (5.95, 5.5)]:
        ax.annotate('', xy=(1.8, y2), xytext=(1.8, y1), arrowprops=arrow_kw)

    # 维护箭头
    for y1, y2 in [(8.2, 7.5), (6.95, 6.5), (5.95, 5.5)]:
        ax.annotate('', xy=(4.0, y2), xytext=(4.0, y1), arrowprops=arrow_kw)

    # 报废箭头
    ax.annotate('', xy=(6.2, 7.5), xytext=(6.2, 8.2), arrowprops=arrow_kw)
    ax.annotate('', xy=(6.2, 6.45), xytext=(6.2, 6.95), arrowprops=arrow_kw)
    ax.annotate('', xy=(6.2, 5.1), xytext=(6.2, 5.6), arrowprops=arrow_kw)
    ax.annotate('是', xy=(6.0, 5.6), fontsize=9, color='#2E7D32')

    # 右侧否分支
    draw_rounded_box(7.8, 6.0, 1.2, 0.4, '返回', '#FFCDD2', '#C62828')
    ax.annotate('', xy=(7.2, 6.0), xytext=(6.7, 6.0), arrowprops=arrow_kw)
    ax.annotate('否', xy=(6.9, 6.2), fontsize=9, color='#C62828')

    # 底部汇合
    draw_rounded_box(4, 3.8, 3, 0.6, '操作完成，更新日志', '#E8EAF6', '#283593')
    ax.annotate('', xy=(3.0, 3.8), xytext=(1.8, 4.9), arrowprops=arrow_kw)
    ax.annotate('', xy=(4.0, 3.8), xytext=(4.0, 4.95), arrowprops=arrow_kw)
    ax.annotate('', xy=(5.0, 3.8), xytext=(6.2, 4.55), arrowprops=arrow_kw)

    plt.tight_layout()
    path = os.path.join(IMG_DIR, 'equipment_manage_flowchart.png')
    plt.savefig(path, dpi=200, bbox_inches='tight')
    plt.close()
    return path


def generate_all_images():
    """生成所有图片"""
    print("正在生成系统架构图...")
    p1 = draw_system_architecture()
    print(f"  -> {p1}")

    print("正在生成用例图...")
    p2 = draw_use_case_diagram()
    print(f"  -> {p2}")

    print("正在生成设备借用流程图...")
    p3 = draw_borrow_flowchart()
    print(f"  -> {p3}")

    print("正在生成设备管理流程图...")
    p4 = draw_equipment_manage_flowchart()
    print(f"  -> {p4}")

    return p1, p2, p3, p4


def create_word_document(img_paths):
    """创建Word文档"""
    from docx import Document
    from docx.shared import Pt, Cm, Inches, RGBColor, Emu
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml.ns import qn, nsdecls
    from docx.oxml import parse_xml

    doc = Document()

    # ========== 页面设置 ==========
    section = doc.sections[0]
    section.page_width = Emu(7560310)
    section.page_height = Emu(10692130)
    section.left_margin = Cm(3)
    section.right_margin = Cm(3)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)

    # ========== 辅助函数 ==========
    def add_paragraph(text, style='Normal', font_name='宋体', font_size=12,
                      bold=False, alignment=None, space_before=0, space_after=0,
                      first_line_indent=None, color=None, line_spacing=1.5):
        p = doc.add_paragraph()
        if alignment:
            p.alignment = alignment
        pf = p.paragraph_format
        pf.space_before = Pt(space_before)
        pf.space_after = Pt(space_after)
        pf.line_spacing = line_spacing
        if first_line_indent:
            pf.first_line_indent = Cm(first_line_indent)

        run = p.add_run(text)
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
        run.font.size = Pt(font_size)
        run.font.bold = bold
        if color:
            run.font.color.rgb = color
        return p

    def add_heading_custom(text, level=1):
        if level == 1:
            p = add_paragraph(text, font_name='黑体', font_size=16, bold=True,
                              space_before=12, space_after=6, line_spacing=1.5)
        elif level == 2:
            p = add_paragraph(text, font_name='黑体', font_size=14, bold=True,
                              space_before=8, space_after=4, line_spacing=1.5)
        elif level == 3:
            p = add_paragraph(text, font_name='黑体', font_size=12, bold=True,
                              space_before=6, space_after=3, line_spacing=1.5)
        return p

    def add_body(text):
        return add_paragraph(text, font_name='宋体', font_size=12,
                             first_line_indent=0.74, line_spacing=1.5)

    def add_image(path, width=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        if width:
            run.add_picture(path, width=width)
        else:
            run.add_picture(path, width=Inches(5.5))
        return p

    def set_cell_format(cell, text, font_name='宋体', font_size=10.5, bold=False, alignment=WD_ALIGN_PARAGRAPH.CENTER):
        cell.text = ''
        p = cell.paragraphs[0]
        p.alignment = alignment
        run = p.add_run(text)
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
        run.font.size = Pt(font_size)
        run.font.bold = bold

    def shade_cells(row, color='D9E2F3'):
        for cell in row.cells:
            shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}"/>')
            cell._tc.get_or_add_tcPr().append(shading_elm)

    # ==================== 封面 ====================
    for _ in range(4):
        add_paragraph('')

    add_paragraph('2025-2026学年第二学期', font_name='方正小标宋简体', font_size=22,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph('《软件工程》课程论文', font_name='方正小标宋简体', font_size=22,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)

    add_paragraph('')
    add_paragraph('高校实验室设备管理系统设计', font_name='黑体', font_size=22,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=20, space_after=40)

    for _ in range(3):
        add_paragraph('')

    add_paragraph('学院:        信息工程学院       ', font_name='宋体', font_size=16,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph('班级:                           ', font_name='宋体', font_size=16,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph('姓名:                           ', font_name='宋体', font_size=16,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph('学号:                           ', font_name='宋体', font_size=16,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)
    add_paragraph('日期:      2026年  6 月  2 日    ', font_name='宋体', font_size=16,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER)

    # 分页
    doc.add_page_break()

    # ==================== 目录 ====================
    add_paragraph('目  录', font_name='黑体', font_size=16, bold=True,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)

    toc_items = [
        ('1. 问题定义和可行性研究', 1),
        ('1.1 问题定义', 2),
        ('1.2 可行性研究', 2),
        ('1.2.1 技术可行性', 3),
        ('1.2.2 经济可行性', 3),
        ('2. 需求分析和概要设计', 1),
        ('2.1 系统角色的功能设计', 2),
        ('2.1.1 普通用户的功能', 3),
        ('2.1.2 实验室管理员的功能', 3),
        ('2.1.3 系统管理员的功能', 3),
        ('2.1.4 访客的功能', 3),
        ('2.2 数据库设计', 2),
        ('2.2.1 用户信息表', 3),
        ('2.2.2 设备信息表', 3),
        ('2.2.3 借用记录表', 3),
        ('2.2.4 维修记录表', 3),
        ('2.3 系统结构设计', 2),
        ('2.3.1 用户管理模块', 3),
        ('2.3.2 设备管理模块', 3),
        ('2.3.3 借用管理模块', 3),
        ('2.3.4 统计报表模块', 3),
        ('3. 模块设计', 1),
        ('3.1 设备借用模块', 2),
        ('3.2 设备管理模块', 2),
        ('4. 系统测试', 1),
        ('4.1 测试目的及方法', 2),
        ('4.2 测试用例', 2),
        ('4.2.1 用户登录等价类划分法测试', 3),
        ('4.2.2 设备借用边界值分析法测试', 3),
    ]

    for item, level in toc_items:
        indent = '    ' * (level - 1)
        add_paragraph(f'{indent}{item}', font_name='宋体', font_size=12, line_spacing=1.8)

    doc.add_page_break()

    # ==================== 正文 ====================

    # ===== 第1章 =====
    add_heading_custom('1. 问题定义和可行性研究', level=1)

    add_heading_custom('1.1 问题定义', level=2)

    add_body('随着高校教学科研活动的日益频繁，实验室设备的数量和种类不断增加。'
             '传统的实验室设备管理方式主要依赖纸质台账和人工登记，存在诸多问题。'
             '首先，设备信息记录分散，查找困难，管理人员往往需要翻阅大量纸质档案才能确认设备的存放位置和使用状态。'
             '其次，设备借用流程繁琐，借用者需要到实验室现场填写纸质申请表，经过多级签字审批后才能领取设备，'
             '整个流程耗时较长，严重影响教学和科研效率。'
             '第三，设备维护记录不完整，设备出现故障后难以追溯历史维修情况，'
             '导致同类故障反复出现，增加了维护成本。'
             '第四，设备利用率统计困难，管理层无法准确掌握各类设备的使用频率和闲置情况，'
             '难以做出科学的采购和调配决策。')

    add_body('针对上述问题，本系统旨在设计一套基于B/S架构的高校实验室设备管理系统，'
             '实现设备信息的数字化管理、借用流程的在线化审批、维护记录的电子化归档以及使用数据的可视化统计，'
             '从而提升实验室设备管理的效率和规范化水平。')

    add_heading_custom('1.2 可行性研究', level=2)

    add_heading_custom('1.2.1 技术可行性', level=3)

    add_body('本系统采用B/S（Browser/Server）架构进行开发，前端使用Vue.js框架构建单页面应用，'
             '后端采用Spring Boot框架提供RESTful API接口，数据库选用MySQL 8.0进行数据存储。'
             '上述技术栈均为当前主流的Web开发技术，拥有成熟的生态系统和丰富的社区资源。'
             'Vue.js框架具有组件化开发、响应式数据绑定等优势，能够有效提升前端开发效率和用户体验。'
             'Spring Boot框架提供了自动配置、依赖注入等特性，简化了后端应用的搭建和部署过程。'
             'MySQL数据库性能稳定、易于维护，完全能够满足本系统的数据存储需求。'
             '此外，开发团队成员在大学课程中已系统学习了上述技术，具备独立完成系统开发的能力。'
             '综合分析，本系统在技术层面具有充分的可行性。')

    add_heading_custom('1.2.2 经济可行性', level=3)

    add_body('从开发成本角度分析，本系统所使用的开发工具和软件均为开源或免费版本。'
             'Vue.js、Spring Boot、MySQL等核心组件均无需支付授权费用。'
             '开发环境使用IntelliJ IDEA社区版和Visual Studio Code，同样免费提供。'
             '系统部署可利用学校现有的服务器资源，无需额外购置硬件设备。'
             '从运维成本角度分析，B/S架构的系统无需在每台客户端安装专用软件，'
             '用户通过浏览器即可访问系统，大大降低了部署和维护的成本。'
             '从效益角度分析，系统上线后能够显著减少管理人员的工作量，'
             '提高设备利用率，减少设备丢失和损坏造成的经济损失。'
             '综合评估，本系统的开发和运营成本较低，预期效益明显，经济可行性充分。')

    doc.add_page_break()

    # ===== 第2章 =====
    add_heading_custom('2. 需求分析和概要设计', level=1)

    add_heading_custom('2.1 系统角色的功能设计', level=2)

    add_body('根据高校实验室设备管理的实际业务需求，本系统将用户划分为四种角色：'
             '普通用户（学生和教师）、实验室管理员、系统管理员和访客。'
             '不同角色拥有不同的系统访问权限和功能操作权限，'
             '通过基于角色的访问控制（RBAC）机制实现权限的精细化管理。'
             '各角色的功能划分如表2-1所示。')

    # 表2-1 角色功能划分表
    add_paragraph('')
    add_paragraph('表2-1 系统角色功能划分表', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table1 = doc.add_table(rows=5, cols=3)
    table1.alignment = WD_TABLE_ALIGNMENT.CENTER
    table1.style = 'Table Grid'

    headers1 = ['角色名称', '功能范围', '主要操作']
    data1 = [
        ['普通用户', '设备查询、借用申请、个人中心', '注册登录、搜索设备、提交借用、查看记录、归还设备'],
        ['实验室管理员', '设备管理、借用审批、维修管理', '设备入库、审核借用、记录维修、设备盘点'],
        ['系统管理员', '系统配置、用户管理、数据统计', '角色权限设置、用户账号管理、生成统计报表'],
        ['访客', '设备信息浏览', '查看设备目录、了解借用规则'],
    ]

    for i, h in enumerate(headers1):
        set_cell_format(table1.rows[0].cells[i], h, bold=True)
    shade_cells(table1.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data1):
        for c, val in enumerate(row_data):
            align = WD_ALIGN_PARAGRAPH.LEFT if c > 0 else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_format(table1.rows[r+1].cells[c], val, alignment=align)

    add_heading_custom('2.1.1 普通用户的功能', level=3)

    add_body('普通用户主要包括在校学生和教职工，是系统的主要使用群体。'
             '该角色的核心功能包括：第一，用户注册与登录，用户通过学号或工号进行注册，'
             '系统验证身份信息后完成账号激活，后续使用账号密码登录系统。'
             '第二，设备信息查询，用户可以按照设备名称、类别、存放位置等条件进行检索，'
             '查看设备的详细信息，包括设备编号、规格型号、当前状态等。'
             '第三，借用申请提交，用户选择需要借用的设备后，填写借用事由、预计归还时间等信息，'
             '系统自动检查设备可用性后将申请提交至管理员审批。'
             '第四，借用记录查看，用户可以查看自己的历史借用记录和当前借用状态。'
             '第五，设备归还，用户在归还设备时确认设备完好情况，系统自动更新设备状态。')

    add_heading_custom('2.1.2 实验室管理员的功能', level=3)

    add_body('实验室管理员负责日常的设备管理和维护工作。'
             '该角色的主要功能包括：第一，设备入库登记，管理员录入新购置设备的基本信息，'
             '包括设备名称、类别、规格型号、购置日期、存放位置等，系统自动生成唯一设备编号。'
             '第二，借用审批管理，管理员查看待审批的借用申请，根据设备当前状态和借用规则决定批准或驳回，'
             '审批结果通过系统消息通知申请人。'
             '第三，设备维修管理，管理员记录设备的故障情况和维修过程，'
             '跟踪维修进度，设备维修完成后更新设备状态为可用。'
             '第四，设备盘点功能，管理员定期对实验室设备进行盘点，'
             '核对系统记录与实际设备的一致性，生成盘点报告。')

    add_heading_custom('2.1.3 系统管理员的功能', level=3)

    add_body('系统管理员拥有系统的最高权限，负责系统的整体配置和用户管理。'
             '主要功能包括：第一，用户账号管理，系统管理员可以创建、修改、禁用或删除用户账号，'
             '为不同用户分配相应的角色权限。'
             '第二，系统参数配置，包括设备类别维护、借用规则设置（最大借用数量、最长借用期限等）、'
             '系统公告发布等。'
             '第三，数据统计与报表，系统管理员可以查看设备使用率、借用频率、故障率等统计数据，'
             '并导出Excel格式的报表，为设备采购和管理决策提供数据支撑。'
             '第四，系统日志管理，查看系统操作日志，监控系统运行状态，及时发现和处理异常情况。')

    add_heading_custom('2.1.4 访客的功能', level=3)

    add_body('访客是指未注册或未登录的系统访问者。'
             '访客可以浏览系统首页展示的设备分类目录和基本信息，'
             '查看实验室的开放时间和借用规则说明，'
             '但无法进行设备查询、借用申请等需要身份验证的操作。'
             '设置访客权限的目的是让更多师生了解实验室设备资源，'
             '引导有需求的用户注册成为正式用户。')

    add_heading_custom('2.2 数据库设计', level=2)

    add_body('数据库设计是系统开发的关键环节，合理的数据库结构能够保证数据的完整性和一致性。'
             '本系统采用MySQL关系型数据库，根据业务需求分析，设计了用户信息表、设备信息表、'
             '借用记录表和维修记录表四张核心数据表。各表之间通过外键建立关联关系，'
             '形成完整的数据模型。')

    add_heading_custom('2.2.1 用户信息表', level=3)

    add_body('用户信息表（t_user）用于存储系统所有用户的基本信息，是系统权限控制的基础。'
             '该表的详细字段设计如表2-2所示。')

    add_paragraph('表2-2 用户信息表（t_user）', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table2 = doc.add_table(rows=9, cols=5)
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER
    table2.style = 'Table Grid'

    headers2 = ['字段名', '数据类型', '长度', '允许空', '说明']
    data2 = [
        ['user_id', 'INT', '11', '否', '用户ID，主键，自增'],
        ['username', 'VARCHAR', '50', '否', '用户名（学号/工号）'],
        ['password', 'VARCHAR', '128', '否', '密码（BCrypt加密存储）'],
        ['real_name', 'VARCHAR', '30', '否', '真实姓名'],
        ['role', 'TINYINT', '1', '否', '角色（0访客/1用户/2管理员/3超管）'],
        ['department', 'VARCHAR', '50', '是', '所属院系'],
        ['phone', 'VARCHAR', '11', '是', '联系电话'],
        ['create_time', 'DATETIME', '-', '否', '注册时间'],
    ]

    for i, h in enumerate(headers2):
        set_cell_format(table2.rows[0].cells[i], h, bold=True)
    shade_cells(table2.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data2):
        for c, val in enumerate(row_data):
            set_cell_format(table2.rows[r+1].cells[c], val)

    add_heading_custom('2.2.2 设备信息表', level=3)

    add_body('设备信息表（t_equipment）用于存储实验室所有设备的详细信息，是系统的核心数据表。'
             '该表的详细字段设计如表2-3所示。')

    add_paragraph('表2-3 设备信息表（t_equipment）', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table3 = doc.add_table(rows=11, cols=5)
    table3.alignment = WD_TABLE_ALIGNMENT.CENTER
    table3.style = 'Table Grid'

    headers3 = ['字段名', '数据类型', '长度', '允许空', '说明']
    data3 = [
        ['equip_id', 'INT', '11', '否', '设备ID，主键，自增'],
        ['equip_code', 'VARCHAR', '30', '否', '设备编号（唯一）'],
        ['equip_name', 'VARCHAR', '100', '否', '设备名称'],
        ['category', 'VARCHAR', '50', '否', '设备类别'],
        ['specification', 'VARCHAR', '200', '是', '规格型号'],
        ['purchase_date', 'DATE', '-', '是', '购置日期'],
        ['location', 'VARCHAR', '100', '否', '存放位置'],
        ['status', 'TINYINT', '1', '否', '状态（0闲置/1在用/2维修/3报废）'],
        ['description', 'TEXT', '-', '是', '设备描述'],
        ['create_time', 'DATETIME', '-', '否', '入库时间'],
    ]

    for i, h in enumerate(headers3):
        set_cell_format(table3.rows[0].cells[i], h, bold=True)
    shade_cells(table3.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data3):
        for c, val in enumerate(row_data):
            set_cell_format(table3.rows[r+1].cells[c], val)

    add_heading_custom('2.2.3 借用记录表', level=3)

    add_body('借用记录表（t_borrow）用于记录设备的借用和归还信息，是追踪设备流转情况的核心表。'
             '该表通过外键与用户信息表和设备信息表关联，详细字段设计如表2-4所示。')

    add_paragraph('表2-4 借用记录表（t_borrow）', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table4 = doc.add_table(rows=10, cols=5)
    table4.alignment = WD_TABLE_ALIGNMENT.CENTER
    table4.style = 'Table Grid'

    headers4 = ['字段名', '数据类型', '长度', '允许空', '说明']
    data4 = [
        ['borrow_id', 'INT', '11', '否', '借用记录ID，主键，自增'],
        ['user_id', 'INT', '11', '否', '借用者ID，外键关联t_user'],
        ['equip_id', 'INT', '11', '否', '设备ID，外键关联t_equipment'],
        ['borrow_reason', 'VARCHAR', '500', '否', '借用事由'],
        ['borrow_date', 'DATETIME', '-', '否', '借用时间'],
        ['expected_return', 'DATE', '-', '否', '预计归还日期'],
        ['actual_return', 'DATETIME', '-', '是', '实际归还时间'],
        ['status', 'TINYINT', '1', '否', '状态（0待审批/1已批准/2已驳回/3已归还）'],
        ['approve_id', 'INT', '11', '是', '审批人ID，外键关联t_user'],
    ]

    for i, h in enumerate(headers4):
        set_cell_format(table4.rows[0].cells[i], h, bold=True)
    shade_cells(table4.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data4):
        for c, val in enumerate(row_data):
            set_cell_format(table4.rows[r+1].cells[c], val)

    add_heading_custom('2.2.4 维修记录表', level=3)

    add_body('维修记录表（t_repair）用于记录设备的维修保养信息，便于追踪设备的维护历史。'
             '该表的详细字段设计如表2-5所示。')

    add_paragraph('表2-5 维修记录表（t_repair）', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table5 = doc.add_table(rows=9, cols=5)
    table5.alignment = WD_TABLE_ALIGNMENT.CENTER
    table5.style = 'Table Grid'

    headers5 = ['字段名', '数据类型', '长度', '允许空', '说明']
    data5 = [
        ['repair_id', 'INT', '11', '否', '维修记录ID，主键，自增'],
        ['equip_id', 'INT', '11', '否', '设备ID，外键关联t_equipment'],
        ['fault_desc', 'TEXT', '-', '否', '故障描述'],
        ['repair_content', 'TEXT', '-', '是', '维修内容'],
        ['repair_date', 'DATE', '-', '否', '维修日期'],
        ['completion_date', 'DATE', '-', '是', '完成日期'],
        ['cost', 'DECIMAL', '(10,2)', '是', '维修费用'],
        ['repair_person', 'VARCHAR', '30', '否', '维修人员'],
    ]

    for i, h in enumerate(headers5):
        set_cell_format(table5.rows[0].cells[i], h, bold=True)
    shade_cells(table5.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data5):
        for c, val in enumerate(row_data):
            set_cell_format(table5.rows[r+1].cells[c], val)

    add_heading_custom('2.3 系统结构设计', level=2)

    add_body('本系统采用分层架构设计思想，将系统划分为表示层、业务逻辑层和数据访问层三个层次。'
             '表示层负责用户界面的展示和交互，业务逻辑层处理核心业务规则，数据访问层负责数据库的操作。'
             '各层之间通过定义良好的接口进行通信，实现了高内聚、低耦合的设计目标。'
             '系统总体架构如图2-1所示。')

    add_image(img_paths[0], width=Inches(5.2))

    add_body('根据功能需求分析，系统划分为四个核心功能模块，各模块之间相互协作，共同完成系统的业务功能。'
             '系统的用例图如图2-2所示，清晰展示了各角色与系统功能之间的交互关系。')

    add_image(img_paths[1], width=Inches(5.0))

    add_heading_custom('2.3.1 用户管理模块', level=3)

    add_body('用户管理模块负责系统用户的全生命周期管理，包括用户注册、登录认证、个人信息维护和权限控制等功能。'
             '该模块采用Spring Security框架实现身份认证和授权，支持基于JWT（JSON Web Token）的无状态认证机制。'
             '用户登录成功后，服务器生成JWT令牌返回给客户端，'
             '客户端在后续请求中携带该令牌进行身份验证，无需服务器维护会话状态，'
             '提高了系统的可扩展性和性能。')

    add_heading_custom('2.3.2 设备管理模块', level=3)

    add_body('设备管理模块是系统的核心模块之一，负责设备信息的增删改查和状态管理。'
             '管理员可以通过该模块完成设备的入库登记、信息修改、状态变更和报废处理等操作。'
             '模块采用分页查询和多条件组合检索技术，支持按设备名称、类别、状态、存放位置等条件进行筛选，'
             '满足不同场景下的查询需求。设备状态采用有限状态机模型进行管理，'
             '确保设备状态转换的合法性和一致性。')

    add_heading_custom('2.3.3 借用管理模块', level=3)

    add_body('借用管理模块实现了设备借用流程的电子化管理，覆盖了从申请提交到归还确认的完整业务流程。'
             '用户提交借用申请后，系统自动检查设备可用性和用户借用资格（是否存在逾期未还记录等），'
             '符合条件的申请进入审批队列。管理员审批通过后，系统自动更新设备状态为"在用"，'
             '并记录借用信息。归还时，管理员确认设备完好后完成归还操作，设备状态恢复为"闲置"。')

    add_heading_custom('2.3.4 统计报表模块', level=3)

    add_body('统计报表模块为管理层提供数据可视化和报表导出功能。'
             '该模块基于ECharts图表库实现数据的可视化展示，支持柱状图、折线图、饼图等多种图表类型。'
             '主要统计指标包括：设备分类统计、借用频率排行、设备利用率趋势、故障率分析等。'
             '报表支持按时间段筛选，并可导出为Excel文件，方便管理人员进行离线分析和存档。')

    doc.add_page_break()

    # ===== 第3章 =====
    add_heading_custom('3. 模块设计', level=1)

    add_heading_custom('3.1 设备借用模块', level=2)

    add_body('设备借用模块是系统中业务逻辑最为复杂的模块，涉及用户、设备和管理员三方的交互。'
             '该模块的程序流程设计需要考虑多种场景和异常情况，确保借用流程的完整性和数据的一致性。'
             '设备借用的详细流程如图3-1所示。')

    add_image(img_paths[2], width=Inches(4.5))

    add_body('从流程图可以看出，设备借用流程主要包括以下关键步骤：'
             '第一步，用户登录系统后进入设备浏览页面，通过搜索或分类浏览找到目标设备。'
             '第二步，系统检查设备当前状态是否为"闲置"，若设备不可用则提示用户选择其他设备。'
             '第三步，用户填写借用申请表，包括借用事由和预计归还时间。'
             '第四步，管理员收到审批通知后，根据设备情况和借用规则决定是否批准。'
             '第五步，审批通过后，用户到实验室领取设备，系统记录领取时间。'
             '第六步，用户归还设备时，管理员检查设备完好情况，确认无误后完成归还操作。'
             '若设备存在损坏，则进入维修流程，由借用者承担相应责任。')

    add_body('在程序实现上，借用申请提交采用事务控制，确保设备状态更新和借用记录创建的原子性。'
             '审批操作使用乐观锁机制，防止多个管理员同时审批同一申请导致的数据冲突。'
             '系统还实现了借用到期提醒功能，通过定时任务扫描即将到期的借用记录，'
             '提前通过系统消息和邮件通知借用者及时归还。')

    add_heading_custom('3.2 设备管理模块', level=2)

    add_body('设备管理模块负责设备信息的全生命周期管理，包括设备入库、信息维护、状态管理和报废处理等操作。'
             '该模块的程序流程如图3-2所示。')

    add_image(img_paths[3], width=Inches(4.5))

    add_body('设备管理模块的设计遵循了状态驱动的原则。设备在其生命周期中会经历"闲置"、"在用"、'
             '"维修"和"报废"四种状态，各状态之间的转换由特定的业务事件触发。'
             '例如，借用审批通过触发"闲置"到"在用"的状态转换，'
             '归还操作触发"在用"到"闲置"的状态转换。'
             '系统通过状态机引擎确保状态转换的合法性，防止出现非法状态（如报废设备被借用等）。')

    add_body('设备入库时，系统根据设备类别和入库时间自动生成唯一编号，'
             '编号规则为"类别缩写+年月+序号"，如"SYB-202606-001"表示2026年6月入库的第一台示波器。'
             '设备信息支持批量导入功能，管理员可以通过Excel模板批量录入设备信息，'
             '提高入库效率。设备报废需要经过审批流程，防止误操作导致设备被错误报废。')

    doc.add_page_break()

    # ===== 第4章 =====
    add_heading_custom('4. 系统测试', level=1)

    add_heading_custom('4.1 测试目的及方法', level=2)

    add_body('系统测试是软件开发过程中不可或缺的环节，其目的是验证系统是否满足需求规格说明书中定义的功能和性能要求，'
             '发现并修复潜在的缺陷，确保系统上线后的稳定性和可靠性。'
             '本系统的测试工作主要采用以下方法：')

    add_body('黑盒测试方法：不关注系统内部的代码实现，仅从用户角度验证系统输入和输出是否符合预期。'
             '本系统主要采用等价类划分法和边界值分析法两种黑盒测试技术。'
             '等价类划分法将输入数据划分为若干等价类，从每个等价类中选取代表性数据作为测试用例，'
             '以较少的测试用例达到较好的测试覆盖。'
             '边界值分析法重点关注输入数据的边界条件，因为在边界处最容易出现程序错误。')

    add_body('功能测试方法：针对系统的每个功能模块编写测试用例，验证功能的正确性和完整性。'
             '测试用例覆盖了用户注册登录、设备查询、借用申请、审批管理、设备归还等核心业务流程。'
             '性能测试方法：使用JMeter工具模拟多用户并发访问，测试系统在高负载下的响应时间和吞吐量，'
             '确保系统能够满足实际使用场景的性能需求。')

    add_heading_custom('4.2 测试用例', level=2)

    add_heading_custom('4.2.1 用户登录等价类划分法测试', level=3)

    add_body('用户登录功能是系统的入口，其正确性直接影响系统的安全性和用户体验。'
             '针对登录功能的输入参数（用户名和密码），采用等价类划分法设计测试用例。'
             '将用户名和密码的输入分别划分为有效等价类和无效等价类，具体测试用例如表4-1所示。')

    add_paragraph('表4-1 用户登录等价类划分测试用例', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table6 = doc.add_table(rows=7, cols=5)
    table6.alignment = WD_TABLE_ALIGNMENT.CENTER
    table6.style = 'Table Grid'

    headers6 = ['测试编号', '测试数据', '等价类', '预期结果', '实际结果']
    data6 = [
        ['TC-01', '用户名:2024001 密码:abc123', '有效等价类', '登录成功，跳转首页', '通过'],
        ['TC-02', '用户名:空 密码:abc123', '无效等价类（用户名为空）', '提示"请输入用户名"', '通过'],
        ['TC-03', '用户名:2024001 密码:空', '无效等价类（密码为空）', '提示"请输入密码"', '通过'],
        ['TC-04', '用户名:9999999 密码:abc123', '无效等价类（用户不存在）', '提示"用户名或密码错误"', '通过'],
        ['TC-05', '用户名:2024001 密码:wrong', '无效等价类（密码错误）', '提示"用户名或密码错误"', '通过'],
        ['TC-06', '用户名:空 密码:空', '无效等价类（均为空）', '提示"请输入用户名"', '通过'],
    ]

    for i, h in enumerate(headers6):
        set_cell_format(table6.rows[0].cells[i], h, bold=True)
    shade_cells(table6.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data6):
        for c, val in enumerate(row_data):
            align = WD_ALIGN_PARAGRAPH.LEFT if c in [1, 2, 3] else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_format(table6.rows[r+1].cells[c], val, alignment=align)

    add_heading_custom('4.2.2 设备借用边界值分析法测试', level=3)

    add_body('设备借用功能涉及多个输入参数的边界条件，如借用天数、借用数量等。'
             '采用边界值分析法，针对借用天数（系统限制1-30天）和借用数量（系统限制1-5台）的边界值设计测试用例。'
             '具体测试用例如表4-2所示。')

    add_paragraph('表4-2 设备借用边界值分析测试用例', font_name='宋体', font_size=10.5,
                  alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=6)

    table7 = doc.add_table(rows=8, cols=5)
    table7.alignment = WD_TABLE_ALIGNMENT.CENTER
    table7.style = 'Table Grid'

    headers7 = ['测试编号', '测试数据', '边界条件', '预期结果', '实际结果']
    data7 = [
        ['TC-07', '借用天数:1天', '最小边界值', '申请成功', '通过'],
        ['TC-08', '借用天数:30天', '最大边界值', '申请成功', '通过'],
        ['TC-09', '借用天数:0天', '最小边界值-1', '提示"借用天数不能为0"', '通过'],
        ['TC-10', '借用天数:31天', '最大边界值+1', '提示"借用天数不能超过30天"', '通过'],
        ['TC-11', '借用数量:1台', '最小边界值', '申请成功', '通过'],
        ['TC-12', '借用数量:5台', '最大边界值', '申请成功', '通过'],
        ['TC-13', '借用数量:6台', '最大边界值+1', '提示"最多借用5台设备"', '通过'],
    ]

    for i, h in enumerate(headers7):
        set_cell_format(table7.rows[0].cells[i], h, bold=True)
    shade_cells(table7.rows[0], 'D9E2F3')

    for r, row_data in enumerate(data7):
        for c, val in enumerate(row_data):
            align = WD_ALIGN_PARAGRAPH.LEFT if c in [1, 2, 3] else WD_ALIGN_PARAGRAPH.CENTER
            set_cell_format(table7.rows[r+1].cells[c], val, alignment=align)

    add_body('通过以上测试用例的执行，系统的用户登录和设备借用功能均通过了测试验证，'
             '各测试用例的实际结果与预期结果一致。测试结果表明，系统的核心功能实现正确，'
             '能够满足需求规格说明书中的功能要求。')

    # ==================== 保存文档 ====================
    output_path = os.path.join(OUTPUT_DIR, "高校实验室设备管理系统设计.docx")
    doc.save(output_path)
    print(f"\n文档已保存: {output_path}")
    return output_path


if __name__ == '__main__':
    print("=" * 50)
    print("开始生成《高校实验室设备管理系统设计》论文")
    print("=" * 50)

    # 生成图片
    img_paths = generate_all_images()

    # 生成Word文档
    print("\n正在生成Word文档...")
    output = create_word_document(img_paths)

    print("\n" + "=" * 50)
    print("论文生成完成！")
    print(f"文件位置: {output}")
    print("=" * 50)
