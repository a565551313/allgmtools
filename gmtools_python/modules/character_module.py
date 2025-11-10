#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
角色管理模块 - 序号=7
实现角色修炼、生活技能、强化技能、召唤兽修炼管理
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QGroupBox,
    QGridLayout, QScrollArea
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class CharacterModule(BaseModule):
    """角色管理模块"""

    def __init__(self, client=None):
        super().__init__(client)
        self.main_window = None  # 主窗口引用
        self.character_data = {}  # 存储角色数据
        # 移除 init_ui() 调用，改为在 setup_ui() 中调用

    def set_main_window(self, main_window):
        """设置主窗口引用"""
        self.main_window = main_window

    def get_character_id(self) -> str:
        """从主窗口获取玩家ID"""
        if self.main_window and hasattr(self.main_window, 'get_player_id'):
            return self.main_window.get_player_id()
        else:
            return ""

    def validate_character_id(self) -> bool:
        """验证角色ID"""
        if self.main_window and hasattr(self.main_window, 'validate_player_id'):
            return self.main_window.validate_player_id()
        else:
            return False

    def init_ui(self):
        """初始化界面"""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 修炼技能组
        cult_group = QGroupBox("角色修炼")
        cult_layout = QGridLayout(cult_group)

        self.cultivation_fields = [
            "攻击修炼", "法术修炼", "防御修炼", "抗法修炼"
        ]
        self.cultivation_inputs = {}

        for i, field in enumerate(self.cultivation_fields):
            row = i // 2
            col = i % 2

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入修炼等级")
            input_field.setMaximumWidth(100)

            cult_layout.addWidget(label, row, col * 2)
            cult_layout.addWidget(input_field, row, col * 2 + 1)
            self.cultivation_inputs[field] = input_field

        container_layout.addWidget(cult_group)

        # 生活技能组
        life_group = QGroupBox("角色生活技能")
        life_layout = QGridLayout(life_group)

        self.life_fields = [
            "强身术", "冥想", "强壮", "暗器技巧",
            "中药医理", "烹饪技巧", "打造技巧", "裁缝技巧",
            "炼金术", "淬灵之术", "养生之道", "健身术"
        ]
        self.life_inputs = {}

        for i, field in enumerate(self.life_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入技能等级")
            input_field.setMaximumWidth(100)

            life_layout.addWidget(label, row, col * 2)
            life_layout.addWidget(input_field, row, col * 2 + 1)
            self.life_inputs[field] = input_field

        container_layout.addWidget(life_group)

        # 强化技能组
        enhance_group = QGroupBox("角色强化技能")
        enhance_layout = QGridLayout(enhance_group)

        self.enhancement_fields = [
            "人物伤害", "人物防御", "人物气血", "人物法术",
            "人物速度", "人物固伤", "人物治疗", "宠物伤害",
            "宠物防御", "宠物气血", "宠物灵力", "宠物速度"
        ]
        self.enhancement_inputs = {}

        for i, field in enumerate(self.enhancement_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入强化等级")
            input_field.setMaximumWidth(100)

            enhance_layout.addWidget(label, row, col * 2)
            enhance_layout.addWidget(input_field, row, col * 2 + 1)
            self.enhancement_inputs[field] = input_field

        container_layout.addWidget(enhance_group)

        # 召唤兽修炼组
        pet_cult_group = QGroupBox("召唤兽修炼")
        pet_cult_layout = QGridLayout(pet_cult_group)

        self.pet_cultivation_fields = [
            "攻击控制力", "法术控制力", "防御控制力", "抗法控制力", "玩家等级"
        ]
        self.pet_cultivation_inputs = {}

        for i, field in enumerate(self.pet_cultivation_fields):
            row = i // 3
            col = i % 3

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入修炼等级")
            input_field.setMaximumWidth(120)

            pet_cult_layout.addWidget(label, row, col * 2)
            pet_cult_layout.addWidget(input_field, row, col * 2 + 1)
            self.pet_cultivation_inputs[field] = input_field

        container_layout.addWidget(pet_cult_group)

        # 操作按钮
        btn_layout = QGridLayout()

        # 第一行：获取角色信息、恢复角色道具
        self.get_info_btn = QPushButton("获取角色信息")
        self.get_info_btn.clicked.connect(self.get_character_info)
        btn_layout.addWidget(self.get_info_btn, 0, 0)

        self.recover_btn = QPushButton("恢复角色道具")
        self.recover_btn.clicked.connect(self.recover_character_props)
        btn_layout.addWidget(self.recover_btn, 0, 1)

        # 第二行：确定修改
        self.modify_btn = QPushButton("确定修改")
        self.modify_btn.clicked.connect(self.modify_character)
        btn_layout.addWidget(self.modify_btn, 1, 0)

        # 添加stretch占位
        btn_layout.addWidget(QLabel(""), 1, 1)

        container_layout.addLayout(btn_layout)

        scroll.setWidget(container)
        self.layout.addWidget(scroll)

    def get_character_info(self):
        """获取角色信息"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(7, "获取角色信息", {"玩家id": char_id})
        self.add_log(f"已发送获取角色信息请求: {char_id}")

    def recover_character_props(self):
        """恢复角色道具"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(7, "恢复角色道具", {"玩家id": char_id})
        self.add_log(f"已发送恢复角色道具请求: {char_id}")

    def modify_character(self):
        """修改角色属性"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 收集修改数据并构建Lua表字符串
        modify_parts = []

        # 角色修炼
        cult_parts = []
        for field in self.cultivation_fields:
            value = self.cultivation_inputs[field].text().strip()
            if value:
                if not value.isdigit():
                    self.show_error(f"{field}必须为纯数字")
                    return
                cult_parts.append(f'["{field}"]="{value}"')
                self.cultivation_inputs[field].clear()
        if cult_parts:
            modify_parts.append(f'["角色修炼"]={{{",".join(cult_parts)}}}')

        # 角色生活
        life_parts = []
        for field in self.life_fields:
            value = self.life_inputs[field].text().strip()
            if value:
                if not value.isdigit():
                    self.show_error(f"{field}必须为纯数字")
                    return
                life_parts.append(f'["{field}"]="{value}"')
                self.life_inputs[field].clear()
        if life_parts:
            modify_parts.append(f'["角色生活"]={{{",".join(life_parts)}}}')

        # 角色强化
        enhance_parts = []
        for field in self.enhancement_fields:
            value = self.enhancement_inputs[field].text().strip()
            if value:
                if not value.isdigit():
                    self.show_error(f"{field}必须为纯数字")
                    return
                enhance_parts.append(f'["{field}"]="{value}"')
                self.enhancement_inputs[field].clear()
        if enhance_parts:
            modify_parts.append(f'["角色强化"]={{{",".join(enhance_parts)}}}')

        # 召唤兽修炼
        pet_cult_parts = []
        for field in self.pet_cultivation_fields:
            value = self.pet_cultivation_inputs[field].text().strip()
            if value:
                if not value.isdigit():
                    self.show_error(f"{field}必须为纯数字")
                    return
                pet_cult_parts.append(f'["{field}"]="{value}"')
                self.pet_cultivation_inputs[field].clear()
        if pet_cult_parts:
            modify_parts.append(f'["召唤兽修炼"]={{{",".join(pet_cult_parts)}}}')

        # 检查是否有数据要修改
        if not modify_parts:
            self.show_error("没有输入任何修改数据")
            return

        # 直接构建Lua表格式的字符串
        modify_data_str = ''.join(modify_parts)

        self.send_command(7, "确定修改", {"玩家id": char_id, "修改数据": modify_data_str})
        self.add_log(f"已发送角色修改请求: {char_id}")

    def add_log(self, message: str):
        """添加日志（如果基类有的话）"""
        # 角色管理模块暂时不显示详细日志，由主窗口处理
        print(f"[角色管理] {message}")

    def show_error(self, message: str):
        """显示错误信息框"""
        self.show_error_message(message)

    def set_client(self, client):
        """设置网络客户端"""
        super().set_client(client)
        # 移除on_receive设置，由MainWindow统一处理
