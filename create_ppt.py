#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
前端开发工作述职报告 PPT 生成脚本
商务风格设计
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml

# 创建演示文稿
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# 商务配色方案
PRIMARY_COLOR = RGBColor(0, 82, 147)      # 深蓝色 - 主色
SECONDARY_COLOR = RGBColor(0, 120, 200)   # 亮蓝色 - 辅助色
ACCENT_COLOR = RGBColor(255, 152, 0)      # 橙色 - 强调色
DARK_TEXT = RGBColor(51, 51, 51)          # 深灰色文字
LIGHT_TEXT = RGBColor(255, 255, 255)      # 白色文字
BG_LIGHT = RGBColor(245, 248, 250)        # 浅灰背景

def add_gradient_background(slide, color1, color2):
    """添加渐变背景"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color1

def add_solid_background(slide, color):
    """添加纯色背景"""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_decorative_bar(slide, top=0, height=0.15, color=PRIMARY_COLOR):
    """添加装饰条"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(top),
        prs.slide_width, Inches(height)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def add_bottom_bar(slide):
    """添加底部装饰条"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(7.2),
        prs.slide_width, Inches(0.3)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY_COLOR
    shape.line.fill.background()

def add_side_accent(slide, color=ACCENT_COLOR):
    """添加侧边强调条"""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        Inches(0.15), prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def set_text_frame_style(text_frame, font_size=18, font_color=DARK_TEXT, bold=False, align=PP_ALIGN.LEFT):
    """设置文本框样式"""
    for paragraph in text_frame.paragraphs:
        paragraph.alignment = align
        for run in paragraph.runs:
            run.font.size = Pt(font_size)
            run.font.color.rgb = font_color
            run.font.bold = bold
            run.font.name = "微软雅黑"

def add_title_text(slide, text, left, top, width, height, font_size=44, color=LIGHT_TEXT, bold=True, align=PP_ALIGN.CENTER):
    """添加标题文本"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.name = "微软雅黑"
    return textbox

def add_bullet_text(slide, items, left, top, width, height, font_size=20, color=DARK_TEXT):
    """添加项目符号列表"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.level = 0
        p.space_before = Pt(12)
        p.space_after = Pt(8)
        run = p.add_run()
        run.text = "● " + item
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = "微软雅黑"
    return textbox

def add_sub_bullet_text(slide, main_item, sub_items, left, top, width, height, font_size=18, color=DARK_TEXT):
    """添加带子项的项目符号列表"""
    textbox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = textbox.text_frame
    tf.word_wrap = True
    
    # 主项
    p = tf.paragraphs[0]
    p.space_before = Pt(8)
    p.space_after = Pt(4)
    run = p.add_run()
    run.text = "● " + main_item
    run.font.size = Pt(font_size + 2)
    run.font.color.rgb = PRIMARY_COLOR
    run.font.bold = True
    run.font.name = "微软雅黑"
    
    # 子项
    for item in sub_items:
        p = tf.add_paragraph()
        p.level = 1
        p.space_before = Pt(6)
        p.space_after = Pt(4)
        run = p.add_run()
        run.text = "    ○ " + item
        run.font.size = Pt(font_size)
        run.font.color.rgb = color
        run.font.name = "微软雅黑"
    return textbox

# ========== 幻灯片1：封面页 ==========
slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # 空白布局

# 深蓝色背景
add_solid_background(slide1, PRIMARY_COLOR)

# 顶部装饰线
shape = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(1.8), Inches(9.333), Inches(0.02))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 主标题
add_title_text(slide1, "前端开发工作述职报告", 0.5, 2.2, 12.333, 1, font_size=48, color=LIGHT_TEXT, bold=True)

# 副标题
add_title_text(slide1, "—— 聚焦架构升级与技术赋能，驱动业务高效迭代", 0.5, 3.3, 12.333, 0.8, font_size=24, color=RGBColor(200, 220, 240), bold=False)

# 底部装饰线
shape = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(2), Inches(5.2), Inches(9.333), Inches(0.02))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 汇报人信息
add_title_text(slide1, "汇报人：[你的姓名]", 0.5, 5.5, 12.333, 0.5, font_size=20, color=RGBColor(180, 200, 220), bold=False)
add_title_text(slide1, "日期：2025年1月18日", 0.5, 6.0, 12.333, 0.5, font_size=18, color=RGBColor(180, 200, 220), bold=False)

# ========== 幻灯片2：目录概览 ==========
slide2 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide2, BG_LIGHT)
add_side_accent(slide2, PRIMARY_COLOR)
add_bottom_bar(slide2)

# 标题
add_title_text(slide2, "目录概览", 0.8, 0.5, 11, 0.8, font_size=40, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 目录项
contents = [
    ("01", "工作概述与核心成果"),
    ("02", "重点成果展示"),
    ("03", "下半年工作规划"),
    ("04", "总结与展望")
]

for i, (num, title) in enumerate(contents):
    y_pos = 2.0 + i * 1.2
    # 序号
    add_title_text(slide2, num, 1.5, y_pos, 1, 0.8, font_size=36, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)
    # 标题
    add_title_text(slide2, title, 2.8, y_pos + 0.1, 8, 0.6, font_size=26, color=DARK_TEXT, bold=False, align=PP_ALIGN.LEFT)

# ========== 幻灯片3：工作概述与核心职责 ==========
slide3 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide3, BG_LIGHT)
add_side_accent(slide3, PRIMARY_COLOR)
add_bottom_bar(slide3)

# 标题
add_title_text(slide3, "一、工作概述与核心职责", 0.8, 0.5, 11, 0.8, font_size=36, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 内容卡片
responsibilities = [
    ("模块化开发", "负责组织管理模块（org-manage）模块化封装与系统集成"),
    ("业务系统开发", "推进财税、兑现等核心业务系统前端开发与优化"),
    ("技术赋能", "聚焦架构升级、性能优化与团队技术赋能")
]

for i, (title, desc) in enumerate(responsibilities):
    x_pos = 0.8 + i * 4
    # 卡片背景
    card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x_pos), Inches(2), Inches(3.8), Inches(4.5))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(255, 255, 255)
    card.line.color.rgb = RGBColor(220, 220, 220)
    
    # 顶部装饰
    top_bar = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x_pos), Inches(2), Inches(3.8), Inches(0.15))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = SECONDARY_COLOR
    top_bar.line.fill.background()
    
    # 图标区域（用数字代替）
    num_box = slide3.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x_pos + 1.4), Inches(2.5), Inches(1), Inches(1))
    num_box.fill.solid()
    num_box.fill.fore_color.rgb = PRIMARY_COLOR
    num_box.line.fill.background()
    add_title_text(slide3, str(i + 1), x_pos + 1.4, 2.65, 1, 0.7, font_size=32, color=LIGHT_TEXT, bold=True)
    
    # 标题
    add_title_text(slide3, title, x_pos + 0.2, 3.7, 3.4, 0.6, font_size=22, color=PRIMARY_COLOR, bold=True)
    
    # 描述
    add_title_text(slide3, desc, x_pos + 0.2, 4.4, 3.4, 2, font_size=16, color=DARK_TEXT, bold=False)

# ========== 幻灯片4：重点成果展示（1）==========
slide4 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide4, BG_LIGHT)
add_side_accent(slide4, PRIMARY_COLOR)
add_bottom_bar(slide4)

# 标题
add_title_text(slide4, "二、重点成果展示（1）", 0.8, 0.4, 11, 0.6, font_size=32, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)
add_title_text(slide4, "模块化架构落地", 0.8, 0.95, 11, 0.5, font_size=24, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 主要内容
add_title_text(slide4, "Git子模块方案设计与实施", 1, 2, 11, 0.6, font_size=24, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)

achievements = [
    "实现组织权限模块独立封装，支持多系统「开箱即用」",
    "已成功集成于框架项目与线索项目，降低对接成本",
    "推动前端架构向模块化、标准化演进"
]

add_bullet_text(slide4, achievements, 1, 2.7, 11, 3.5, font_size=22, color=DARK_TEXT)

# 右侧装饰图形
dec_shape = slide4.shapes.add_shape(MSO_SHAPE.HEXAGON, Inches(10.5), Inches(4), Inches(2), Inches(2))
dec_shape.fill.solid()
dec_shape.fill.fore_color.rgb = RGBColor(0, 82, 147)
dec_shape.fill.fore_color.brightness = 0.8
dec_shape.line.fill.background()

# ========== 幻灯片5：重点成果展示（2）==========
slide5 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide5, BG_LIGHT)
add_side_accent(slide5, PRIMARY_COLOR)
add_bottom_bar(slide5)

# 标题
add_title_text(slide5, "二、重点成果展示（2）", 0.8, 0.4, 11, 0.6, font_size=32, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)
add_title_text(slide5, "技术攻坚与效率提升", 0.8, 0.95, 11, 0.5, font_size=24, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 三列内容
tech_items = [
    ("权限路由自动同步机制", "开发addPermissionsToRoutes函数，杜绝权限配置错误"),
    ("API动态路径替换方案", "支持多环境部署，提升系统灵活性"),
    ("可复用组件封装", "「人员选择组件」实现跨场景复用，提升开发效率")
]

for i, (title, desc) in enumerate(tech_items):
    x_pos = 0.8 + i * 4
    # 卡片
    card = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x_pos), Inches(2), Inches(3.8), Inches(4.5))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(255, 255, 255)
    card.line.color.rgb = RGBColor(220, 220, 220)
    
    # 图标圆
    icon_circle = slide5.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x_pos + 1.2), Inches(2.3), Inches(1.4), Inches(1.4))
    icon_circle.fill.solid()
    icon_circle.fill.fore_color.rgb = SECONDARY_COLOR
    icon_circle.line.fill.background()
    
    # 图标文字
    icons = ["⚙️", "🔄", "📦"]
    add_title_text(slide5, icons[i], x_pos + 1.2, 2.6, 1.4, 1, font_size=36, color=LIGHT_TEXT, bold=False)
    
    # 标题
    add_title_text(slide5, title, x_pos + 0.2, 4, 3.4, 0.8, font_size=18, color=PRIMARY_COLOR, bold=True)
    
    # 描述
    add_title_text(slide5, desc, x_pos + 0.2, 4.8, 3.4, 1.5, font_size=14, color=DARK_TEXT, bold=False)

# ========== 幻灯片6：重点成果展示（3）==========
slide6 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide6, BG_LIGHT)
add_side_accent(slide6, PRIMARY_COLOR)
add_bottom_bar(slide6)

# 标题
add_title_text(slide6, "二、重点成果展示（3）", 0.8, 0.4, 11, 0.6, font_size=32, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)
add_title_text(slide6, "规范建设与知识沉淀", 0.8, 0.95, 11, 0.5, font_size=24, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide6.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 内容
standards = [
    "输出《组织管理模块开发复盘文档》",
    "推动Vuexy + TypeScript + Vuetify规范全面落地",
    "组织内部技术分享，提升团队整体开发能力"
]

for i, item in enumerate(standards):
    y_pos = 2.2 + i * 1.5
    # 左侧装饰圆
    circle = slide6.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1), Inches(y_pos + 0.1), Inches(0.6), Inches(0.6))
    circle.fill.solid()
    circle.fill.fore_color.rgb = SECONDARY_COLOR
    circle.line.fill.background()
    add_title_text(slide6, str(i + 1), 1, y_pos + 0.18, 0.6, 0.5, font_size=20, color=LIGHT_TEXT, bold=True)
    
    # 内容条
    bar = slide6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.8), Inches(y_pos), Inches(10), Inches(0.9))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(255, 255, 255)
    bar.line.color.rgb = RGBColor(220, 220, 220)
    
    add_title_text(slide6, item, 2, y_pos + 0.2, 9.5, 0.6, font_size=22, color=DARK_TEXT, bold=False, align=PP_ALIGN.LEFT)

# ========== 幻灯片7：下半年工作规划（1）==========
slide7 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide7, BG_LIGHT)
add_side_accent(slide7, PRIMARY_COLOR)
add_bottom_bar(slide7)

# 标题
add_title_text(slide7, "三、下半年工作规划（1）", 0.8, 0.4, 11, 0.6, font_size=32, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)
add_title_text(slide7, "系统重构与架构升级", 0.8, 0.95, 11, 0.5, font_size=24, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide7.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 目标
goal_box = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2), Inches(11.7), Inches(1))
goal_box.fill.solid()
goal_box.fill.fore_color.rgb = PRIMARY_COLOR
goal_box.line.fill.background()
add_title_text(slide7, "🎯 目标：提升系统可维护性、扩展性与复用性", 1, 2.25, 11.2, 0.6, font_size=22, color=LIGHT_TEXT, bold=True, align=PP_ALIGN.LEFT)

# 路径
add_title_text(slide7, "📍 实施路径：", 1, 3.3, 11, 0.5, font_size=20, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)

paths = [
    "基于Vue 3 + TypeScript + Vuetify统一技术栈",
    "深化Vuexy模块化，落实状态分层与组件解耦",
    "输出标准化模块模板与集成指南"
]

add_bullet_text(slide7, paths, 1.2, 3.9, 11, 2.5, font_size=20, color=DARK_TEXT)

# ========== 幻灯片8：下半年工作规划（2）==========
slide8 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide8, BG_LIGHT)
add_side_accent(slide8, PRIMARY_COLOR)
add_bottom_bar(slide8)

# 标题
add_title_text(slide8, "三、下半年工作规划（2）", 0.8, 0.4, 11, 0.6, font_size=32, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)
add_title_text(slide8, "技术赋能与产品思维提升", 0.8, 0.95, 11, 0.5, font_size=24, color=ACCENT_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 左侧卡片 - 技术分享
card1 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2), Inches(5.8), Inches(4.5))
card1.fill.solid()
card1.fill.fore_color.rgb = RGBColor(255, 255, 255)
card1.line.color.rgb = RGBColor(220, 220, 220)

top_bar1 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2), Inches(5.8), Inches(0.8))
top_bar1.fill.solid()
top_bar1.fill.fore_color.rgb = SECONDARY_COLOR
top_bar1.line.fill.background()

add_title_text(slide8, "📚 技术分享体系化", 1, 2.15, 5.4, 0.6, font_size=22, color=LIGHT_TEXT, bold=True, align=PP_ALIGN.LEFT)

share_items = ["定期组织专题分享", "输出系列实践指南"]
add_bullet_text(slide8, share_items, 1.2, 3.2, 5.2, 2, font_size=18, color=DARK_TEXT)

# 右侧卡片 - 用户体验
card2 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.9), Inches(2), Inches(5.8), Inches(4.5))
card2.fill.solid()
card2.fill.fore_color.rgb = RGBColor(255, 255, 255)
card2.line.color.rgb = RGBColor(220, 220, 220)

top_bar2 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.9), Inches(2), Inches(5.8), Inches(0.8))
top_bar2.fill.solid()
top_bar2.fill.fore_color.rgb = ACCENT_COLOR
top_bar2.line.fill.background()

add_title_text(slide8, "💡 用户体验驱动开发", 7.1, 2.15, 5.4, 0.6, font_size=22, color=LIGHT_TEXT, bold=True, align=PP_ALIGN.LEFT)

ux_items = ["学习产品与交互理论", "参与需求评审，提出优化建议", "推动系统从「可用」到「易用」体验升级"]
add_bullet_text(slide8, ux_items, 7.3, 3.2, 5.2, 2.5, font_size=18, color=DARK_TEXT)

# ========== 幻灯片9：总结与展望 ==========
slide9 = prs.slides.add_slide(prs.slide_layouts[6])
add_solid_background(slide9, BG_LIGHT)
add_side_accent(slide9, PRIMARY_COLOR)
add_bottom_bar(slide9)

# 标题
add_title_text(slide9, "四、总结与展望", 0.8, 0.5, 11, 0.8, font_size=36, color=PRIMARY_COLOR, bold=True, align=PP_ALIGN.LEFT)

# 分割线
shape = slide9.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.3), Inches(2), Inches(0.05))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 三个时间段
timeline_items = [
    ("过去半年", "完成业务迭代，推进模块化落地，建设开发规范", SECONDARY_COLOR),
    ("未来半年", "持续聚焦架构重构、技术赋能与体验优化", PRIMARY_COLOR),
    ("愿景", "为业务高效迭代与用户体验提升提供坚实技术支撑", ACCENT_COLOR)
]

for i, (period, content, color) in enumerate(timeline_items):
    y_pos = 2 + i * 1.6
    
    # 时间标签
    label = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(y_pos), Inches(2), Inches(0.7))
    label.fill.solid()
    label.fill.fore_color.rgb = color
    label.line.fill.background()
    add_title_text(slide9, period, 1, y_pos + 0.12, 2, 0.5, font_size=18, color=LIGHT_TEXT, bold=True)
    
    # 内容
    content_box = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.2), Inches(y_pos), Inches(9.3), Inches(0.7))
    content_box.fill.solid()
    content_box.fill.fore_color.rgb = RGBColor(255, 255, 255)
    content_box.line.color.rgb = RGBColor(220, 220, 220)
    add_title_text(slide9, content, 3.4, y_pos + 0.12, 9, 0.5, font_size=16, color=DARK_TEXT, bold=False, align=PP_ALIGN.LEFT)

# ========== 幻灯片10：致谢页 ==========
slide10 = prs.slides.add_slide(prs.slide_layouts[6])

# 深蓝色背景
add_solid_background(slide10, PRIMARY_COLOR)

# 装饰圆形
circle1 = slide10.shapes.add_shape(MSO_SHAPE.OVAL, Inches(-2), Inches(-2), Inches(6), Inches(6))
circle1.fill.solid()
circle1.fill.fore_color.rgb = RGBColor(0, 100, 170)
circle1.line.fill.background()

circle2 = slide10.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10), Inches(4), Inches(5), Inches(5))
circle2.fill.solid()
circle2.fill.fore_color.rgb = RGBColor(0, 100, 170)
circle2.line.fill.background()

# 主文字
add_title_text(slide10, "感谢聆听与支持！", 0.5, 2.8, 12.333, 1, font_size=48, color=LIGHT_TEXT, bold=True)

# 副文字
add_title_text(slide10, "欢迎交流与指导！", 0.5, 4.2, 12.333, 0.8, font_size=28, color=RGBColor(200, 220, 240), bold=False)

# 底部装饰线
shape = slide10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4), Inches(5.5), Inches(5.333), Inches(0.03))
shape.fill.solid()
shape.fill.fore_color.rgb = ACCENT_COLOR
shape.line.fill.background()

# 保存文件
output_path = "/workspace/前端开发工作述职报告.pptx"
prs.save(output_path)
print(f"PPT已成功生成：{output_path}")
