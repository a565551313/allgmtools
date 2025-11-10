#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
赠送道具模块 - 序号=9
实现给予道具、给予宝石、CDK卡号管理等功能
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QGroupBox, QComboBox,
    QGridLayout, QTextEdit
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class GiftModule(BaseModule):
    """赠送道具模块"""

    def __init__(self, client=None):
        super().__init__(client)
        self.main_window = None  # 主窗口引用
        self.recharge_types = []  # 存储充值类型
        self.card_numbers = []    # 存储卡号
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

        # 道具给予组
        item_group = QGroupBox("道具给予")
        item_layout = QGridLayout(item_group)

        # 道具给予字段
        item_fields = ["名称", "数量", "参数"]
        self.item_inputs = {}

        for i, field in enumerate(item_fields):
            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMinimumWidth(200)

            item_layout.addWidget(label, i, 0)
            item_layout.addWidget(input_field, i, 1)
            self.item_inputs[field] = input_field

        btn_layout = QHBoxLayout()
        self.give_item_btn = QPushButton("给予道具")
        self.give_item_btn.clicked.connect(self.give_item)
        btn_layout.addWidget(self.give_item_btn)

        item_layout.addLayout(btn_layout, len(item_fields), 0, 1, 2)
        self.layout.addWidget(item_group)

        # 宝石给予组
        gem_group = QGroupBox("宝石给予")
        gem_layout = QGridLayout(gem_group)

        # 宝石选择
        gem_type_layout = QHBoxLayout()
        gem_type_layout.addWidget(QLabel("宝石类型:"))
        self.gem_type = QComboBox()
        self.gem_type.setMinimumWidth(100)
        gem_types = [
            "星辉石", "光芒石", "月亮石", "太阳石",
            "舍利子", "红玛瑙", "黑宝石", "神秘石"
        ]
        for gem in gem_types:
            self.gem_type.addItem(gem)
        gem_type_layout.addWidget(self.gem_type)
        gem_layout.addLayout(gem_type_layout, 0, 0, 1, 2)

        # 等级输入
        level_layout = QHBoxLayout()
        level_layout.addWidget(QLabel("最低等级:"))
        self.min_level_input = QLineEdit()
        self.min_level_input.setPlaceholderText("输入最低等级")
        self.min_level_input.setMaximumWidth(100)
        level_layout.addWidget(self.min_level_input)

        level_layout.addWidget(QLabel("最高等级:"))
        self.max_level_input = QLineEdit()
        self.max_level_input.setPlaceholderText("输入最高等级（可为空）")
        self.max_level_input.setMaximumWidth(100)
        level_layout.addWidget(self.max_level_input)

        self.give_gem_btn = QPushButton("给予宝石")
        self.give_gem_btn.clicked.connect(self.give_gem)
        level_layout.addWidget(self.give_gem_btn)

        gem_layout.addLayout(level_layout, 1, 0, 1, 2)
        self.layout.addWidget(gem_group)

        # CDK卡号管理组
        cdk_group = QGroupBox("CDK卡号管理")
        cdk_layout = QVBoxLayout(cdk_group)

        # 第一行：获取充值类型
        type_row = QHBoxLayout()
        self.get_type_btn = QPushButton("获取充值类型")
        self.get_type_btn.clicked.connect(self.get_recharge_types)
        type_row.addWidget(self.get_type_btn)
        type_row.addStretch()
        cdk_layout.addLayout(type_row)

        # 第二行：选择充值类型
        select_row = QHBoxLayout()
        select_row.addWidget(QLabel("选择类型:"))
        self.recharge_type_selector = QComboBox()
        self.recharge_type_selector.setMinimumWidth(200)
        select_row.addWidget(self.recharge_type_selector)
        cdk_layout.addLayout(select_row)

        # 第三行：获取卡号
        card_row = QHBoxLayout()
        self.get_card_btn = QPushButton("获取充值卡号")
        self.get_card_btn.clicked.connect(self.get_recharge_card)
        card_row.addWidget(self.get_card_btn)

        self.write_local_btn = QPushButton("写出到本地")
        self.write_local_btn.clicked.connect(self.write_to_local)
        card_row.addWidget(self.write_local_btn)
        cdk_layout.addLayout(card_row)

        # 第四行：生成CDK
        gen_row = QHBoxLayout()
        self.generate_cdk_btn = QPushButton("生成CDK卡号")
        self.generate_cdk_btn.clicked.connect(self.generate_cdk)
        gen_row.addWidget(self.generate_cdk_btn)

        self.gen_custom_btn = QPushButton("生成自定义CDK")
        self.gen_custom_btn.clicked.connect(self.generate_custom_cdk)
        gen_row.addWidget(self.gen_custom_btn)
        cdk_layout.addLayout(gen_row)

        # 第五行：数量和位数输入
        input_row = QHBoxLayout()
        input_row.addWidget(QLabel("数量:"))
        self.count_input = QLineEdit()
        self.count_input.setPlaceholderText("输入生成数量")
        self.count_input.setMaximumWidth(100)
        input_row.addWidget(self.count_input)

        input_row.addWidget(QLabel("位数:"))
        self.digits_input = QLineEdit()
        self.digits_input.setPlaceholderText("输入位数")
        self.digits_input.setMaximumWidth(100)
        input_row.addWidget(self.digits_input)
        input_row.addStretch()
        cdk_layout.addLayout(input_row)

        # 第六行：自定义CDK输入
        custom_row = QHBoxLayout()
        custom_row.addWidget(QLabel("自定义内容:"))
        self.custom_input = QLineEdit()
        self.custom_input.setPlaceholderText("输入自定义CDK内容")
        custom_row.addWidget(self.custom_input)
        cdk_layout.addLayout(custom_row)

        # 第七行：新建/删除充值类型
        manage_row = QHBoxLayout()
        self.new_type_btn = QPushButton("新建充值类型")
        self.new_type_btn.clicked.connect(self.new_recharge_type)
        manage_row.addWidget(self.new_type_btn)

        self.del_type_btn = QPushButton("删除充值类型")
        self.del_type_btn.clicked.connect(self.del_recharge_type)
        manage_row.addWidget(self.del_type_btn)
        cdk_layout.addLayout(manage_row)

        # 第八行：新建类型名称输入
        new_row = QHBoxLayout()
        new_row.addWidget(QLabel("类型名称:"))
        self.type_name_input = QLineEdit()
        self.type_name_input.setPlaceholderText("输入删除或新建充值类型名称")
        new_row.addWidget(self.type_name_input)
        cdk_layout.addLayout(new_row)

        # 卡号显示区域
        self.card_display = QTextEdit()
        self.card_display.setReadOnly(True)
        self.card_display.setMaximumHeight(150)
        cdk_layout.addWidget(QLabel("卡号显示:"))
        cdk_layout.addWidget(self.card_display)

        self.layout.addWidget(cdk_group)

    def give_item(self):
        """给予道具"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 收集道具数据
        item_name = self.item_inputs["名称"].text().strip()
        if not item_name:
            self.show_error("请输入道具名称")
            return

        item_count = self.item_inputs["数量"].text().strip()
        if item_count and not item_count.isdigit():
            self.show_error("数量必须为纯数字")
            return

        item_params = self.item_inputs["参数"].text().strip()

        # 构建字典，send_command()会自动格式化为Lua表
        give_data = {
            "名称": item_name
        }
        if item_count:
            give_data["数量"] = item_count
        if item_params:
            give_data["参数"] = item_params

        # 发送命令时传递字典
        self.send_command(9, "给予道具", {
            "玩家id": char_id,
            "给予数据": give_data
        })
        self.add_log(f"已发送给予道具请求: {char_id} - {item_name}")

    def give_gem(self):
        """给予宝石"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        min_level = self.min_level_input.text().strip()
        if not min_level:
            self.show_error("请输入最低等级")
            return
        if not min_level.isdigit():
            self.show_error("最低等级必须为纯数字")
            return

        max_level = self.max_level_input.text().strip()
        if max_level and not max_level.isdigit():
            self.show_error("最高等级必须为纯数字")
            return

        # 构建字典，send_command()会自动格式化为Lua表
        give_data = {
            "名称": self.gem_type.currentText(),
            "最小等级": min_level
        }
        if max_level:
            give_data["最大等级"] = max_level

        self.send_command(9, "给予宝石", {
            "玩家id": char_id,
            "给予数据": give_data
        })
        self.add_log(f"已发送给予宝石请求: {char_id} - {self.gem_type.currentText()}")

    def get_recharge_types(self):
        """获取充值类型"""
        self.send_command(9, "获取充值类型")
        self.add_log("已发送获取充值类型请求")

    def get_recharge_card(self):
        """获取充值卡号"""
        selected_type = self.recharge_type_selector.currentText()
        if not selected_type or selected_type == "请先获取充值类型":
            self.show_error("请先选择充值类型")
            return

        self.send_command(9, "获取充值卡号", {"生成文件": selected_type})
        self.add_log(f"已发送获取充值卡号请求: {selected_type}")

    def generate_cdk(self):
        """生成CDK卡号"""
        selected_type = self.recharge_type_selector.currentText()
        if not selected_type or selected_type == "请先获取充值类型":
            self.show_error("请先选择充值类型")
            return

        count = self.count_input.text().strip()
        digits = self.digits_input.text().strip()

        if count and not count.isdigit():
            self.show_error("数量必须为纯数字")
            return
        if digits and not digits.isdigit():
            self.show_error("位数必须为纯数字")
            return

        # 构建字典，send_command()会自动格式化为Lua表
        gen_data = {}
        if count:
            gen_data["数量"] = count
        if digits:
            gen_data["位数"] = digits

        self.send_command(9, "生成CDK卡号", {
            "生成数据": gen_data,
            "生成文件": selected_type
        })
        self.add_log(f"已发送生成CDK请求: {selected_type}")

    def generate_custom_cdk(self):
        """生成自定义CDK"""
        selected_type = self.recharge_type_selector.currentText()
        if not selected_type or selected_type == "请先获取充值类型":
            self.show_error("请先选择充值类型")
            return

        custom_content = self.custom_input.text().strip()
        if not custom_content:
            self.show_error("请输入自定义内容")
            return

        # 构建字典，send_command()会自动格式化为Lua表
        gen_data = {
            "自定义": custom_content
        }

        self.send_command(9, "生成自定义CDK卡号", {
            "生成数据": gen_data,
            "生成文件": selected_type
        })
        self.add_log(f"已发送生成自定义CDK请求: {selected_type}")

    def new_recharge_type(self):
        """新建充值类型"""
        type_name = self.type_name_input.text().strip()
        if not type_name:
            self.show_error("请输入类型名称")
            return

        self.send_command(9, "新建充值类型", {"生成文件": type_name})
        self.add_log(f"已发送新建充值类型请求: {type_name}")

    def del_recharge_type(self):
        """删除充值类型"""
        type_name = self.type_name_input.text().strip()
        if not type_name:
            self.show_error("请输入类型名称")
            return

        selected_type = self.recharge_type_selector.currentText()
        if not selected_type or selected_type == "请先获取充值类型":
            self.show_error("请先选择要删除的类型")
            return

        self.send_command(9, "删除充值类型", {
            "生成文件": selected_type,
            "生成卡号": type_name
        })
        self.add_log(f"已发送删除充值类型请求: {selected_type}")

    def write_to_local(self):
        """写出到本地"""
        if not self.card_numbers:
            self.show_error("没有卡号数据可写出")
            return

        import os
        from datetime import datetime

        # 创建卡号数据目录
        os.makedirs("卡号数据", exist_ok=True)

        # 写入文件
        filename = f"卡号数据/{datetime.now().strftime('%Y%m%d_%H%M%S')}_获取的CDK.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for i, card in enumerate(self.card_numbers, 1):
                    f.write(f"第{i}个:{card}\n")
            self.add_log(f"已写出到本地: {filename}")
        except Exception as e:
            self.add_log(f"写出失败: {e}")

    def add_log(self, message: str):
        """添加日志"""
        print(f"[赠送道具] {message}")

    def show_error(self, message: str):
        """显示错误信息框"""
        self.show_error_message(message)

    def set_client(self, client):
        """设置网络客户端"""
        super().set_client(client)
        # 移除on_receive设置，由MainWindow统一处理
