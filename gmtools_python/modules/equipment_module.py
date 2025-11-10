#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定制装备模块 - 序号=4,5,8,10
实现装备定制、灵饰定制、宝宝装备定制、定制词条功能

序号说明:
- 4: 装备定制 (6种装备类型: 武器, 衣服, 头盔, 项链, 腰带, 鞋子)
- 5: 灵饰定制 (4种部位: 戒指, 手镯, 佩饰, 耳饰)
- 8: 宝宝装备定制 (3种部位: 护腕, 项圈, 铠甲)
- 10: 定制词条 (4个境界: 优秀, 稀有, 传说, 神话)
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QGroupBox, QComboBox,
    QGridLayout, QScrollArea, QTextEdit, QTabWidget,
    QFormLayout
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class EquipmentModule(BaseModule):
    """定制装备模块 - 统一模块包含所有装备相关功能"""

    def __init__(self, client=None):
        super().__init__(client)
        # 主窗口引用
        self.main_window = None
        # 装备类型列表
        self.equipment_types = ["武器", "衣服", "头盔", "项链", "腰带", "鞋子"]
        # 装备属性字段
        self.equipment_fields = [
            "等级", "类型", "气血", "魔法", "命中", "伤害", "防御", "速度",
            "灵力", "体质", "魔力", "力量", "耐力", "敏捷", "特效", "特效2",
            "特技", "制造", "专用"
        ]
        # 灵饰部位列表
        self.ornament_parts = ["戒指", "手镯", "佩饰", "耳饰"]
        # 灵饰属性字段
        self.ornament_fields = [
            "部位", "等级", "主属", "属性", "附加1", "附加2", "附加3", "附加4",
            "数值1", "数值2", "数值3", "数值4", "特效", "制造"
        ]
        # 宝宝装备类型
        self.pet_equip_types = ["护腕", "项圈", "铠甲"]
        # 宝宝装备字段
        self.pet_equip_fields = ["类型", "等级", "属性", "属性1", "属性2", "特效"]
        # 定制词条字段
        self.affix_fields = ["境界", "词条1", "词条2", "词条3"]
        self.affix_value_fields = ["数值1", "数值2", "数值3"]
        # 灵饰主属性和附加属性映射
        self.ornament_attr_map = {
            "戒指": {
                "主属": ["伤害", "防御"],
                "附加": ["固定伤害", "法术伤害", "伤害", "封印命中等级", "法术暴击等级",
                        "物理暴击等级", "狂暴等级", "穿刺等级", "法术伤害结果", "治疗能力", "速度"]
            },
            "手镯": {
                "主属": ["封印命中等级", "抵抗封印等级"],
                "附加": ["气血回复效果", "气血", "防御", "抗法术暴击等级", "格挡值",
                        "法术防御", "抗物理暴击等级"]
            },
            "佩饰": {
                "主属": ["速度"],
                "附加": ["气血回复效果", "气血", "防御", "抗法术暴击等级", "格挡值",
                        "法术防御", "抗物理暴击等级"]
            },
            "耳饰": {
                "主属": ["法术伤害", "法术防御"],
                "附加": ["固定伤害", "法术伤害", "伤害", "封印命中等级", "法术暴击等级",
                        "物理暴击等级", "狂暴等级", "穿刺等级", "法术伤害结果", "治疗能力", "速度"]
            }
        }

    def set_main_window(self, main_window):
        """设置主窗口引用"""
        self.main_window = main_window

    def init_ui(self):
        """初始化界面"""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # 创建选项卡控件
        self.tab_widget = QTabWidget()
        self.layout.addWidget(self.tab_widget)

        # 装备定制选项卡
        self.equipment_tab = QWidget()
        self.tab_widget.addTab(self.equipment_tab, "装备定制")
        self.init_equipment_tab()

        # 灵饰定制选项卡
        self.ornament_tab = QWidget()
        self.tab_widget.addTab(self.ornament_tab, "灵饰定制")
        self.init_ornament_tab()

        # 宝宝装备选项卡
        self.pet_equip_tab = QWidget()
        self.tab_widget.addTab(self.pet_equip_tab, "宝宝装备")
        self.init_pet_equip_tab()

        # 定制词条选项卡
        self.affix_tab = QWidget()
        self.tab_widget.addTab(self.affix_tab, "定制词条")
        self.init_affix_tab()

    def init_equipment_tab(self):
        """初始化装备定制选项卡"""
        layout = QVBoxLayout(self.equipment_tab)

        # 按钮布局
        button_layout = QHBoxLayout()

        self.get_equipment_btn = QPushButton("获取角色装备")
        self.get_equipment_btn.clicked.connect(self.get_equipment)
        button_layout.addWidget(self.get_equipment_btn)

        self.send_equipment_btn = QPushButton("发送装备")
        self.send_equipment_btn.clicked.connect(self.send_equipment)
        button_layout.addWidget(self.send_equipment_btn)

        layout.addLayout(button_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 装备类型选择
        type_group = QGroupBox("装备类型")
        type_layout = QHBoxLayout(type_group)
        self.equipment_type_combo = QComboBox()
        self.equipment_type_combo.setEditable(True)
        self.equipment_type_combo.setMinimumWidth(120)
        self.equipment_type_combo.setPlaceholderText("选择装备类型")
        for eq_type in self.equipment_types:
            self.equipment_type_combo.addItem(eq_type)
        type_layout.addWidget(QLabel("类型:"))
        type_layout.addWidget(self.equipment_type_combo)
        type_layout.addStretch()
        container_layout.addWidget(type_group)

        # 装备属性输入
        attr_group = QGroupBox("装备属性")
        attr_layout = QGridLayout(attr_group)
        self.equipment_inputs = {}

        for i, field in enumerate(self.equipment_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(100)

            # 类型字段特殊处理（下拉选择）
            if field == "类型":
                input_field.setVisible(False)
                type_label = QLabel("类型:")
                attr_layout.addWidget(type_label, row, col * 2)
                attr_layout.addWidget(self.equipment_type_combo, row, col * 2 + 1)
            else:
                attr_layout.addWidget(label, row, col * 2)
                attr_layout.addWidget(input_field, row, col * 2 + 1)
                self.equipment_inputs[field] = input_field

        container_layout.addWidget(attr_group)

        # 使用说明
        help_text = QTextEdit()
        help_text.setReadOnly(True)
        help_text.setMaximumHeight(100)
        help_text.setPlainText(
            "使用说明:\n"
            "1. 角色ID必须填写\n"
            "2. 装备等级和类型必须填写\n"
            "3. 留空的字段将不会被修改\n"
            "4. 特效、特技、制造、专用字段支持粘贴操作"
        )
        container_layout.addWidget(help_text)

        scroll.setWidget(container)
        layout.addWidget(scroll)

    def init_ornament_tab(self):
        """初始化灵饰定制选项卡"""
        layout = QVBoxLayout(self.ornament_tab)

        # 按钮布局
        button_layout = QHBoxLayout()

        self.get_ornament_btn = QPushButton("获取角色灵饰")
        self.get_ornament_btn.clicked.connect(self.get_ornament)
        button_layout.addWidget(self.get_ornament_btn)

        self.send_ornament_btn = QPushButton("发送灵饰")
        self.send_ornament_btn.clicked.connect(self.send_ornament)
        button_layout.addWidget(self.send_ornament_btn)

        layout.addLayout(button_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 灵饰部位选择
        part_group = QGroupBox("灵饰部位")
        part_layout = QHBoxLayout(part_group)
        self.ornament_part_combo = QComboBox()
        self.ornament_part_combo.setEditable(True)
        self.ornament_part_combo.setMinimumWidth(120)
        self.ornament_part_combo.setPlaceholderText("选择部位")
        self.ornament_part_combo.currentTextChanged.connect(self.on_ornament_part_changed)
        for part in self.ornament_parts:
            self.ornament_part_combo.addItem(part)
        part_layout.addWidget(QLabel("部位:"))
        part_layout.addWidget(self.ornament_part_combo)
        part_layout.addStretch()
        container_layout.addWidget(part_group)

        # 灵饰属性输入
        attr_group = QGroupBox("灵饰属性")
        attr_layout = QGridLayout(attr_group)
        self.ornament_inputs = {}

        for i, field in enumerate(self.ornament_fields):
            row = i // 4
            col = i % 4

            # 特殊字段处理
            if field in ["部位", "主属", "附加1", "附加2", "附加3", "附加4"]:
                # 这些字段将通过下拉选择，不显示输入框
                continue

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(100)

            attr_layout.addWidget(label, row, col * 2)
            attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.ornament_inputs[field] = input_field

        container_layout.addWidget(attr_group)

        # 使用说明
        help_text = QTextEdit()
        help_text.setReadOnly(True)
        help_text.setMaximumHeight(100)
        help_text.setPlainText(
            "使用说明:\n"
            "1. 角色ID必须填写\n"
            "2. 灵饰等级和部位必须填写\n"
            "3. 留空的字段将不会被修改\n"
            "4. 特效、制造字段支持粘贴操作"
        )
        container_layout.addWidget(help_text)

        scroll.setWidget(container)
        layout.addWidget(scroll)

    def init_pet_equip_tab(self):
        """初始化宝宝装备选项卡"""
        layout = QVBoxLayout(self.pet_equip_tab)

        # 按钮布局
        button_layout = QHBoxLayout()

        self.get_pet_equip_btn = QPushButton("获取宝宝装备")
        self.get_pet_equip_btn.clicked.connect(self.get_pet_equipment)
        button_layout.addWidget(self.get_pet_equip_btn)

        self.send_pet_equip_btn = QPushButton("发送宝宝装备")
        self.send_pet_equip_btn.clicked.connect(self.send_pet_equipment)
        button_layout.addWidget(self.send_pet_equip_btn)

        layout.addLayout(button_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 宝宝装备类型选择
        type_group = QGroupBox("宝宝装备类型")
        type_layout = QHBoxLayout(type_group)
        self.pet_equip_type_combo = QComboBox()
        self.pet_equip_type_combo.setEditable(True)
        self.pet_equip_type_combo.setMinimumWidth(120)
        self.pet_equip_type_combo.setPlaceholderText("选择装备类型")
        self.pet_equip_type_combo.currentTextChanged.connect(self.on_pet_equip_type_changed)
        for eq_type in self.pet_equip_types:
            self.pet_equip_type_combo.addItem(eq_type)
        type_layout.addWidget(QLabel("类型:"))
        type_layout.addWidget(self.pet_equip_type_combo)
        type_layout.addStretch()
        container_layout.addWidget(type_group)

        # 宝宝装备属性输入
        attr_group = QGroupBox("宝宝装备属性")
        attr_layout = QGridLayout(attr_group)
        self.pet_equip_inputs = {}

        for i, field in enumerate(self.pet_equip_fields):
            if field == "类型":
                # 类型已通过下拉选择
                continue

            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(120)

            attr_layout.addWidget(label, row, col * 2)
            attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.pet_equip_inputs[field] = input_field

        container_layout.addWidget(attr_group)

        # 副属性选择
        sub_attr_group = QGroupBox("副属性选择")
        sub_attr_layout = QGridLayout(sub_attr_group)

        # 副属性1
        self.sub_attr1_label = QLabel("副属性1:")
        self.sub_attr1_combo = QComboBox()
        self.sub_attr1_combo.setEditable(True)
        self.sub_attr1_combo.setMinimumWidth(100)
        self.sub_attr1_combo.setPlaceholderText("选择副属性1")
        sub_attr_layout.addWidget(self.sub_attr1_label, 0, 0)
        sub_attr_layout.addWidget(self.sub_attr1_combo, 0, 1)

        # 副属性2
        self.sub_attr2_label = QLabel("副属性2:")
        self.sub_attr2_combo = QComboBox()
        self.sub_attr2_combo.setEditable(True)
        self.sub_attr2_combo.setMinimumWidth(100)
        self.sub_attr2_combo.setPlaceholderText("选择副属性2")
        sub_attr_layout.addWidget(self.sub_attr2_label, 0, 2)
        sub_attr_layout.addWidget(self.sub_attr2_combo, 0, 3)

        container_layout.addWidget(sub_attr_group)

        # 使用说明
        help_text = QTextEdit()
        help_text.setReadOnly(True)
        help_text.setMaximumHeight(120)
        help_text.setPlainText(
            "宝宝装备说明:\n"
            "护腕主属性: 命中  项圈主属性: 速度  铠甲主属性: 防御\n"
            "副属性可填入2项，分别是\"伤害\"、\"灵力\"、\"敏捷\"、\"耐力\"、\"体质\"、\"力量\"、\"魔力\"、\"气血\"、\"魔法\"，不可重复\n"
            "特效: 输入<1或无级别>添加无级别特效，输入<2、专用以及绑定>绑定玩家不添加无级别特效，"
            "输入<3、无级别绑定以及无级别专用>添加绑定以及无级别特效，其他输入添加无级别特效并强化打造\n"
            "不修改或不添加不用输入"
        )
        container_layout.addWidget(help_text)

        scroll.setWidget(container)
        layout.addWidget(scroll)

    def init_affix_tab(self):
        """初始化定制词条选项卡"""
        layout = QVBoxLayout(self.affix_tab)

        # 按钮布局
        button_layout = QHBoxLayout()

        self.get_affix_btn = QPushButton("获取装备词条")
        self.get_affix_btn.clicked.connect(self.get_affix)
        button_layout.addWidget(self.get_affix_btn)

        self.send_affix_btn = QPushButton("修改词条")
        self.send_affix_btn.clicked.connect(self.send_affix)
        button_layout.addWidget(self.send_affix_btn)

        layout.addLayout(button_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 词条选择
        select_group = QGroupBox("选择装备")
        select_layout = QHBoxLayout(select_group)
        self.affix_equip_type_combo = QComboBox()
        self.affix_equip_type_combo.setEditable(True)
        self.affix_equip_type_combo.setMinimumWidth(120)
        self.affix_equip_type_combo.setPlaceholderText("选择装备类型")
        for eq_type in self.equipment_types:
            self.affix_equip_type_combo.addItem(eq_type)
        select_layout.addWidget(QLabel("装备类型:"))
        select_layout.addWidget(self.affix_equip_type_combo)
        select_layout.addStretch()
        container_layout.addWidget(select_group)

        # 词条属性输入
        attr_group = QGroupBox("词条属性")
        attr_layout = QGridLayout(attr_group)
        self.affix_inputs = {}

        # 词条字段 (境界、词条1-3)
        for i, field in enumerate(self.affix_fields):
            row = i // 3
            col = i % 3

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(100)

            attr_layout.addWidget(label, row, col * 2)
            attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.affix_inputs[field] = input_field

        # 词条数值 (数值1-3)
        value_start_row = len(self.affix_fields) // 3 + 1
        for i, field in enumerate(self.affix_value_fields):
            row = value_start_row + (i // 3)
            col = i % 3

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(80)

            attr_layout.addWidget(label, row, col * 2)
            attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.affix_inputs[field] = input_field

        # 神话词条
        mythic_start_row = value_start_row + 1
        self.mythic_affix_label = QLabel("神话词条:")
        self.mythic_affix_input = QLineEdit()
        self.mythic_affix_input.setPlaceholderText("输入神话词条")
        self.mythic_affix_input.setMaximumWidth(100)
        attr_layout.addWidget(self.mythic_affix_label, mythic_start_row, 0)
        attr_layout.addWidget(self.mythic_affix_input, mythic_start_row, 1)

        container_layout.addWidget(attr_group)

        # 使用说明
        help_text = QTextEdit()
        help_text.setReadOnly(True)
        help_text.setMaximumHeight(100)
        help_text.setPlainText(
            "使用说明:\n"
            "玩家必须佩戴选择的类型装备才可以修改，境界有优秀、稀有、传说、神话，按对应境界给予修改词条数量\n"
            "填入词条类型需自行查看装备境界词条文本，填入类型必须符合装备洗练条件，词条2、3输入数额会除2\n"
            "输入3个词条一样为三同词条，境界必须是传说或神话，其余两条会自动对应词条1数额的一半，数额1必须输入，其他可以忽略"
        )
        container_layout.addWidget(help_text)

        scroll.setWidget(container)
        layout.addWidget(scroll)

    def on_ornament_part_changed(self, part):
        """灵饰部位改变时更新主属性和附加属性选项"""
        if part in self.ornament_attr_map:
            # 更新主属字段
            if hasattr(self, 'main_attr_combo'):
                self.main_attr_combo.clear()
                for attr in self.ornament_attr_map[part]["主属"]:
                    self.main_attr_combo.addItem(attr)

            # 更新附加属性1-4
            for i in range(1, 5):
                combo = getattr(self, f'add_attr{i}_combo', None)
                if combo:
                    combo.clear()
                    for attr in self.ornament_attr_map[part]["附加"]:
                        combo.addItem(attr)

    def on_pet_equip_type_changed(self, equip_type):
        """宝宝装备类型改变时更新副属性选项"""
        sub_attrs = ["伤害", "灵力", "敏捷", "耐力", "体质", "力量", "魔力", "气血", "魔法"]

        # 更新副属性1和2
        self.sub_attr1_combo.clear()
        self.sub_attr2_combo.clear()
        for attr in sub_attrs:
            self.sub_attr1_combo.addItem(attr)
            self.sub_attr2_combo.addItem(attr)

    def get_equipment(self):
        """获取角色装备信息"""
        if not self.validate_character_id():
            return

        # 发送获取装备命令
        success = self.send_command(4, "获取角色装备", {
            "玩家id": self.get_character_id()
        })

        if success:
            self.show_message("已发送获取装备命令", "success")

    def send_equipment(self):
        """发送装备定制"""
        if not self.validate_character_id():
            return

        # 验证必填字段
        level = self.equipment_inputs.get("等级", QLineEdit()).text()
        equip_type = self.equipment_type_combo.currentText()

        if not level:
            self.show_error_message("装备等级未输入")
            return

        if not equip_type:
            self.show_error_message("装备类型未选择")
            return

        if not level.isdigit():
            self.show_error_message("装备等级必须为数字")
            return

        # 收集装备数据
        equipment_data = {}
        equipment_data["等级"] = level
        equipment_data["类型"] = equip_type

        for field in self.equipment_fields:
            if field in ["等级", "类型"]:
                continue
            value = self.equipment_inputs.get(field, QLineEdit()).text()
            if value:
                equipment_data[field] = value

        # 发送装备定制命令
        success = self.send_command(4, "发送装备", {
            "玩家id": self.get_character_id(),
            "装备数据": equipment_data
        })

        if success:
            self.show_message("装备定制命令已发送", "success")
            # 清空输入框
            for input_field in self.equipment_inputs.values():
                input_field.clear()

    def get_ornament(self):
        """获取角色灵饰信息"""
        if not self.validate_character_id():
            return

        # 发送获取灵饰命令
        success = self.send_command(5, "获取角色灵饰", {
            "玩家id": self.get_character_id()
        })

        if success:
            self.show_message("已发送获取灵饰命令", "success")

    def send_ornament(self):
        """发送灵饰定制"""
        if not self.validate_character_id():
            return

        # 验证必填字段
        level = self.ornament_inputs.get("等级", QLineEdit()).text()
        part = self.ornament_part_combo.currentText()
        attr_value = self.ornament_inputs.get("属性", QLineEdit()).text()

        if not level:
            self.show_error_message("灵饰等级未输入")
            return

        if not part:
            self.show_error_message("灵饰部位未选择")
            return

        if not attr_value:
            self.show_error_message("灵饰主属数值未填写")
            return

        if not level.isdigit() or not attr_value.isdigit():
            self.show_error_message("等级和属性数值必须为数字")
            return

        # 收集灵饰数据
        ornament_data = {}
        ornament_data["部位"] = part
        ornament_data["等级"] = level

        for field in self.ornament_fields:
            if field in ["部位"]:
                continue
            value = self.ornament_inputs.get(field, QLineEdit()).text()
            if value:
                ornament_data[field] = value

        # 发送灵饰定制命令
        success = self.send_command(5, "发送灵饰", {
            "玩家id": self.get_character_id(),
            "灵饰数据": ornament_data
        })

        if success:
            self.show_message("灵饰定制命令已发送", "success")
            # 清空输入框
            for input_field in self.ornament_inputs.values():
                input_field.clear()

    def get_pet_equipment(self):
        """获取宝宝装备信息"""
        if not self.validate_character_id():
            return

        # 发送获取宝宝装备命令
        success = self.send_command(8, "获取宝宝装备", {
            "玩家id": self.get_character_id()
        })

        if success:
            self.show_message("已发送获取宝宝装备命令", "success")

    def send_pet_equipment(self):
        """发送宝宝装备定制"""
        if not self.validate_character_id():
            return

        # 验证必填字段
        level = self.pet_equip_inputs.get("等级", QLineEdit()).text()
        equip_type = self.pet_equip_type_combo.currentText()
        attr_value = self.pet_equip_inputs.get("属性", QLineEdit()).text()

        if not level:
            self.show_error_message("宝宝装备等级未输入")
            return

        if not equip_type:
            self.show_error_message("宝宝装备类型未选择")
            return

        if not attr_value:
            self.show_error_message("宝宝装备主属数值未填写")
            return

        if not level.isdigit() or not attr_value.isdigit():
            self.show_error_message("等级和属性数值必须为数字")
            return

        # 收集宝宝装备数据
        pet_equip_data = {}
        pet_equip_data["类型"] = equip_type
        pet_equip_data["等级"] = level

        for field in self.pet_equip_fields:
            if field == "类型":
                continue
            value = self.pet_equip_inputs.get(field, QLineEdit()).text()
            if value:
                pet_equip_data[field] = value

        # 副属性
        sub_attr1 = self.sub_attr1_combo.currentText()
        sub_attr2 = self.sub_attr2_combo.currentText()
        if sub_attr1:
            pet_equip_data["属性1"] = sub_attr1
        if sub_attr2:
            pet_equip_data["属性2"] = sub_attr2

        # 发送宝宝装备定制命令
        success = self.send_command(8, "定制宝宝装备", {
            "玩家id": self.get_character_id(),
            "装备数据": pet_equip_data
        })

        if success:
            self.show_message("宝宝装备定制命令已发送", "success")
            # 清空输入框
            for input_field in self.pet_equip_inputs.values():
                input_field.clear()
            self.sub_attr1_combo.setCurrentIndex(-1)
            self.sub_attr2_combo.setCurrentIndex(-1)

    def get_affix(self):
        """获取装备词条信息"""
        if not self.validate_character_id():
            return

        # 发送获取词条命令
        success = self.send_command(10, "获取装备词条", {
            "玩家id": self.get_character_id()
        })

        if success:
            self.show_message("已发送获取词条命令", "success")

    def send_affix(self):
        """发送词条定制"""
        if not self.validate_character_id():
            return

        # 验证必填字段
        equip_type = self.affix_equip_type_combo.currentText()

        if not equip_type:
            self.show_error_message("装备类型未选择")
            return

        # 收集词条数据
        affix_data = {}
        affix_data["类型"] = equip_type

        for field in self.affix_fields:
            value = self.affix_inputs.get(field, QLineEdit()).text()
            if value:
                affix_data[field] = value

        # 词条数值
        for field in self.affix_value_fields:
            value = self.affix_inputs.get(field, QLineEdit()).text()
            if value:
                affix_data[field] = value

        # 神话词条
        mythic_value = self.mythic_affix_input.text()
        if mythic_value:
            affix_data["神话词条"] = mythic_value

        # 发送词条定制命令
        success = self.send_command(10, "装备词条", {
            "玩家id": self.get_character_id(),
            "修改数据": affix_data
        })

        if success:
            self.show_message("词条定制命令已发送", "success")
            # 清空输入框
            for input_field in self.affix_inputs.values():
                input_field.clear()
            self.mythic_affix_input.clear()

    def get_character_id(self) -> str:
        """从主窗口获取玩家ID"""
        if self.main_window and hasattr(self.main_window, 'get_player_id'):
            return self.main_window.get_player_id()
        else:
            return ""

    def validate_character_id(self) -> bool:
        """验证角色ID"""
        if self.main_window and hasattr(self.main_window, 'validate_player_id'):
            result = self.main_window.validate_player_id()
            if not result:
                # 获取具体的错误信息
                player_id = self.main_window.get_player_id()
                if not player_id:
                    self.show_error_message("请输入玩家ID")
                else:
                    self.show_error_message("玩家ID必须为纯数字")
            return result
        else:
            self.show_error_message("无法获取玩家ID，请检查主窗口")
            return False
