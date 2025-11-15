#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
宝宝管理模块 - 序号=8 Discord风格
实现召唤兽信息获取、属性修改、技能修改、天生技能修改、坐骑管理、功德录、宝宝装备等
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QComboBox, QFrame,
    QGridLayout, QScrollArea
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from .base_module import BaseModule


class DiscordButton(QPushButton):
    """Discord风格按钮"""
    def __init__(self, text, color_type="primary", parent=None):
        super().__init__(text, parent)
        self.color_type = color_type
        self.setFont(QFont("Segoe UI", 10, QFont.Weight.Medium))
        self.setMinimumHeight(36)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.update_style()
        
    def update_style(self):
        # 简化风格逻辑
        styles = {
            "primary":    ("#5865F2", "#4752C4", "#3C45A5"),
            "success":    ("#3BA55C", "#2D7D46", "#276D3D"),
            "danger":     ("#ED4245", "#C03537", "#A22C2E"),
            "secondary":  ("#4F545C", "#5D6269", "#484C54")
        }
        bg, hover, pressed = styles.get(self.color_type, styles["secondary"])

        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg};
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px 16px;
                font-weight: 500;
            }}
            QPushButton:hover {{ background-color: {hover}; }}
            QPushButton:pressed {{ background-color: {pressed}; }}
        """)


class DiscordLineEdit(QLineEdit):
    """Discord风格输入框"""
    def __init__(self, placeholder="", parent=None):
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.setFont(QFont("Microsoft YaHei", 10))
        self.setMinimumHeight(32)
        self.setStyleSheet("""
            QLineEdit {
                background-color: #1E1F22;
                color: #F2F3F5;
                border: 1px solid transparent;
                border-radius: 4px;
                padding: 6px 10px;
            }
            QLineEdit:hover { border: 1px solid #3F4147; }
            QLineEdit:focus { border: 1px solid #5865F2; }
            QLineEdit::placeholder { color: #5C5F66; }
        """)


class DiscordComboBox(QComboBox):
    """Discord风格下拉框"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFont(QFont("Microsoft YaHei", 10))
        self.setMinimumHeight(28)
        self.setStyleSheet("""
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


class SectionCard(QFrame):
    """区域卡片"""
    def __init__(self, title="", subtitle="", icon="", parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame {
                background-color: #2B2D31;
                border-radius: 8px;
                padding: 0px;
            }
        """)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)
        layout.setSpacing(12)

        if title:
            header_layout = QHBoxLayout()
            header_layout.setSpacing(10)

            title_label = QLabel(f"{icon} {title}" if icon else title)
            title_label.setStyleSheet("""
                QLabel {
                    color: #F2F3F5;
                    font-size: 18px;
                    font-weight: 700;
                }
            """)
            header_layout.addWidget(title_label)

            if subtitle:
                sub_label = QLabel(subtitle)
                sub_label.setStyleSheet("""
                    QLabel {
                        color: #949BA4;
                        font-size: 12px;
                    }
                """)
                header_layout.addWidget(sub_label)

            header_layout.addStretch()
            layout.addLayout(header_layout)

        self.content_layout = QVBoxLayout()
        self.content_layout.setSpacing(10)
        layout.addLayout(self.content_layout)


class CompactInput(QWidget):
    """紧凑型输入组件"""
    def __init__(self, label="", placeholder="", width=100, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        
        if label:
            lbl = QLabel(label)
            lbl.setStyleSheet("""
                QLabel {
                    color: #B5BAC1;
                    font-size: 12px;
                    font-weight: 600;
                }
            """)
            layout.addWidget(lbl)

        self.input = DiscordLineEdit(placeholder)
        if width:
            self.input.setMaximumWidth(width)
        layout.addWidget(self.input)

    def text(self):
        return self.input.text()

    def setText(self, text):
        self.input.setText(text)

    def clear(self):
        self.input.clear()


class PetModule(BaseModule):
    """宝宝管理模块 - Discord风格重新设计"""
    def __init__(self, client=None):
        super().__init__(client)
        self.main_window = None
        self.pet_data = {}
        self.ui_inputs = {}  # 集中管理所有UI输入控件
        
        # 定义常用字段，方便复用和管理
        self.pet_attr_fields = [
            ("等级", "0"), ("模型", ""), ("种类", ""), ("潜力", ""), ("寿命", ""), ("成长", ""),
            ("攻击资质", "0"), ("防御资质", "0"), ("体力资质", "0"), ("法力资质", "0"), ("速度资质", "0"), ("躲闪资质", "0")
        ]
        self.pet_skill_fields = [f"技能{i:02d}" for i in range(1, 21)]
        self.innate_fields = [f"天生{i:02d}" for i in range(1, 5)]
        self.equip_fields = [("属性", ""), ("等级", "0"), ("属性1", ""), ("属性2", ""), ("特效", "")]
        self.mount_skills_list = [
            "反震", "吸血", "反击", "连击", "飞行", "感知", "再生", "冥思", "慧根",
            "必杀", "幸运", "神迹", "招架", "永恒", "偷袭", "毒", "驱鬼", "鬼魂术",
            "魔之心", "神佑复生", "精神集中", "法术连击", "法术暴击", "法术波动",
            "土属性吸收", "火属性吸收", "水属性吸收"
        ]
        self.merit_types_list = [
            "气血", "伤害", "防御", "速度", "穿刺等级", "治疗能力",
            "固定伤害", "法术伤害", "法术防御", "气血回复效果",
            "封印命中等级", "抵抗封印等级", "法术暴击等级", "物理暴击等级",
            "抗法术暴击等级", "抗物理暴击等级"
        ]
        self.common_attrs_list = ["伤害", "灵力", "敏捷", "耐力", "体质", "力量", "魔力", "气血", "魔法"]

    def set_main_window(self, main_window):
        self.main_window = main_window

    def get_character_id(self) -> str:
        if self.main_window and hasattr(self.main_window, 'get_player_id'):
            return self.main_window.get_player_id()
        return ""

    def validate_character_id(self) -> bool:
        if self.main_window and hasattr(self.main_window, 'validate_player_id'):
            return self.main_window.validate_player_id()
        self.show_error("无法获取玩家ID")
        return False

    def _create_input_widgets(self, parent_layout, fields_info, input_dict_key, columns=1, input_width=180):
        """
        辅助方法，用于在网格布局中批量创建 CompactInput 控件。
        fields_info: 列表，每个元素可以是字符串 (label) 或元组 (label, placeholder)。
        input_dict_key: 用于在 self.ui_inputs 中存储这些控件的键名。
        """
        if input_dict_key not in self.ui_inputs:
            self.ui_inputs[input_dict_key] = {}
        
        grid_layout = QGridLayout()
        grid_layout.setSpacing(10)
        grid_layout.setHorizontalSpacing(16)

        for i, field_data in enumerate(fields_info):
            label = field_data[0] if isinstance(field_data, tuple) else field_data
            placeholder = field_data[1] if isinstance(field_data, tuple) else label
            
            r, c = divmod(i, columns)
            inp = CompactInput(label, placeholder, input_width)
            grid_layout.addWidget(inp, r, c)
            self.ui_inputs[input_dict_key][label] = inp  # 以label作为子键名存储
        
        parent_layout.addLayout(grid_layout)

    def init_ui(self):
        """初始化界面"""
        self.setStyleSheet("background-color: #202225; border-radius: 4px;")

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(20)

        # ========== 宝宝选择栏 ==========
        select_bar = SectionCard()
        select_bar.setStyleSheet("""QFrame { border-radius: 8px; border: 2px solid #5865F2; }""")
        
        select_widgets_layout = QHBoxLayout()
        select_widgets_layout.setSpacing(12)

        select_label = QLabel("当前宝宝")
        select_label.setStyleSheet("QLabel { color: #B5BAC1; font-size: 13px; font-weight: 600; }")
        select_widgets_layout.addWidget(select_label)

        self.ui_inputs["pet_selector"] = DiscordComboBox()
        self.ui_inputs["pet_selector"].setEditable(False)
        self.ui_inputs["pet_selector"].setPlaceholderText("请先获取宝宝信息")
        self.ui_inputs["pet_selector"].setMinimumWidth(250)
        self.ui_inputs["pet_selector"].currentTextChanged.connect(self.on_pet_selected)
        select_widgets_layout.addWidget(self.ui_inputs["pet_selector"])

        self.get_pet_btn = DiscordButton("📥 获取宝宝", "secondary")
        self.get_pet_btn.clicked.connect(self.get_pet_info)
        select_widgets_layout.addWidget(self.get_pet_btn)

        self.modify_pet_btn = DiscordButton("✅ 确定修改", "success")
        self.modify_pet_btn.clicked.connect(self.modify_pet)
        select_widgets_layout.addWidget(self.modify_pet_btn)

        select_widgets_layout.addStretch()
        select_bar.content_layout.addLayout(select_widgets_layout)
        main_layout.addWidget(select_bar)

        # ========== 滚动区域 ==========
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("""
            QScrollArea { background: transparent; border: none; }
            QScrollBar:vertical { background: #2B2D31; width: 12px; border-radius: 6px; }
            QScrollBar::handle:vertical { background: #1A1B1E; border-radius: 6px; min-height: 30px; }
            QScrollBar::handle:vertical:hover { background: #232428; }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
        """)

        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(16)
        content_layout.setContentsMargins(0, 0, 0, 0)

        # 两列布局
        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(16)

        # 左列
        left_col_layout = QVBoxLayout()
        left_col_layout.setSpacing(16)
        left_col_layout.addWidget(self._create_pet_attr_card())
        left_col_layout.addWidget(self._create_pet_skill_card())
        left_col_layout.addStretch()

        # 右列
        right_col_layout = QVBoxLayout()
        right_col_layout.setSpacing(16)
        right_col_layout.addWidget(self._create_innate_card())
        right_col_layout.addWidget(self._create_merit_card())
        right_col_layout.addWidget(self._create_equip_card())
        right_col_layout.addStretch()

        columns_layout.addLayout(left_col_layout, 1)
        columns_layout.addLayout(right_col_layout, 1)
        content_layout.addLayout(columns_layout)

        content_layout.addWidget(self._create_mount_card())  # 全宽

        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

    def _create_pet_attr_card(self):
        """创建召唤兽属性卡片"""
        card = SectionCard("召唤兽属性", "修改宝宝的基础属性", "⚔️")
        # 修改为4列布局，宽度减少50%（180 -> 90）
        self._create_input_widgets(card.content_layout, self.pet_attr_fields, "pet_attrs", columns=4, input_width=90)
        return card

    def _create_pet_skill_card(self):
        """创建召唤兽技能卡片"""
        card = SectionCard("召唤兽技能", "最多20个技能位", "📜")
        # 修改为3列布局，宽度减少40%+（180 -> 126 -> 112）
        self._create_input_widgets(card.content_layout, self.pet_skill_fields, "pet_skills", columns=4, input_width=112)
        return card

    def _create_innate_card(self):
        """创建天生技能卡片"""
        card = SectionCard("天生技能", "宝宝的天生技能", "✨")
        # 修改为4列布局，宽度减少40%+（180 -> 126 -> 114）
        self._create_input_widgets(card.content_layout, self.innate_fields, "innate_skills", columns=4, input_width=114)
        return card

    def _create_merit_card(self):
        """创建功德录卡片 - 重新设计为2列布局"""
        card = SectionCard("功德录", "提升宝宝战力", "📖")

        # 操作按钮
        btn_row_layout = QHBoxLayout()
        btn_row_layout.setSpacing(8)
        self.get_merit_btn = DiscordButton("激活", "secondary")
        self.get_merit_btn.clicked.connect(self.activate_merit)
        btn_row_layout.addWidget(self.get_merit_btn)

        self.modify_merit_btn = DiscordButton("修改", "success")
        self.modify_merit_btn.clicked.connect(self.modify_merit)
        btn_row_layout.addWidget(self.modify_merit_btn)
        btn_row_layout.addStretch()
        card.content_layout.addLayout(btn_row_layout)

        # 功德录词条 - 2列布局
        self.ui_inputs["merit_types_combos"] = {}
        self.ui_inputs["merit_values_inputs"] = {}
        
        grid_layout = QGridLayout()
        grid_layout.setSpacing(10)
        grid_layout.setHorizontalSpacing(16)
        
        for i in range(6):
            row = i // 2  # 2列布局
            col = i % 2
            
            # 创建一个水平容器来放置词条组件
            merit_widget = QWidget()
            merit_layout = QHBoxLayout(merit_widget)
            merit_layout.setContentsMargins(0, 0, 0, 0)
            merit_layout.setSpacing(5)  # 固定间距5

            lbl = QLabel(f"词条{i+1}")
            lbl.setStyleSheet("QLabel { color: #B5BAC1; font-size: 12px; min-width: 40px; }")
            merit_layout.addWidget(lbl)

            combo = DiscordComboBox()
            combo.setEditable(False)
            combo.addItems(self.merit_types_list)
            combo.setMinimumWidth(70)  # 减少50%宽度（140 -> 70）
            combo.setMaximumWidth(70)
            self.ui_inputs["merit_types_combos"][i] = combo
            merit_layout.addWidget(combo)

            # 添加数值标签
            value_lbl = QLabel("数值")
            value_lbl.setStyleSheet("QLabel { color: #B5BAC1; font-size: 12px; }")
            merit_layout.addWidget(value_lbl)

            value_input = DiscordLineEdit("0")
            value_input.setMaximumWidth(40)  # 减少50%宽度（80 -> 40）
            self.ui_inputs["merit_values_inputs"][i] = value_input
            merit_layout.addWidget(value_input)
            
            merit_layout.addStretch()
            
            grid_layout.addWidget(merit_widget, row, col)
        
        card.content_layout.addLayout(grid_layout)
        return card

    def _create_equip_card(self):
        """创建宝宝装备卡片"""
        card = SectionCard("装备定制", "定制宝宝专属装备", "🛡️")

        # 类型和发送
        type_row_layout = QHBoxLayout()
        type_row_layout.setSpacing(10)

        type_lbl = QLabel("类型")
        type_lbl.setStyleSheet("QLabel { color: #B5BAC1; font-size: 12px; font-weight: 600; }")
        type_row_layout.addWidget(type_lbl)

        self.ui_inputs["equip_type"] = DiscordComboBox()
        self.ui_inputs["equip_type"].addItems(["护腕", "项圈", "铠甲"])
        self.ui_inputs["equip_type"].setMaximumWidth(120)
        type_row_layout.addWidget(self.ui_inputs["equip_type"])

        self.custom_equip_btn = DiscordButton("📤 发送装备", "primary")
        self.custom_equip_btn.clicked.connect(self.custom_equip)
        type_row_layout.addWidget(self.custom_equip_btn)
        type_row_layout.addStretch()
        card.content_layout.addLayout(type_row_layout)

        # 属性输入 (使用辅助方法)
        self._create_input_widgets(card.content_layout, self.equip_fields, "equip_attrs", columns=5, input_width=72)

        # 附属属性
        sub_attr_row_layout = QHBoxLayout()
        sub_attr_row_layout.setSpacing(10)
        
        sub_lbl1 = QLabel("附属1")
        sub_lbl1.setStyleSheet("QLabel { color: #B5BAC1; font-size: 12px; font-weight: 600; }")
        sub_attr_row_layout.addWidget(sub_lbl1)
        self.ui_inputs["sub_attr1"] = DiscordComboBox()
        self.ui_inputs["sub_attr1"].setEditable(False)
        self.ui_inputs["sub_attr1"].addItems(self.common_attrs_list)
        self.ui_inputs["sub_attr1"].setMaximumWidth(120)
        sub_attr_row_layout.addWidget(self.ui_inputs["sub_attr1"])

        sub_lbl2 = QLabel("附属2")
        sub_lbl2.setStyleSheet("QLabel { color: #B5BAC1; font-size: 12px; font-weight: 600; }")
        sub_attr_row_layout.addWidget(sub_lbl2)
        self.ui_inputs["sub_attr2"] = DiscordComboBox()
        self.ui_inputs["sub_attr2"].setEditable(False)
        self.ui_inputs["sub_attr2"].addItems(self.common_attrs_list)
        self.ui_inputs["sub_attr2"].setMaximumWidth(120)
        sub_attr_row_layout.addWidget(self.ui_inputs["sub_attr2"])
        sub_attr_row_layout.addStretch()
        card.content_layout.addLayout(sub_attr_row_layout)
        return card

    def _create_mount_card(self):
        """创建坐骑管理卡片"""
        card = SectionCard("坐骑管理", "管理你的专属坐骑", "🐴")

        # 操作栏
        mount_action_row_layout = QHBoxLayout()
        mount_action_row_layout.setSpacing(10)
        mount_action_row_layout.addWidget(QLabel("选择坐骑"))
        self.ui_inputs["mount_selector"] = DiscordComboBox()
        self.ui_inputs["mount_selector"].setEditable(False)
        self.ui_inputs["mount_selector"].setPlaceholderText("获取坐骑后操作")
        self.ui_inputs["mount_selector"].setMinimumWidth(200)
        mount_action_row_layout.addWidget(self.ui_inputs["mount_selector"])

        self.get_mount_btn = DiscordButton("📥 获取坐骑", "secondary")
        self.get_mount_btn.clicked.connect(self.get_mount)
        mount_action_row_layout.addWidget(self.get_mount_btn)

        self.modify_mount_btn = DiscordButton("✅ 修改坐骑", "success")
        self.modify_mount_btn.clicked.connect(self.modify_mount)
        mount_action_row_layout.addWidget(self.modify_mount_btn)
        mount_action_row_layout.addStretch()
        card.content_layout.addLayout(mount_action_row_layout)

        # 基础属性
        base_mount_attr_row_layout = QHBoxLayout()
        base_mount_attr_row_layout.setSpacing(12)
        
        self.ui_inputs["mount_attrs"] = {}
        self.ui_inputs["mount_attrs"]["等级"] = CompactInput("等级", "等级", 80)
        base_mount_attr_row_layout.addWidget(self.ui_inputs["mount_attrs"]["等级"])
        self.ui_inputs["mount_attrs"]["成长"] = CompactInput("成长", "成长", 80)
        base_mount_attr_row_layout.addWidget(self.ui_inputs["mount_attrs"]["成长"])
        self.ui_inputs["mount_attrs"]["技能点"] = CompactInput("技能点", "技能点", 80)
        base_mount_attr_row_layout.addWidget(self.ui_inputs["mount_attrs"]["技能点"])
        base_mount_attr_row_layout.addStretch()
        card.content_layout.addLayout(base_mount_attr_row_layout)

        # 技能输入 (使用辅助方法)
        mount_skill_fields_display = [f"技能{i}" for i in range(1, 6)]
        self._create_input_widgets(card.content_layout, mount_skill_fields_display, "mount_skills", columns=5, input_width=112)

        # 提示信息
        tip = QLabel("💡 可用技能: " + "、".join(self.mount_skills_list[:10]) + "...")
        tip.setWordWrap(True)
        tip.setStyleSheet("""
            QLabel {
                color: #949BA4;
                font-size: 11px;
                background-color: #1E1F22;
                border-radius: 4px;
                padding: 8px;
            }
        """)
        card.content_layout.addWidget(tip)
        return card

    # ========== 业务逻辑保持不变 ==========
    def get_pet_info(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return
        self.send_command(8, "获取宝宝信息", {"玩家id": char_id})
        self.add_log(f"已发送获取宝宝信息请求: {char_id}")

    def on_pet_selected(self, pet_name: str):
        if "-" in pet_name:
            try:
                pet_index = int(pet_name.split("-")[0])
                # 在实际应用中，这里会根据 pet_index 从服务器或本地数据源加载宠物详细信息
                self.load_pet_data(pet_index)
            except ValueError:
                pass  # 忽略无效的宠物选择格式

    def load_pet_data(self, pet_index: int):
        """
        加载指定宝宝的数据到UI界面。
        在实际应用中，此方法会从后端获取数据，然后填充到各个输入框。
        当前示例仅为演示，假设 pet_data 已存在。
        """
        if pet_index not in self.pet_data:
            self.add_log(f"宝宝索引 {pet_index} 没有缓存数据。请先从游戏内获取。")
            # 可以在此处触发重新获取数据的请求或显示错误信息
            return

        pet_info = self.pet_data[pet_index]
        self.add_log(f"已加载宝宝: {pet_info.get('名称', '未知')} (索引: {pet_index})")

        # 填充召唤兽属性
        for field_label, _ in self.pet_attr_fields:
            if field_label in self.ui_inputs["pet_attrs"]:
                self.ui_inputs["pet_attrs"][field_label].setText(str(pet_info.get(field_label, "")))

        # 填充召唤兽技能
        for i, field_label in enumerate(self.pet_skill_fields):
            if field_label in self.ui_inputs["pet_skills"]:
                skill_name = pet_info.get("技能列表", {}).get(i + 1, "")  # 假设技能列表是1-based索引
                self.ui_inputs["pet_skills"][field_label].setText(skill_name)
        
        # 填充天生技能
        for i, field_label in enumerate(self.innate_fields):
            if field_label in self.ui_inputs["innate_skills"]:
                innate_skill = pet_info.get("天生技能列表", {}).get(i + 1, "")
                self.ui_inputs["innate_skills"][field_label].setText(innate_skill)

        # 功德录、装备、坐骑的加载逻辑类似，需根据实际数据结构实现。

    def modify_pet(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return

        selected_pet_text = self.ui_inputs["pet_selector"].currentText()
        if not selected_pet_text or "-" not in selected_pet_text:
            self.show_error("请选择要修改的宝宝")
            return

        try:
            pet_index = int(selected_pet_text.split("-")[0])
        except ValueError:
            self.show_error("宝宝选择格式错误")
            return

        modify_data = {"属性": {}, "技能": {}, "天生": {}}

        # 收集宝宝属性修改
        for field_label, _ in self.pet_attr_fields:
            input_widget = self.ui_inputs["pet_attrs"].get(field_label)
            if input_widget:
                value = input_widget.text().strip()
                if value:
                    modify_data["属性"][field_label] = value
                    input_widget.clear()

        # 收集宝宝技能修改
        for i, field_label in enumerate(self.pet_skill_fields, 1):
            input_widget = self.ui_inputs["pet_skills"].get(field_label)
            if input_widget:
                value = input_widget.text().strip()
                if value:
                    modify_data["技能"][i] = value
                    input_widget.clear()

        # 收集天生技能修改
        for i, field_label in enumerate(self.innate_fields, 1):
            input_widget = self.ui_inputs["innate_skills"].get(field_label)
            if input_widget:
                value = input_widget.text().strip()
                if value:
                    modify_data["天生"][i] = value
                    input_widget.clear()

        if not any(modify_data.values()):  # 检查是否有任何子字典包含数据
            self.show_error("没有输入任何修改数据")
            return

        self.send_command(8, "确定修改", {
            "玩家id": char_id,
            "修改数据": modify_data,
            "召唤兽编号": pet_index
        })
        self.add_log(f"已发送宝宝修改请求: 索引{pet_index}, 数据: {modify_data}")

    def activate_merit(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return
        self.send_command(8, "激活功德录", {"玩家id": char_id})
        self.add_log(f"已发送激活功德录请求: {char_id}")

    def modify_merit(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return

        modify_data = {}
        for i in range(6):
            merit_type_combo = self.ui_inputs["merit_types_combos"].get(i)
            merit_value_input = self.ui_inputs["merit_values_inputs"].get(i)

            if merit_type_combo and merit_value_input:
                merit_type = merit_type_combo.currentText().strip()
                merit_value_str = merit_value_input.text().strip()

                if merit_type and merit_value_str:
                    if not merit_value_str.isdigit():
                        self.show_error(f"词条{i+1}数额必须为纯数字")
                        return
                    modify_data[i + 1] = {"类型": merit_type, "数额": int(merit_value_str)}
                    merit_value_input.clear()  # 使用后清空输入框

        if not modify_data:
            self.show_error("没有输入任何功德录数据")
            return

        self.send_command(8, "修改功德录", {"玩家id": char_id, "修改数据": modify_data})
        self.add_log(f"已发送修改功德录请求: {char_id}, 数据: {modify_data}")

    def custom_equip(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return

        equip_data = {"主类型": self.ui_inputs["equip_type"].currentText()}
        
        # 收集装备属性修改
        for field_label, _ in self.equip_fields:
            input_widget = self.ui_inputs["equip_attrs"].get(field_label)
            if input_widget:
                value = input_widget.text().strip()
                if value:
                    if field_label == "等级" and not value.isdigit():
                        self.show_error("装备等级必须为纯数字")
                        return
                    equip_data[field_label] = value
                    input_widget.clear()  # 使用后清空输入框

        equip_data["类型1"] = self.ui_inputs["sub_attr1"].currentText()
        equip_data["类型2"] = self.ui_inputs["sub_attr2"].currentText()

        self.send_command(8, "定制宝宝装备", {"玩家id": char_id, "装备数据": equip_data})
        self.add_log(f"已发送宝宝装备定制请求: {char_id}, 数据: {equip_data}")

    def get_mount(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return
        self.send_command(8, "获取坐骑", {"玩家id": char_id})
        self.add_log(f"已发送获取坐骑请求: {char_id}")

    def modify_mount(self):
        char_id = self.get_character_id()
        if not char_id or not char_id.isdigit():
            self.show_error("请输入有效的角色ID")
            return

        level_input = self.ui_inputs["mount_attrs"].get("等级")
        growth_input = self.ui_inputs["mount_attrs"].get("成长")
        skill_point_input = self.ui_inputs["mount_attrs"].get("技能点")

        level = level_input.text().strip() if level_input else ""
        growth = growth_input.text().strip() if growth_input else ""
        skill_point = skill_point_input.text().strip() if skill_point_input else ""

        if not all([level, growth, skill_point]):
            self.show_error("请输入完整的坐骑基础属性")
            return

        if not level.isdigit() or not skill_point.isdigit():
            self.show_error("等级和技能点必须为数字")
            return

        try:
            growth_float = float(growth)
        except ValueError:
            self.show_error("成长必须为数字")
            return

        skill_data = []
        for i in range(1, 6):  # 坐骑技能从1到5
            field_label = f"技能{i}"
            skill_input = self.ui_inputs["mount_skills"].get(field_label)
            if skill_input:
                skill_name = skill_input.text().strip()
                if skill_name:
                    if skill_name in self.mount_skills_list:
                        skill_data.append(skill_name)
                    else:
                        self.add_log(f"警告: {field_label}的技能'{skill_name}'无效或不在已知列表中")
                    skill_input.clear()  # 使用后清空输入框

        modify_data = {
            "等级": int(level),
            "成长": growth_float,
            "技能点": int(skill_point),
            "技能数据": skill_data
        }

        self.send_command(8, "坐骑修改", {"玩家id": char_id, "修改数据": modify_data})
        self.add_log(f"已发送修改坐骑请求: {char_id}, 数据: {modify_data}")

        # 清空坐骑基础属性输入
        level_input.clear()
        growth_input.clear()
        skill_point_input.clear()

    def add_log(self, message: str):
        print(f"[宝宝管理] {message}")

    def show_error(self, message: str):
        self.show_error_message(message)

    def set_client(self, client):
        super().set_client(client)