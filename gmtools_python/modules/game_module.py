#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏管理模块 - 序号=6
实现49项游戏控制功能
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QTextEdit, QGroupBox,
    QGridLayout, QScrollArea
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class GameModule(BaseModule):
    """游戏管理模块"""

    def __init__(self, client=None):
        super().__init__(client)
        # 移除 init_ui() 调用，改为在 setup_ui() 中调用

    def init_ui(self):
        """初始化界面"""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # 广播公告组
        broadcast_group = QGroupBox("广播公告")
        broadcast_layout = QVBoxLayout(broadcast_group)

        # 第一行：公告输入和按钮
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("公告内容:"))
        self.announcement_input = QLineEdit()
        self.announcement_input.setPlaceholderText("请输入公告内容")
        row1.addWidget(self.announcement_input)

        self.send_broadcast_btn = QPushButton("发送广播")
        self.send_broadcast_btn.clicked.connect(self.send_broadcast)
        row1.addWidget(self.send_broadcast_btn)

        self.send_announcement_btn = QPushButton("发送公告")
        self.send_announcement_btn.clicked.connect(self.send_announcement)
        row1.addWidget(self.send_announcement_btn)

        broadcast_layout.addLayout(row1)

        # 第二行：数值设置
        row2 = QHBoxLayout()
        row2.addWidget(QLabel("数值倍率:"))
        self.rate_input = QLineEdit()
        self.rate_input.setPlaceholderText("请输入数值倍率")
        row2.addWidget(self.rate_input)

        self.exp_rate_btn = QPushButton("经验倍率")
        self.exp_rate_btn.clicked.connect(self.set_exp_rate)
        row2.addWidget(self.exp_rate_btn)

        self.difficulty_btn = QPushButton("游戏难度")
        self.difficulty_btn.clicked.connect(self.set_difficulty)
        row2.addWidget(self.difficulty_btn)

        self.level_cap_btn = QPushButton("等级上限")
        self.level_cap_btn.clicked.connect(self.set_level_cap)
        row2.addWidget(self.level_cap_btn)

        broadcast_layout.addLayout(row2)

        self.layout.addWidget(broadcast_group)

        # 活动控制组
        activity_group = QGroupBox("活动开关控制 (49项)")
        activity_layout = QVBoxLayout(activity_group)

        # 创建滚动区域
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        # 活动按钮容器
        activity_widget = QWidget()
        self.activity_grid = QGridLayout(activity_widget)

        # 49个游戏管理按钮
        self.activity_buttons = [
            "四墓灵鼠", "开启异界", "开启经宝", "天降灵猴", "刷出妖魔",
            "二八星宿", "天庭叛逆", "刷出星宿", "刷出星官", "刷出天罡",
            "刷出地煞", "圣兽残魂", "刷出知了", "刷出桐人", "魔化桐人",
            "开启万象", "开启财神", "皇宫飞贼", "开启生肖", "门派开关",
            "宝藏开关", "镖王开关", "游泳开关", "开启帮战", "结束帮战",
            "开启病毒", "门派入侵", "开启比武", "比武入场", "结束比武",
            "新春活动", "假人走动", "假人摆摊", "假人聊天", "长安保卫",
            "开启剑会", "结束剑会", "世界挑战", "嘉年华", "小小盲僧",
            "天降辰星", "混世魔王", "彩虹争霸", "糖果派对", "知了先锋",
            "创世佛屠", "善恶如来", "保存数据", "关闭游戏"
        ]

        # 创建按钮网格 (8列)
        for i, btn_text in enumerate(self.activity_buttons):
            row = i // 8
            col = i % 8

            btn = QPushButton(btn_text)
            btn.setToolTip(f"序号={i+1}: {btn_text}")
            btn.clicked.connect(lambda checked, t=btn_text: self.trigger_activity(t))
            self.activity_grid.addWidget(btn, row, col)

        scroll.setWidget(activity_widget)
        activity_layout.addWidget(scroll)

        self.layout.addWidget(activity_group)

        # 日志显示组
        log_group = QGroupBox("操作日志")
        log_layout = QVBoxLayout(log_group)
        self.log_display = QTextEdit()
        self.log_display.setReadOnly(True)
        self.log_display.setMaximumHeight(150)
        log_layout.addWidget(self.log_display)
        self.layout.addWidget(log_group)

        # 添加stretch让控件居上
        self.layout.addStretch()

    def send_broadcast(self):
        """发送广播"""
        content = self.announcement_input.text().strip()
        if not content:
            self.show_error("请输入公告内容")
            return
        self.send_command(6, "发送广播", {"数据": content})
        self.add_log(f"已发送广播: {content}")

    def send_announcement(self):
        """发送公告"""
        content = self.announcement_input.text().strip()
        if not content:
            self.show_error("请输入公告内容")
            return
        self.send_command(6, "发送公告", {"数据": content})
        self.add_log(f"已发送公告: {content}")

    def set_exp_rate(self):
        """设置经验倍率"""
        rate = self.rate_input.text().strip()
        if not rate:
            self.show_error("请输入数值倍率")
            return
        if not rate.isdigit():
            self.show_error("数值倍率必须为纯数字")
            return
        self.send_command(6, "经验倍率", {"数据": rate})
        self.add_log(f"已设置经验倍率: {rate}")

    def set_difficulty(self):
        """设置游戏难度"""
        rate = self.rate_input.text().strip()
        if not rate:
            self.show_error("请输入数值倍率")
            return
        if not rate.isdigit():
            self.show_error("数值倍率必须为纯数字")
            return
        self.send_command(6, "游戏难度", {"数据": rate})
        self.add_log(f"已设置游戏难度: {rate}")

    def set_level_cap(self):
        """设置等级上限"""
        rate = self.rate_input.text().strip()
        if not rate:
            self.show_error("请输入数值倍率")
            return
        if not rate.isdigit():
            self.show_error("数值倍率必须为纯数字")
            return
        self.send_command(6, "等级上限", {"数据": rate})
        self.add_log(f"已设置等级上限: {rate}")

    def trigger_activity(self, activity_name: str):
        """触发活动"""
        self.send_command(6, activity_name)
        self.add_log(f"已触发: {activity_name}")

    def add_log(self, message: str):
        """添加日志"""
        self.log_display.append(f"[{self.get_timestamp()}] {message}")

    def show_error(self, message: str):
        """显示错误信息框"""
        self.show_error_message(message)

    def get_timestamp(self) -> str:
        """获取时间戳"""
        from datetime import datetime
        return datetime.now().strftime("%H:%M:%S")
