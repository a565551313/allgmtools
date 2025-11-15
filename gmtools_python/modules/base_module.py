#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
功能模块基类
所有GM功能模块继承此基类
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, Callable, Tuple
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class BaseModuleMeta(type(QWidget), type(ABC)):
    """元类解决QWidget和ABC的冲突"""
    pass


class BaseModule(QWidget, ABC, metaclass=BaseModuleMeta):
    """功能模块基类"""

    def __init__(self, client=None, parent=None):
        super().__init__(parent)
        self.client = client  # 网络客户端
        self.account_id = ""  # 当前选中的角色ID
        self._current_account = ""  # 当前登录账号
        # 移除自动调用 init_ui()，改为手动调用 setup_ui()

    @abstractmethod
    def init_ui(self):
        """初始化界面 - 子类实现"""
        pass

    def setup_ui(self):
        """设置UI - 在模块添加到父窗口后调用"""
        self.init_ui()

    def set_client(self, client):
        """设置网络客户端"""
        self.client = client

    def set_account_id(self, account_id: str):
        """设置当前角色ID"""
        self.account_id = account_id

    def send_command(self, seq_no: int, command: str, data: Dict[str, Any] = None) -> bool:
        """
        发送命令到服务器

        Args:
            seq_no: 消息序号
            command: 命令名称
            data: 命令数据

        Returns:
            bool: 发送是否成功
        """
        if not self.client:
            print("[错误] 未设置网络客户端")
            return False

        if data is None:
            data = {}

        # 格式化为Lua代码字符串
        content = f'do local ret={{["文本"]="{command}"'
        for key, value in data.items():
            # 检查值是否为字典，如果是则格式化为Lua表
            if isinstance(value, dict):
                content += f',["{key}"]={{{self._dict_to_lua_table(value)}}}'
            else:
                content += f',["{key}"]="{value}"'
        content += '} return ret end'

        # 区别处理：序号=1（登录）不需要传递账号，其他序号需要
        # 注意：seq_no=1的情况在login_window中单独处理
        current_account = getattr(self, '_current_account', "")
        return self.client.send(seq_no, content, current_account)

    def _dict_to_lua_table(self, data: Dict[str, Any]) -> str:
        """
        将Python字典转换为Lua表格式

        Args:
            data: Python字典

        Returns:
            str: Lua表格式的字符串，例如：["key1"]="value1",["key2"]="value2"
        """
        parts = []
        for key, value in data.items():
            if isinstance(value, dict):
                # 嵌套字典，递归处理
                parts.append(f'["{key}"]={{{self._dict_to_lua_table(value)}}}')
            elif isinstance(value, (list, tuple)):
                # 列表或元组，转为字符串
                parts.append(f'["{key}"]="{str(value)}"')
            else:
                parts.append(f'["{key}"]="{value}"')
        return ','.join(parts)

    def show_message(self, message: str, message_type: str = "info"):
        """
        显示消息

        Args:
            message: 消息内容
            message_type: 消息类型 (info/success/error/warning)
        """
        from PyQt6.QtCore import QTimer

        # 显示信息框
        icon_map = {
            "info": QMessageBox.Icon.Information,
            "success": QMessageBox.Icon.Information,
            "warning": QMessageBox.Icon.Warning,
            "error": QMessageBox.Icon.Critical
        }

        title_map = {
            "info": "提示",
            "success": "成功",
            "warning": "警告",
            "error": "错误"
        }

        icon = icon_map.get(message_type, QMessageBox.Icon.Information)
        title = title_map.get(message_type, "提示")

        def show_dialog():
            QMessageBox(self).information(self, title, message)

        # 确保在主线程中显示对话框
        QTimer.singleShot(0, show_dialog)

    def show_error_message(self, message: str):
        """显示错误信息"""
        self.show_message(message, "error")


class FormField:
    """表单字段辅助类"""

    @staticmethod
    def create_input(label_text: str, default: str = "", width: int = 150) -> Tuple[QLabel, QLineEdit]:
        """创建输入框"""
        label = QLabel(label_text)
        input_field = QLineEdit()
        input_field.setText(default)
        input_field.setFixedWidth(width)
        return label, input_field

    @staticmethod
    def create_button(text: str, callback: Callable = None, width: int = 100) -> QPushButton:
        """创建按钮"""
        button = QPushButton(text)
        button.setFixedWidth(width)
        if callback:
            button.clicked.connect(callback)
        return button

    @staticmethod
    def create_text_area(label_text: str, height: int = 100) -> Tuple[QLabel, QTextEdit]:
        """创建文本区域"""
        label = QLabel(label_text)
        text_area = QTextEdit()
        text_area.setFixedHeight(height)
        return label, text_area


class ButtonGroup:
    """按钮组辅助类"""

    def __init__(self, title: str = "", columns: int = 4):
        self.title = title
        self.columns = columns
        self.buttons = []
        self.callbacks = {}

    def add_button(self, text: str, callback: Callable) -> QPushButton:
        """添加按钮"""
        button = FormField.create_button(text, callback)
        self.buttons.append((text, button))
        self.callbacks[text] = callback
        return button

    def create_layout(self) -> QVBoxLayout:
        """创建布局"""
        layout = QVBoxLayout()

        if self.title:
            title_label = QLabel(self.title)
            title_label.setFont(QFont("Arial", 10, QFont.Weight.Bold))
            layout.addWidget(title_label)

        # 创建按钮网格
        grid_layout = QGridLayout()
        for idx, (text, button) in enumerate(self.buttons):
            row = idx // self.columns
            col = idx % self.columns
            grid_layout.addWidget(button, row, col)

        layout.addLayout(grid_layout)
        return layout
