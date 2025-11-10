#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
宝宝管理模块 - 序号=8
实现召唤兽信息获取、属性修改、技能修改、天生技能修改、坐骑管理、功德录、宝宝装备等
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QGroupBox, QComboBox,
    QGridLayout, QScrollArea, QTextEdit
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class PetModule(BaseModule):
    """宝宝管理模块"""

    def __init__(self, client=None):
        super().__init__(client)
        self.main_window = None  # 主窗口引用
        self.pet_data = {}  # 存储宝宝数据
        self.merit_data = {}  # 存储功德录数据
        # 移除 init_ui() 调用，改为在 setup_ui() 中调用

    def set_main_window(self, main_window):
        """设置主窗口引用"""
        self.main_window = main_window

    def init_ui(self):
        """初始化界面"""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # 宝宝选择下拉框
        select_layout = QHBoxLayout()
        select_layout.addWidget(QLabel("选择宝宝:"))
        self.pet_selector = QComboBox()
        self.pet_selector.setMinimumWidth(200)
        self.pet_selector.currentTextChanged.connect(self.on_pet_selected)
        select_layout.addWidget(self.pet_selector)

        self.get_pet_btn = QPushButton("获取宝宝信息")
        self.get_pet_btn.clicked.connect(self.get_pet_info)
        select_layout.addWidget(self.get_pet_btn)

        self.modify_pet_btn = QPushButton("确定修改")
        self.modify_pet_btn.clicked.connect(self.modify_pet)
        select_layout.addWidget(self.modify_pet_btn)

        select_layout.addStretch()
        self.layout.addLayout(select_layout)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container_layout = QVBoxLayout(container)

        # 召唤兽属性组
        pet_attr_group = QGroupBox("召唤兽属性")
        pet_attr_layout = QGridLayout(pet_attr_group)

        self.pet_attr_fields = [
            "等级", "模型", "种类", "潜力", "寿命", "成长",
            "攻击资质", "防御资质", "体力资质", "法力资质", "速度资质", "躲闪资质"
        ]
        self.pet_attr_inputs = {}

        for i, field in enumerate(self.pet_attr_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(120)

            pet_attr_layout.addWidget(label, row, col * 2)
            pet_attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.pet_attr_inputs[field] = input_field

        container_layout.addWidget(pet_attr_group)

        # 召唤兽技能组
        pet_skill_group = QGroupBox("召唤兽技能")
        pet_skill_layout = QGridLayout(pet_skill_group)

        self.pet_skill_fields = [f"技能{i:02d}" for i in range(1, 21)]
        self.pet_skill_inputs = {}

        for i, field in enumerate(self.pet_skill_fields):
            row = i // 4
            col = i % 4

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入技能名称")
            input_field.setMaximumWidth(100)

            pet_skill_layout.addWidget(label, row, col * 2)
            pet_skill_layout.addWidget(input_field, row, col * 2 + 1)
            self.pet_skill_inputs[field] = input_field

        container_layout.addWidget(pet_skill_group)

        # 召唤兽天生技能组
        innate_group = QGroupBox("召唤兽天生技能")
        innate_layout = QGridLayout(innate_group)

        self.innate_fields = [f"天生{i:02d}" for i in range(1, 5)]
        self.innate_inputs = {}

        for i, field in enumerate(self.innate_fields):
            row = i // 2
            col = i % 2

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入天生技能")
            input_field.setMaximumWidth(120)

            innate_layout.addWidget(label, row, col * 2)
            innate_layout.addWidget(input_field, row, col * 2 + 1)
            self.innate_inputs[field] = input_field

        container_layout.addWidget(innate_group)

        # 功德录组
        merit_group = QGroupBox("功德录管理")
        merit_layout = QVBoxLayout(merit_group)

        merit_input_layout = QHBoxLayout()
        self.get_merit_btn = QPushButton("激活功德录")
        self.get_merit_btn.clicked.connect(self.activate_merit)
        merit_input_layout.addWidget(self.get_merit_btn)

        self.modify_merit_btn = QPushButton("修改功德录")
        self.modify_merit_btn.clicked.connect(self.modify_merit)
        merit_input_layout.addWidget(self.modify_merit_btn)

        merit_layout.addLayout(merit_input_layout)

        # 功德录类型
        merit_types = [
            "气血", "伤害", "防御", "速度", "穿刺等级", "治疗能力",
            "固定伤害", "法术伤害", "法术防御", "气血回复效果",
            "封印命中等级", "抵抗封印等级", "法术暴击等级", "物理暴击等级",
            "抗法术暴击等级", "抗物理暴击等级"
        ]

        self.merit_type_combos = {}
        self.merit_value_inputs = {}

        for i in range(6):
            row_layout = QHBoxLayout()
            row_layout.addWidget(QLabel(f"词条{i+1}:"))

            combo = QComboBox()
            combo.setEditable(True)
            combo.setMinimumWidth(120)
            for merit_type in merit_types:
                combo.addItem(merit_type)
            self.merit_type_combos[i] = combo
            row_layout.addWidget(combo)

            value_input = QLineEdit()
            value_input.setPlaceholderText("数额")
            value_input.setMaximumWidth(80)
            self.merit_value_inputs[i] = value_input
            row_layout.addWidget(value_input)

            merit_layout.addLayout(row_layout)

        container_layout.addWidget(merit_group)

        # 宝宝装备定制组
        equip_group = QGroupBox("宝宝装备定制")
        equip_layout = QVBoxLayout(equip_group)

        # 第一行：类型选择
        type_layout = QHBoxLayout()
        type_layout.addWidget(QLabel("类型:"))
        self.equip_type = QComboBox()
        self.equip_type.setMinimumWidth(100)
        self.equip_type.addItems(["护腕", "项圈", "铠甲"])
        type_layout.addWidget(self.equip_type)

        self.custom_equip_btn = QPushButton("发送装备")
        self.custom_equip_btn.clicked.connect(self.custom_equip)
        type_layout.addWidget(self.custom_equip_btn)
        type_layout.addStretch()

        equip_layout.addLayout(type_layout)

        # 第二行和第三行：装备属性
        fields_layout = QGridLayout()
        self.equip_fields = ["属性", "等级", "属性1", "属性2", "特效"]
        self.equip_inputs = {}

        for i, field in enumerate(self.equip_fields):
            row = i // 3
            col = i % 3

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"输入{field}")
            input_field.setMaximumWidth(100)

            fields_layout.addWidget(label, row, col * 2)
            fields_layout.addWidget(input_field, row, col * 2 + 1)
            self.equip_inputs[field] = input_field

        equip_layout.addLayout(fields_layout)

        # 附属属性1和2
        sub_layout = QHBoxLayout()
        sub_layout.addWidget(QLabel("附属1:"))
        self.sub_attr1 = QComboBox()
        self.sub_attr1.setEditable(True)
        self.sub_attr1.setMinimumWidth(100)
        self.sub_attr1.addItems(["伤害", "灵力", "敏捷", "耐力", "体质", "力量", "魔力", "气血", "魔法"])
        sub_layout.addWidget(self.sub_attr1)

        sub_layout.addWidget(QLabel("附属2:"))
        self.sub_attr2 = QComboBox()
        self.sub_attr2.setEditable(True)
        self.sub_attr2.setMinimumWidth(100)
        self.sub_attr2.addItems(["伤害", "灵力", "敏捷", "耐力", "体质", "力量", "魔力", "气血", "魔法"])
        sub_layout.addWidget(self.sub_attr2)

        equip_layout.addLayout(sub_layout)

        container_layout.addWidget(equip_group)

        # 坐骑管理组
        mount_group = QGroupBox("坐骑管理")
        mount_layout = QVBoxLayout(mount_group)

        # 第一行：获取坐骑和修改坐骑按钮
        mount_btn_layout = QHBoxLayout()
        self.get_mount_btn = QPushButton("获取坐骑")
        self.get_mount_btn.clicked.connect(self.get_mount)
        mount_btn_layout.addWidget(self.get_mount_btn)

        self.modify_mount_btn = QPushButton("修改坐骑")
        self.modify_mount_btn.clicked.connect(self.modify_mount)
        mount_btn_layout.addWidget(self.modify_mount_btn)
        mount_btn_layout.addStretch()

        mount_layout.addLayout(mount_btn_layout)

        # 坐骑选择
        mount_select_layout = QHBoxLayout()
        mount_select_layout.addWidget(QLabel("选择坐骑:"))
        self.mount_selector = QComboBox()
        self.mount_selector.setMinimumWidth(200)
        self.mount_selector.setPlaceholderText("获取坐骑后在操作")
        mount_select_layout.addWidget(self.mount_selector)
        mount_layout.addLayout(mount_select_layout)

        # 坐骑属性输入
        mount_attr_layout = QGridLayout()
        mount_layout.addLayout(mount_attr_layout)

        # 等级、成长、技能点
        self.mount_level_input = QLineEdit()
        self.mount_level_input.setPlaceholderText("坐骑等级")
        self.mount_level_input.setMaximumWidth(80)
        mount_attr_layout.addWidget(QLabel("等级:"), 0, 0)
        mount_attr_layout.addWidget(self.mount_level_input, 0, 1)

        self.mount_growth_input = QLineEdit()
        self.mount_growth_input.setPlaceholderText("坐骑成长")
        self.mount_growth_input.setMaximumWidth(80)
        mount_attr_layout.addWidget(QLabel("成长:"), 0, 2)
        mount_attr_layout.addWidget(self.mount_growth_input, 0, 3)

        self.mount_skill_point_input = QLineEdit()
        self.mount_skill_point_input.setPlaceholderText("技能点")
        self.mount_skill_point_input.setMaximumWidth(80)
        mount_attr_layout.addWidget(QLabel("技能点:"), 0, 4)
        mount_attr_layout.addWidget(self.mount_skill_point_input, 0, 5)

        # 坐骑技能
        self.mount_skill_fields = [f"技能{i}" for i in range(1, 6)]
        self.mount_skill_inputs = {}
        for i, field in enumerate(self.mount_skill_fields):
            row = 1 + (i // 3)
            col = i % 3

            label = QLabel(f"{field}:")
            input_field = QLineEdit()
            input_field.setPlaceholderText("输入坐骑技能")
            input_field.setMaximumWidth(100)

            mount_attr_layout.addWidget(label, row, col * 2)
            mount_attr_layout.addWidget(input_field, row, col * 2 + 1)
            self.mount_skill_inputs[field] = input_field

        # 坐骑技能列表
        self.mount_skills = [
            "反震", "吸血", "反击", "连击", "飞行", "感知", "再生", "冥思", "慧根",
            "必杀", "幸运", "神迹", "招架", "永恒", "偷袭", "毒", "驱鬼", "鬼魂术",
            "魔之心", "神佑复生", "精神集中", "法术连击", "法术暴击", "法术波动",
            "土属性吸收", "火属性吸收", "水属性吸收"
        ]

        # 坐骑说明
        mount_help = QTextEdit()
        mount_help.setReadOnly(True)
        mount_help.setMaximumHeight(80)
        mount_help.setPlainText(
            "坐骑技能可填入:\n"
            "反震,吸血,反击,连击,飞行,感知,再生,冥思,慧根,必杀,幸运,神迹,招架,永恒,偷袭,毒,驱鬼,鬼魂术,\n"
            "魔之心,神佑复生,精神集中,法术连击,法术暴击,法术波动,土属性吸收,火属性吸收,水属性吸收\n"
            "\n"
            "不修改或不添加不用输入,坐骑修改会重置技能和属性"
        )
        mount_layout.addWidget(mount_help)

        container_layout.addWidget(mount_group)

        scroll.setWidget(container)
        self.layout.addWidget(scroll)

    def get_pet_info(self):
        """获取宝宝信息"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(8, "获取宝宝信息", {"玩家id": char_id})
        self.add_log(f"已发送获取宝宝信息请求: {char_id}")

    def on_pet_selected(self, pet_name: str):
        """宝宝选择改变时"""
        # 解析宝宝索引
        if "-" in pet_name:
            try:
                pet_index = int(pet_name.split("-")[0])
                self.load_pet_data(pet_index)
            except:
                pass

    def load_pet_data(self, pet_index: int):
        """加载指定宝宝的数据"""
        if pet_index not in self.pet_data:
            return

        pet_info = self.pet_data[pet_index]
        self.add_log(f"已加载宝宝: {pet_info.get('名称', '未知')} (索引: {pet_index})")

    def modify_pet(self):
        """修改宝宝属性"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        if not self.pet_data:
            self.show_error("请先获取宝宝信息")
            return

        selected_pet = self.pet_selector.currentText()
        if not selected_pet or selected_pet == "请先获取宝宝":
            self.show_error("请选择要修改的宝宝")
            return

        try:
            pet_index = int(selected_pet.split("-")[0])
        except:
            self.show_error("宝宝选择格式错误")
            return

        # 收集修改数据
        modify_data = {
            "属性": {},
            "技能": {},
            "天生": {}
        }

        # 收集属性数据
        for field in self.pet_attr_fields:
            value = self.pet_attr_inputs[field].text().strip()
            if value:
                modify_data["属性"][field] = value
                self.pet_attr_inputs[field].clear()

        # 收集技能数据
        for i, field in enumerate(self.pet_skill_fields, 1):
            value = self.pet_skill_inputs[field].text().strip()
            if value:
                modify_data["技能"][i] = value
                self.pet_skill_inputs[field].clear()

        # 收集天生技能数据
        for i, field in enumerate(self.innate_fields, 1):
            value = self.innate_inputs[field].text().strip()
            if value:
                modify_data["天生"][i] = value
                self.innate_inputs[field].clear()

        # 检查是否有数据要修改
        if not any(modify_data.values()):
            self.show_error("没有输入任何修改数据")
            return

        self.send_command(8, "确定修改", {
            "玩家id": char_id,
            "修改数据": modify_data,
            "召唤兽编号": pet_index
        })
        self.add_log(f"已发送宝宝修改请求: 索引{pet_index}")

    def activate_merit(self):
        """激活功德录"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(8, "激活功德录", {"玩家id": char_id})
        self.add_log(f"已发送激活功德录请求: {char_id}")

    def modify_merit(self):
        """修改功德录"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 收集功德录数据
        modify_data = {}
        for i in range(6):
            merit_type = self.merit_type_combos[i].currentText().strip()
            merit_value = self.merit_value_inputs[i].text().strip()

            if merit_type and merit_value:
                if not merit_value.isdigit():
                    self.add_log(f"错误: 词条{i+1}数额必须为纯数字")
                    return
                modify_data[i+1] = {"类型": merit_type, "数额": int(merit_value)}
                self.merit_value_inputs[i].clear()

        if not modify_data:
            self.show_error("没有输入任何功德录数据")
            return

        self.send_command(8, "修改功德录", {"玩家id": char_id, "修改数据": modify_data})
        self.add_log(f"已发送修改功德录请求: {char_id}")

    def custom_equip(self):
        """定制宝宝装备"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 收集装备数据
        equip_data = {
            "主类型": self.equip_type.currentText()
        }

        for field in self.equip_fields:
            value = self.equip_inputs[field].text().strip()
            if value:
                if field == "等级" and not value.isdigit():
                    self.add_log(f"错误: {field}必须为纯数字")
                    return
                equip_data[field] = value

        # 添加附属属性
        equip_data["类型1"] = self.sub_attr1.currentText()
        equip_data["类型2"] = self.sub_attr2.currentText()

        self.send_command(8, "定制宝宝装备", {"玩家id": char_id, "装备数据": equip_data})
        self.add_log(f"已发送宝宝装备定制请求: {char_id}")

    def add_log(self, message: str):
        """添加日志"""
        print(f"[宝宝管理] {message}")

    def show_error(self, message: str):
        """显示错误信息框"""
        self.show_error_message(message)

    def set_client(self, client):
        """设置网络客户端"""
        super().set_client(client)
        # 移除on_receive设置，由MainWindow统一处理
    def get_mount(self):
        """获取坐骑信息"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        self.send_command(8, "获取坐骑", {"玩家id": char_id})
        self.add_log(f"已发送获取坐骑请求: {char_id}")

    def modify_mount(self):
        """修改坐骑属性"""
        char_id = self.get_character_id()
        if not char_id:
            self.show_error("请输入角色ID")
            return
        if not char_id.isdigit():
            self.show_error("角色ID必须为纯数字")
            return

        # 验证必填字段
        level = self.mount_level_input.text().strip()
        growth = self.mount_growth_input.text().strip()
        skill_point = self.mount_skill_point_input.text().strip()

        if not level:
            self.show_error("请输入坐骑等级")
            return
        if not growth:
            self.show_error("请输入坐骑成长")
            return
        if not skill_point:
            self.show_error("请输入坐骑技能点")
            return

        if not level.isdigit():
            self.show_error("坐骑等级必须为数字")
            return
        if not growth.replace('.', '').isdigit():
            self.show_error("坐骑成长必须为数字")
            return
        if not skill_point.isdigit():
            self.show_error("坐骑技能点必须为数字")
            return

        # 收集技能数据
        skill_data = []
        for field in self.mount_skill_fields:
            skill = self.mount_skill_inputs[field].text().strip()
            if skill and skill in self.mount_skills:
                skill_data.append(skill)
            elif skill and skill not in self.mount_skills:
                self.add_log(f"警告: {field}的输入技能有误，已去除该技能")

        # 发送修改坐骑命令
        modify_data = {
            "等级": int(level),
            "成长": float(growth),
            "技能点": int(skill_point),
            "技能数据": skill_data
        }

        self.send_command(8, "坐骑修改", {
            "玩家id": char_id,
            "修改数据": modify_data
        })

        self.add_log("已发送修改坐骑请求")

        # 清空输入框
        self.mount_level_input.clear()
        self.mount_growth_input.clear()
        self.mount_skill_point_input.clear()
        for field in self.mount_skill_fields:
            self.mount_skill_inputs[field].clear()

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
            self.show_error("无法获取玩家ID，请检查主窗口")
            return False
