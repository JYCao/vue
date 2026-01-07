#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
前端开发工作述职报告 PPT 生成脚本
生成商务风格的演示文稿
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml

# 商务配色方案
COLORS = {
    'primary': RGBColor(0x1E, 0x40, 0x7B),      # 深蓝色 - 主色
    'secondary': RGBColor(0x2C, 0x5A, 0xA0),   # 中蓝色
    'accent': RGBColor(0x00, 0x9E, 0xDB),       # 亮蓝色 - 强调色
    'dark': RGBColor(0x2D, 0x2D, 0x2D),         # 深灰色 - 正文
    'light': RGBColor(0x66, 0x66, 0x66),        # 浅灰色 - 次要文字
    'white': RGBColor(0xFF, 0xFF, 0xFF),        # 白色
    'bg_light': RGBColor(0xF5, 0xF7, 0xFA),     # 浅背景色
    'green': RGBColor(0x28, 0xA7, 0x45),        # 绿色 - 成果
    'orange': RGBColor(0xF5, 0x7C, 0x00),       # 橙色 - 规划
}


def add_title_slide(prs):
    """添加封面页"""
    slide_layout = prs.slide_layouts[6]  # 空白布局
    slide = prs.slides.add_slide(slide_layout)
    
    # 添加背景色块（左侧装饰条）
    left_bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 
        Inches(0), Inches(0), 
        Inches(0.3), Inches(7.5)
    )
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = COLORS['primary']
    left_bar.line.fill.background()
    
    # 添加顶部装饰线
    top_line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.3), Inches(2.2),
        Inches(9.7), Inches(0.05)
    )
    top_line.fill.solid()
    top_line.fill.fore_color.rgb = COLORS['accent']
    top_line.line.fill.background()
    
    # 主标题
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(2.5), Inches(8.4), Inches(1))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = "前端开发工作述职报告"
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    p.alignment = PP_ALIGN.LEFT
    
    # 副标题
    subtitle_box = slide.shapes.add_textbox(Inches(0.8), Inches(3.6), Inches(8.4), Inches(0.6))
    tf = subtitle_box.text_frame
    p = tf.paragraphs[0]
    p.text = "架构升级 · 模块解耦 · 性能提升 · 团队赋能"
    p.font.size = Pt(20)
    p.font.color.rgb = COLORS['light']
    p.alignment = PP_ALIGN.LEFT
    
    # 底部信息
    info_box = slide.shapes.add_textbox(Inches(0.8), Inches(5.8), Inches(8.4), Inches(1))
    tf = info_box.text_frame
    p = tf.paragraphs[0]
    p.text = "2025年度工作汇报"
    p.font.size = Pt(16)
    p.font.color.rgb = COLORS['light']


def add_agenda_slide(prs):
    """添加目录页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 页面标题
    add_page_header(slide, "目录", "CONTENTS")
    
    # 目录项
    items = [
        ("01", "工作内容与主要成果", "核心职责与重点成果展示"),
        ("02", "下半年工作规划", "系统重构、技术赋能、体验优化"),
        ("03", "总结与展望", "回顾与未来规划"),
    ]
    
    y_start = 2.2
    for i, (num, title, desc) in enumerate(items):
        y = y_start + i * 1.5
        
        # 序号
        num_box = slide.shapes.add_textbox(Inches(1), Inches(y), Inches(0.8), Inches(0.6))
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = num
        p.font.size = Pt(36)
        p.font.bold = True
        p.font.color.rgb = COLORS['accent']
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(2), Inches(y), Inches(6), Inches(0.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = COLORS['dark']
        
        # 描述
        desc_box = slide.shapes.add_textbox(Inches(2), Inches(y + 0.45), Inches(6), Inches(0.4))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['light']


def add_page_header(slide, title, subtitle=""):
    """添加页面标题头部"""
    # 左侧装饰条
    left_bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0), Inches(0),
        Inches(0.15), Inches(7.5)
    )
    left_bar.fill.solid()
    left_bar.fill.fore_color.rgb = COLORS['primary']
    left_bar.line.fill.background()
    
    # 标题背景
    header_bg = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(0.15), Inches(0.3),
        Inches(9.85), Inches(1.2)
    )
    header_bg.fill.solid()
    header_bg.fill.fore_color.rgb = COLORS['bg_light']
    header_bg.line.fill.background()
    
    # 标题文字
    title_box = slide.shapes.add_textbox(Inches(0.6), Inches(0.5), Inches(8), Inches(0.7))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    if subtitle:
        # 英文副标题
        sub_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.05), Inches(8), Inches(0.4))
        tf = sub_box.text_frame
        p = tf.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['light']


def add_overview_slide(prs):
    """核心职责概述页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "一、工作内容与主要成果", "WORK OVERVIEW")
    
    # 核心职责描述
    content_box = slide.shapes.add_textbox(Inches(0.6), Inches(1.8), Inches(8.8), Inches(1.2))
    tf = content_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "过去半年，我深度参与公司多个核心业务系统的前端架构升级与功能开发，重点负责组织管理模块（org-manage）的模块化设计与系统集成。"
    p.font.size = Pt(16)
    p.font.color.rgb = COLORS['dark']
    p.line_spacing = 1.5
    
    # 四个维度
    dimensions = [
        ("架构设计", "系统化的前端架构\n规划与设计"),
        ("模块解耦", "高内聚低耦合的\n模块化方案"),
        ("性能提升", "优化用户体验与\n系统响应速度"),
        ("团队协作", "提升工程化与\n协作效率"),
    ]
    
    x_start = 0.6
    width = 2.1
    gap = 0.15
    
    for i, (title, desc) in enumerate(dimensions):
        x = x_start + i * (width + gap)
        
        # 卡片背景
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(3.3),
            Inches(width), Inches(2.2)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = COLORS['white']
        card.line.color.rgb = COLORS['accent']
        card.line.width = Pt(2)
        
        # 序号圆圈
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(x + 0.75), Inches(3.5),
            Inches(0.6), Inches(0.6)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = COLORS['primary']
        circle.line.fill.background()
        
        # 序号文字
        num_box = slide.shapes.add_textbox(Inches(x + 0.75), Inches(3.55), Inches(0.6), Inches(0.5))
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = str(i + 1)
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
        
        # 维度标题
        title_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(4.2), Inches(width - 0.2), Inches(0.4))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(16)
        p.font.bold = True
        p.font.color.rgb = COLORS['primary']
        p.alignment = PP_ALIGN.CENTER
        
        # 维度描述
        desc_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(4.65), Inches(width - 0.2), Inches(0.8))
        tf = desc_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['light']
        p.alignment = PP_ALIGN.CENTER


def add_achievement1_slide(prs):
    """重点成果展示（1）- 核心业务系统维护"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "重点成果（一）核心业务系统维护", "CORE SYSTEM MAINTENANCE")
    
    # 成果标签
    tag = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(1.8),
        Inches(1.8), Inches(0.35)
    )
    tag.fill.solid()
    tag.fill.fore_color.rgb = COLORS['green']
    tag.line.fill.background()
    
    tag_text = slide.shapes.add_textbox(Inches(0.6), Inches(1.82), Inches(1.8), Inches(0.35))
    tf = tag_text.text_frame
    p = tf.paragraphs[0]
    p.text = "持续迭代"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # 主要内容
    items = [
        "保障私车管理、财税平台、兑现系统等后台系统稳定性",
        "保障相关小程序的可用性与用户体验",
        "全年无重大线上故障",
        "全面应用 Vue 3 + TypeScript + Vuetify 技术栈"
    ]
    
    y_start = 2.5
    for i, item in enumerate(items):
        y = y_start + i * 0.8
        
        # 圆点
        dot = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(0.8), Inches(y + 0.15),
            Inches(0.15), Inches(0.15)
        )
        dot.fill.solid()
        dot.fill.fore_color.rgb = COLORS['accent']
        dot.line.fill.background()
        
        # 文字
        text_box = slide.shapes.add_textbox(Inches(1.1), Inches(y), Inches(7.5), Inches(0.5))
        tf = text_box.text_frame
        p = tf.paragraphs[0]
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = COLORS['dark']
    
    # 技术栈展示
    tech_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(5.6),
        Inches(8.8), Inches(1.2)
    )
    tech_box.fill.solid()
    tech_box.fill.fore_color.rgb = COLORS['bg_light']
    tech_box.line.fill.background()
    
    tech_label = slide.shapes.add_textbox(Inches(0.8), Inches(5.75), Inches(2), Inches(0.4))
    tf = tech_label.text_frame
    p = tf.paragraphs[0]
    p.text = "技术栈"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    techs = ["Vue 3", "TypeScript", "Vuetify", "Vite", "Pinia"]
    x_tech = 0.8
    for tech in techs:
        tech_tag = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x_tech), Inches(6.15),
            Inches(1.4), Inches(0.4)
        )
        tech_tag.fill.solid()
        tech_tag.fill.fore_color.rgb = COLORS['primary']
        tech_tag.line.fill.background()
        
        tech_text = slide.shapes.add_textbox(Inches(x_tech), Inches(6.2), Inches(1.4), Inches(0.35))
        tf = tech_text.text_frame
        p = tf.paragraphs[0]
        p.text = tech
        p.font.size = Pt(12)
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
        
        x_tech += 1.6


def add_achievement2_slide(prs):
    """重点成果展示（2）- 模块化架构落地"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "重点成果（二）模块化架构落地", "MODULAR ARCHITECTURE")
    
    # 成果标签
    tag = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(1.8),
        Inches(2), Inches(0.35)
    )
    tag.fill.solid()
    tag.fill.fore_color.rgb = COLORS['green']
    tag.line.fill.background()
    
    tag_text = slide.shapes.add_textbox(Inches(0.6), Inches(1.82), Inches(2), Inches(0.35))
    tf = tag_text.text_frame
    p = tf.paragraphs[0]
    p.text = "跨项目复用"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER
    
    # 方案描述
    desc_box = slide.shapes.add_textbox(Inches(0.6), Inches(2.4), Inches(8.8), Inches(0.8))
    tf = desc_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "设计 Git 子模块方案，将组织架构与权限管理封装为高内聚、低耦合的独立模块"
    p.font.size = Pt(16)
    p.font.color.rgb = COLORS['dark']
    
    # 两列布局展示
    # 左侧 - 设计理念
    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(3.3),
        Inches(4.1), Inches(2.5)
    )
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLORS['white']
    left_card.line.color.rgb = COLORS['accent']
    left_card.line.width = Pt(1.5)
    
    left_title = slide.shapes.add_textbox(Inches(0.8), Inches(3.5), Inches(3.7), Inches(0.4))
    tf = left_title.text_frame
    p = tf.paragraphs[0]
    p.text = "🎯 设计理念"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    left_items = ["高内聚、低耦合", "支持灵活集成", "支持独立迭代"]
    y = 4.0
    for item in left_items:
        item_box = slide.shapes.add_textbox(Inches(1.0), Inches(y), Inches(3.5), Inches(0.4))
        tf = item_box.text_frame
        p = tf.paragraphs[0]
        p.text = "• " + item
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['dark']
        y += 0.5
    
    # 右侧 - 落地成果
    right_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(5.0), Inches(3.3),
        Inches(4.4), Inches(2.5)
    )
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLORS['white']
    right_card.line.color.rgb = COLORS['green']
    right_card.line.width = Pt(1.5)
    
    right_title = slide.shapes.add_textbox(Inches(5.2), Inches(3.5), Inches(4), Inches(0.4))
    tf = right_title.text_frame
    p = tf.paragraphs[0]
    p.text = "✅ 落地成果"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['green']
    
    right_items = ["主框架项目集成", "线索管理系统集成", "\"一次封装，多处复用\""]
    y = 4.0
    for item in right_items:
        item_box = slide.shapes.add_textbox(Inches(5.4), Inches(y), Inches(4), Inches(0.4))
        tf = item_box.text_frame
        p = tf.paragraphs[0]
        p.text = "• " + item
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['dark']
        y += 0.5
    
    # 底部效益
    benefit_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(6.0),
        Inches(8.8), Inches(0.8)
    )
    benefit_box.fill.solid()
    benefit_box.fill.fore_color.rgb = COLORS['primary']
    benefit_box.line.fill.background()
    
    benefit_text = slide.shapes.add_textbox(Inches(0.6), Inches(6.15), Inches(8.8), Inches(0.5))
    tf = benefit_text.text_frame
    p = tf.paragraphs[0]
    p.text = "💡 核心价值：降低重复开发成本，提升模块复用率"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['white']
    p.alignment = PP_ALIGN.CENTER


def add_achievement3_slide(prs):
    """重点成果展示（3）- 技术工具开发"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "重点成果（三）技术工具开发", "TOOL DEVELOPMENT")
    
    # 三个工具卡片
    tools = [
        {
            "title": "路由权限同步工具",
            "name": "addPermissionsToRoutes",
            "features": ["路由与菜单权限一键同步", "支持 path/name 双模式", "权限维护效率提升"],
            "color": COLORS['accent']
        },
        {
            "title": "请求拦截器中间件",
            "name": "API Interceptor",
            "features": ["动态 API 服务名替换", "多环境部署支持", "多租户灵活配置"],
            "color": COLORS['green']
        },
        {
            "title": "人员选择器组件",
            "name": "PersonSelector",
            "features": ["跨弹窗/路由场景调用", "组件复用率达 85%", "开发时间减少约 30%"],
            "color": COLORS['orange']
        }
    ]
    
    x_positions = [0.5, 3.35, 6.2]
    
    for i, tool in enumerate(tools):
        x = x_positions[i]
        
        # 卡片背景
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(1.8),
            Inches(2.8), Inches(4.8)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = COLORS['white']
        card.line.color.rgb = tool['color']
        card.line.width = Pt(2)
        
        # 顶部装饰条
        top_bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(1.8),
            Inches(2.8), Inches(0.5)
        )
        top_bar.fill.solid()
        top_bar.fill.fore_color.rgb = tool['color']
        top_bar.line.fill.background()
        
        # 工具标题
        title_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(1.85), Inches(2.6), Inches(0.4))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = tool['title']
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
        
        # 技术名称
        name_box = slide.shapes.add_textbox(Inches(x + 0.1), Inches(2.5), Inches(2.6), Inches(0.5))
        tf = name_box.text_frame
        p = tf.paragraphs[0]
        p.text = tool['name']
        p.font.size = Pt(13)
        p.font.bold = True
        p.font.color.rgb = COLORS['dark']
        p.alignment = PP_ALIGN.CENTER
        
        # 功能特性
        y = 3.2
        for feature in tool['features']:
            feat_box = slide.shapes.add_textbox(Inches(x + 0.2), Inches(y), Inches(2.4), Inches(0.6))
            tf = feat_box.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = "✓ " + feature
            p.font.size = Pt(12)
            p.font.color.rgb = COLORS['dark']
            y += 0.7


def add_achievement4_slide(prs):
    """重点成果展示（4）- 知识复用"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "重点成果（四）知识复用与沉淀", "KNOWLEDGE SHARING")
    
    # 文档列表
    docs = [
        ("📘", "Git 子模块集成指南", "标准化子模块集成流程"),
        ("📗", "组织管理模块开发复盘", "项目经验总结与最佳实践"),
        ("📙", "公共可组合函数库", "通用函数封装与使用规范"),
    ]
    
    y_start = 2.0
    for i, (icon, title, desc) in enumerate(docs):
        y = y_start + i * 1.3
        
        # 卡片
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(0.6), Inches(y),
            Inches(8.8), Inches(1.1)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = COLORS['white']
        card.line.color.rgb = COLORS['bg_light']
        card.line.width = Pt(1)
        
        # 图标
        icon_box = slide.shapes.add_textbox(Inches(0.8), Inches(y + 0.25), Inches(0.6), Inches(0.6))
        tf = icon_box.text_frame
        p = tf.paragraphs[0]
        p.text = icon
        p.font.size = Pt(28)
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(1.5), Inches(y + 0.15), Inches(6), Inches(0.45))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = COLORS['dark']
        
        # 描述
        desc_box = slide.shapes.add_textbox(Inches(1.5), Inches(y + 0.55), Inches(6), Inches(0.4))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['light']
    
    # 底部价值说明
    value_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.6), Inches(5.8),
        Inches(8.8), Inches(1.2)
    )
    value_box.fill.solid()
    value_box.fill.fore_color.rgb = COLORS['bg_light']
    value_box.line.fill.background()
    
    value_text = slide.shapes.add_textbox(Inches(0.8), Inches(5.95), Inches(8.4), Inches(0.8))
    tf = value_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "💡 构建可持续复用与迭代的长效知识体系，为团队建立标准化开发范式、降低协作成本提供可靠依据"
    p.font.size = Pt(14)
    p.font.color.rgb = COLORS['dark']


def add_plan_slide(prs):
    """下半年工作规划"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "二、下半年工作规划", "FUTURE PLANS")
    
    plans = [
        {
            "num": "01",
            "title": "核心系统重构与架构升级",
            "desc": "完成兑现系统重构开发，构建可复用、易扩展的模块化工程体系",
            "color": COLORS['primary']
        },
        {
            "num": "02",
            "title": "技术赋能与团队协同",
            "desc": "编写《Vue 3 + TypeScript 实战指南》，系统化沉淀项目最佳实践",
            "color": COLORS['accent']
        },
        {
            "num": "03",
            "title": "产品思维与体验驱动",
            "desc": "参与需求评审环节，从技术视角提出用户体验优化建议",
            "color": COLORS['green']
        }
    ]
    
    y_start = 2.0
    for i, plan in enumerate(plans):
        y = y_start + i * 1.65
        
        # 序号圆圈
        circle = slide.shapes.add_shape(
            MSO_SHAPE.OVAL,
            Inches(0.6), Inches(y),
            Inches(0.8), Inches(0.8)
        )
        circle.fill.solid()
        circle.fill.fore_color.rgb = plan['color']
        circle.line.fill.background()
        
        # 序号
        num_box = slide.shapes.add_textbox(Inches(0.6), Inches(y + 0.15), Inches(0.8), Inches(0.5))
        tf = num_box.text_frame
        p = tf.paragraphs[0]
        p.text = plan['num']
        p.font.size = Pt(24)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
        
        # 标题
        title_box = slide.shapes.add_textbox(Inches(1.6), Inches(y), Inches(7), Inches(0.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = plan['title']
        p.font.size = Pt(20)
        p.font.bold = True
        p.font.color.rgb = COLORS['dark']
        
        # 描述
        desc_box = slide.shapes.add_textbox(Inches(1.6), Inches(y + 0.55), Inches(7.5), Inches(0.8))
        tf = desc_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = plan['desc']
        p.font.size = Pt(14)
        p.font.color.rgb = COLORS['light']


def add_summary_slide(prs):
    """总结与展望"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    add_page_header(slide, "三、总结与展望", "SUMMARY & OUTLOOK")
    
    # 回顾内容
    review_box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.5), Inches(1.8),
        Inches(9), Inches(1.8)
    )
    review_box.fill.solid()
    review_box.fill.fore_color.rgb = COLORS['bg_light']
    review_box.line.fill.background()
    
    review_title = slide.shapes.add_textbox(Inches(0.7), Inches(1.95), Inches(2), Inches(0.4))
    tf = review_title.text_frame
    p = tf.paragraphs[0]
    p.text = "📌 工作回顾"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    review_text = slide.shapes.add_textbox(Inches(0.7), Inches(2.4), Inches(8.6), Inches(1))
    tf = review_text.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "通过组织管理模块的 Git 子模块化实践，系统验证了模块化在提升复用率、降低耦合度的关键作用。同时，在 Vuexy 框架的深度使用中，沉淀出一套可复用的开发模式与组件规范，显著提升了后续项目的开发效率与代码一致性。"
    p.font.size = Pt(14)
    p.font.color.rgb = COLORS['dark']
    p.line_spacing = 1.5
    
    # 未来主线
    future_label = slide.shapes.add_textbox(Inches(0.5), Inches(3.9), Inches(4), Inches(0.4))
    tf = future_label.text_frame
    p = tf.paragraphs[0]
    p.text = "🎯 未来三条主线"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    
    # 三个主线卡片
    lines = [
        ("架构升级", "推动系统更灵活", COLORS['primary']),
        ("体验优化", "打造更用户友好", COLORS['accent']),
        ("团队赋能", "提升团队效能", COLORS['green'])
    ]
    
    x_start = 0.5
    width = 2.9
    gap = 0.2
    
    for i, (title, desc, color) in enumerate(lines):
        x = x_start + i * (width + gap)
        
        card = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x), Inches(4.4),
            Inches(width), Inches(1.4)
        )
        card.fill.solid()
        card.fill.fore_color.rgb = color
        card.line.fill.background()
        
        title_box = slide.shapes.add_textbox(Inches(x), Inches(4.55), Inches(width), Inches(0.5))
        tf = title_box.text_frame
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
        
        desc_box = slide.shapes.add_textbox(Inches(x), Inches(5.1), Inches(width), Inches(0.5))
        tf = desc_box.text_frame
        p = tf.paragraphs[0]
        p.text = desc
        p.font.size = Pt(13)
        p.font.color.rgb = COLORS['white']
        p.alignment = PP_ALIGN.CENTER
    
    # 底部愿景
    vision_box = slide.shapes.add_textbox(Inches(0.5), Inches(6.1), Inches(9), Inches(0.6))
    tf = vision_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "为业务快速迭代与团队效能提升提供持续助力！"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = COLORS['dark']
    p.alignment = PP_ALIGN.CENTER


def add_thanks_slide(prs):
    """感谢页"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # 中心大文字
    thanks_box = slide.shapes.add_textbox(Inches(0), Inches(2.5), Inches(10), Inches(1.2))
    tf = thanks_box.text_frame
    p = tf.paragraphs[0]
    p.text = "感谢聆听"
    p.font.size = Pt(56)
    p.font.bold = True
    p.font.color.rgb = COLORS['primary']
    p.alignment = PP_ALIGN.CENTER
    
    # 副标题
    sub_box = slide.shapes.add_textbox(Inches(0), Inches(3.7), Inches(10), Inches(0.6))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = "THANK YOU"
    p.font.size = Pt(24)
    p.font.color.rgb = COLORS['light']
    p.alignment = PP_ALIGN.CENTER
    
    # 感谢语
    msg_box = slide.shapes.add_textbox(Inches(0), Inches(4.8), Inches(10), Inches(0.5))
    tf = msg_box.text_frame
    p = tf.paragraphs[0]
    p.text = "感谢团队与领导的支持与信任！"
    p.font.size = Pt(16)
    p.font.color.rgb = COLORS['dark']
    p.alignment = PP_ALIGN.CENTER
    
    # 底部装饰线
    bottom_line = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(3), Inches(5.5),
        Inches(4), Inches(0.05)
    )
    bottom_line.fill.solid()
    bottom_line.fill.fore_color.rgb = COLORS['accent']
    bottom_line.line.fill.background()


def create_presentation():
    """创建演示文稿"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # 添加所有页面
    add_title_slide(prs)          # 封面
    add_agenda_slide(prs)          # 目录
    add_overview_slide(prs)        # 工作概述
    add_achievement1_slide(prs)    # 成果1
    add_achievement2_slide(prs)    # 成果2
    add_achievement3_slide(prs)    # 成果3
    add_achievement4_slide(prs)    # 成果4
    add_plan_slide(prs)            # 工作规划
    add_summary_slide(prs)         # 总结展望
    add_thanks_slide(prs)          # 感谢页
    
    return prs


if __name__ == "__main__":
    print("正在生成前端开发工作述职报告 PPT...")
    prs = create_presentation()
    output_path = "/workspace/前端开发工作述职报告.pptx"
    prs.save(output_path)
    print(f"✅ PPT 已成功生成: {output_path}")
    print(f"📊 共生成 {len(prs.slides)} 页幻灯片")
