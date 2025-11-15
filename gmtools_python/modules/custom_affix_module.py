#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定制词条模块 - 序号=10
实现装备词条修改功能
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QGroupBox, QComboBox,
    QGridLayout, QScrollArea
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class CustomAffixModule(BaseModule):
    """定制词条模块"""

    def __init__(self, client=None):
        super().__init__(client)
        # 移除 init_ui() 调用，改为在 setup_ui() 中调用

    def init_ui(self):
        """初始化界面"""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # 角色ID输入
        id_layout = QHBoxLayout()
        id_layout.addWidget(QLabel("角色ID:"))
        self.character_id_input = QLineEdit()
        self.character_id_input.setPlaceholderText("请输入角色ID（纯数字）")
        id_layout.addWidget(self.character_id_input)

        self.get_info_btn = QPushButton("获取角色装备")
        self.get_info_btn.clicked.connect(self.get_character_equipment)
        id_layout.addWidget(self.get_info_btn)

        self.modify_btn = QPushButton("确定修改")
        self.modify_btn.clicked.connect(self.modify_affixes)
        id_layout.addWidget(self.modify_btn)

        self.layout.addLayout(id_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 词条选择组
        affix_select_group = QGroupBox("选择装备")
        affix_select_layout = QGridLayout(affix_select_group)

        self.equip_slots = [
            "武器", "衣服", "帽子", "项链", "腰带",
            "鞋子", "手镯", "戒指", "护腕", "腰坠"
        ]
        self.equip_slot_combos = {}

        for i, slot in enumerate(self.equip_slots):
            row = i // 5
            col = i % 5

            label = QLabel(f"{slot}:")
            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(100)
            combo.setMinimumHeight(28)
            combo.setPlaceholderText(f"选择{slot}")
            combo.setStyleSheet("""
                QComboBox {
                    background-color: #202225;
                    color: white;
                    border: 1px solid #202225;
                    border-radius: 4px;
                    padding: 2px 6px;
                }
                QComboBox:focus {
                    border: 1px solid #5865F2;
                }
                QComboBox QLineEdit {
                    background-color: transparent;
                    color: white;
                    border: none;
                    padding: 0;
                }
                QComboBox::down-arrow {
                    width: 12px;
                    height: 12px;
                    image: none;
                    border-left: 4px solid #72767D;
                    border-bottom: 4px solid #72767D;
                    margin-right: 4px;
                }
                QComboBox::drop-down {
                    border: none;
                    width: 20px;
                    background-color: transparent;
                }
                QComboBox QAbstractItemView {
                    background-color: #202225;
                    color: white;
                    border: 1px solid #5865F2;
                    selection-background-color: #5865F2;
                    selection-color: white;
                }
            """)
            self.equip_slot_combos[slot] = combo

            affix_select_layout.addWidget(label, row, col * 2)
            affix_select_layout.addWidget(combo, row, col * 2 + 1)

        container_layout.addWidget(affix_select_group)

        # 主属性组
        main_attr_group = QGroupBox("主属性设置")
        main_attr_layout = QGridLayout(main_attr_group)

        self.main_attr_fields = [
            "气血", "魔法", "伤害", "灵力", "防御", "敏捷", "力量", "耐力", "体质", "魔力"
        ]
        self.main_attr_combos = {}
        self.main_attr_values = {}

        for i, field in enumerate(self.main_attr_fields):
            row = i // 5
            col = i % 5

            label = QLabel(f"{field}:")
            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(80)
            combo.setPlaceholderText(f"选择{field}")
            self.main_attr_combos[field] = combo

            value_input = QLineEdit()
            value_input.setPlaceholderText("数值")
            value_input.setMaximumWidth(80)
            self.main_attr_values[field] = value_input

            main_attr_layout.addWidget(label, row, col * 3)
            main_attr_layout.addWidget(combo, row, col * 3 + 1)
            main_attr_layout.addWidget(value_input, row, col * 3 + 2)

        container_layout.addWidget(main_attr_group)

        # 绿字词条组
        green_affix_group = QGroupBox("绿字词条")
        green_layout = QGridLayout(green_affix_group)

        self.green_affix_fields = [f"绿字{i+1}" for i in range(8)]
        self.green_combos = {}
        self.green_values = {}

        for i, field in enumerate(self.green_affix_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(80)
            combo.setPlaceholderText("选择词条")
            self.green_combos[field] = combo

            value_input = QLineEdit()
            value_input.setPlaceholderText("数值")
            value_input.setMaximumWidth(80)
            self.green_values[field] = value_input

            green_layout.addWidget(label, row, col * 3)
            green_layout.addWidget(combo, row, col * 3 + 1)
            green_layout.addWidget(value_input, row, col * 3 + 2)

        container_layout.addWidget(green_affix_group)

        # 蓝字词条组
        blue_affix_group = QGroupBox("蓝字词条")
        blue_layout = QGridLayout(blue_affix_group)

        self.blue_affix_fields = [f"蓝字{i+1}" for i in range(6)]
        self.blue_combos = {}
        self.blue_values = {}

        for i, field in enumerate(self.blue_affix_fields):
            row = i // 3
            col = i % 3

            label = QLabel(f"{field}:")
            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(80)
            combo.setPlaceholderText("选择词条")
            self.blue_combos[field] = combo

            value_input = QLineEdit()
            value_input.setPlaceholderText("数值")
            value_input.setMaximumWidth(80)
            self.blue_values[field] = value_input

            blue_layout.addWidget(label, row, col * 3)
            blue_layout.addWidget(combo, row, col * 3 + 1)
            blue_layout.addWidget(value_input, row, col * 3 + 2)

        container_layout.addWidget(blue_affix_group)

        # 特效组
        special_effect_group = QGroupBox("特效设置")
        special_layout = QGridLayout(special_effect_group)

        self.special_fields = [
            "追加法术伤害", "追加物理伤害", "抗封印", "抗混乱",
            "抗毒", "抗昏睡", "反击", "反震", "再生", "再转"
        ]
        self.special_combos = {}
        self.special_values = {}

        for i, field in enumerate(self.special_fields):
            row = i // 5
            col = i % 5

            label = QLabel(f"{field}:")
            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(80)
            combo.setPlaceholderText("选择特效")
            self.special_combos[field] = combo

            value_input = QLineEdit()
            value_input.setPlaceholderText("数值")
            value_input.setMaximumWidth(80)
            self.special_values[field] = value_input

            special_layout.addWidget(label, row, col * 3)
            special_layout.addWidget(combo, row, col * 3 + 1)
            special_layout.addWidget(value_input, row, col * 3 + 2)

        container_layout.addWidget(special_effect_group)

        scroll.setWidget(container)
        self.layout.addWidget(scroll)

    def get_character_equipment(self):
        """获取角色装备"""
        char_id = self.character_id_input.text().strip()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(10, "获取角色装备", {"玩家id": char_id})
        self.add_log(f"已发送获取角色装备请求: {char_id}")

    def modify_affixes(self):
        """修改词条"""
        char_id = self.character_id_input.text().strip()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 收集修改数据
        modify_data = {
            "主属性": {},
            "绿字": {},
            "蓝字": {},
            "特效": {}
        }

        # 收集主属性数据
        for field in self.main_attr_fields:
            attr_name = self.main_attr_combos[field].currentText().strip()
            attr_value = self.main_attr_values[field].text().strip()
            if attr_name and attr_value:
                if not attr_value.isdigit():
                    self.show_error(f"主属性{field}数值必须为纯数字")
                    return
                modify_data["主属性"][field] = {"属性": attr_name, "数值": int(attr_value)}
                self.main_attr_values[field].clear()

        # 收集绿字词条数据
        for i, field in enumerate(self.green_affix_fields, 1):
            affix_name = self.green_combos[field].currentText().strip()
            affix_value = self.green_values[field].text().strip()
            if affix_name and affix_value:
                if not affix_value.isdigit():
                    self.show_error(f"绿字{i}数值必须为纯数字")
                    return
                modify_data["绿字"][i] = {"词条": affix_name, "数值": int(affix_value)}
                self.green_values[field].clear()

        # 收集蓝字词条数据
        for i, field in enumerate(self.blue_affix_fields, 1):
            affix_name = self.blue_combos[field].currentText().strip()
            affix_value = self.blue_values[field].text().strip()
            if affix_name and affix_value:
                if not affix_value.isdigit():
                    self.show_error(f"蓝字{i}数值必须为纯数字")
                    return
                modify_data["蓝字"][i] = {"词条": affix_name, "数值": int(affix_value)}
                self.blue_values[field].clear()

        # 收集特效数据
        for i, field in enumerate(self.special_fields, 1):
            effect_name = self.special_combos[field].currentText().strip()
            effect_value = self.special_values[field].text().strip()
            if effect_name and effect_value:
                if not effect_value.isdigit():
                    self.show_error(f"特效{i}数值必须为纯数字")
                    return
                modify_data["特效"][i] = {"特效": effect_name, "数值": int(effect_value)}
                self.special_values[field].clear()

        # 检查是否有数据要修改
        if not any(modify_data.values()):
            self.show_error("没有输入任何修改数据")
            return

        self.send_command(10, "定制词条", {"玩家id": char_id, "修改数据": modify_data})
        self.add_log(f"已发送定制词条请求: {char_id}")

    def add_log(self, message: str):
        """添加日志"""
        print(f"[定制词条] {message}")

    def show_error(self, message: str):
        """显示错误信息框"""
        self.show_error_message(message)

    def set_client(self, client):
        """设置网络客户端"""
        super().set_client(client)
        # 移除on_receive设置，由MainWindow统一处理
