#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GMTools - Discord风格主窗口（精简版）
两栏布局：服务器栏（固定72px）| 内容区（固定968px）
- 移除频道列表
- 顶部右侧显示“管理员:xxx(在线) | 玩家ID 标签+输入框”
- 优化自定义标题栏
- 支持在顶部栏和服务器栏拖动移动窗口
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget,
    QLabel, QLineEdit, QPushButton, QFrame, QScrollArea, QComboBox,
    QListView, QStyledItemDelegate
)
from PyQt6.QtCore import (
    Qt, pyqtSignal, QEvent, QModelIndex, QRect, QAbstractListModel
)
from PyQt6.QtGui import QFont, QColor, QPen, QPainter

from modules.account_recharge_module import AccountRechargeModule
from modules.game_module import GameModule
from modules.character_module import CharacterModule
from modules.pet_module import PetModule
from modules.gift_module import GiftModule
from modules.equipment_module import EquipmentModule


class ServerButton(QPushButton):
    """Discord风格服务器按钮（圆形）"""
    def __init__(self, icon, tooltip="", parent=None):
        super().__init__(icon, parent)
        self.setFixedSize(48, 48)
        self.setToolTip(tooltip)
        self.setFont(QFont("Segoe UI Emoji", 20))
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.is_active = False
        self.update_style()

    def update_style(self):
        if self.is_active:
            self.setStyleSheet("""
                QPushButton {
                    background-color: #5865F2;
                    color: white;
                    border: none;
                    border-radius: 16px;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background-color: #36393F;
                    color: #DCDDDE;
                    border: none;
                    border-radius: 24px;
                }
                QPushButton:hover {
                    background-color: #5865F2;
                    color: white;
                    border-radius: 16px;
                }
            """)

    def set_active(self, active):
        self.is_active = active
        self.update_style()


class ServerBar(QFrame):
    """Discord风格服务器栏（最左侧）"""
    server_changed = pyqtSignal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.buttons = []
        self.current_index = 0
        self.setup_ui()

    def setup_ui(self):
        self.setObjectName("ServerBar")
        self.setFixedWidth(72)
        self.setStyleSheet("""
            #ServerBar {
                background-color: #202225;
                border: none;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(8)

        # Home按钮
        home_btn = ServerButton("🏠", "主页")
        home_btn.setStyleSheet("""
            QPushButton {
                background-color: #5865F2;
                color: white;
                border: none;
                border-radius: 16px;
            }
        """)
        home_btn.clicked.connect(lambda: self.switch_server(-1))
        layout.addWidget(home_btn)

        # 分隔线
        separator = QFrame()
        separator.setFixedHeight(2)
        separator.setStyleSheet("background-color: #36393F;")
        layout.addWidget(separator)

        # 功能模块按钮
        servers = [
            ("💰", "账号充值"),
            ("🎮", "游戏管理"),
            ("👤", "角色管理"),
            ("🐾", "宝宝管理"),
            ("🎁", "赠送道具"),
            ("⚔️", "定制装备"),
        ]
        for i, (icon, tooltip) in enumerate(servers):
            btn = ServerButton(icon, tooltip)
            btn.clicked.connect(lambda checked, idx=i: self.switch_server(idx))
            layout.addWidget(btn)
            self.buttons.append(btn)

        layout.addStretch()

        # 设置按钮
        settings_btn = ServerButton("⚙️", "设置")
        settings_btn.clicked.connect(self.open_settings)
        layout.addWidget(settings_btn)

    def switch_server(self, index):
        if index == -1:  # Home
            self.server_changed.emit(-1)
            for btn in self.buttons:
                btn.set_active(False)
        else:
            self.current_index = index
            for i, btn in enumerate(self.buttons):
                btn.set_active(i == index)
            self.server_changed.emit(index)

    def open_settings(self):
        pass  # 预留设置入口


class WindowControls(QFrame):
    """自定义标题栏（优化版）"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setup_ui()

    def setup_ui(self):
        self.setFixedHeight(36)
        self.setStyleSheet("""
            QFrame { background-color: #2B2D31; }
            QPushButton {
                background-color: transparent;
                border: none;
                color: #B9BBBE;
                font-size: 14px;
                padding: 0 8px;
            }
            QPushButton:hover { color: white; }
        """)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 10, 0)
        layout.setSpacing(6)

        # 应用标题（左侧）
        self.title_label = QLabel("GMTools")
        self.title_label.setStyleSheet("color: #DCDDDE;")
        self.title_label.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        layout.addWidget(self.title_label)
        layout.addStretch()

        # 最小化
        min_btn = QPushButton("—")
        min_btn.setFixedSize(24, 24)
        min_btn.clicked.connect(lambda: self.window().showMinimized())
        layout.addWidget(min_btn)

        # 最大化/还原
        self.max_btn = QPushButton("□")
        self.max_btn.setFixedSize(24, 24)
        self.max_btn.clicked.connect(self.toggle_maximize)
        layout.addWidget(self.max_btn)

        # 关闭
        close_btn = QPushButton("×")
        close_btn.setFixedSize(24, 24)
        close_btn.setStyleSheet("""
            QPushButton { color: #B9BBBE; }
            QPushButton:hover { color: #ED4245; }
        """)
        close_btn.clicked.connect(lambda: self.window().close())
        layout.addWidget(close_btn)

        self.is_maximized = False

    def toggle_maximize(self):
        # 允许垂直方向最大化/还原（宽度不强制改变）
        if self.is_maximized:
            self.window().showNormal()
            self.max_btn.setText("□")
        else:
            self.window().showMaximized()
            self.max_btn.setText("❐")
        self.is_maximized = not self.is_maximized


class PlayerIDListModel(QAbstractListModel):
    """玩家ID历史记录模型 - 支持删除功能"""

    def __init__(self, history_list=None, parent=None):
        super().__init__(parent)
        self._history = history_list or []

    def rowCount(self, parent=None):
        return len(self._history)

    def data(self, index, role=None):
        if not index.isValid():
            return None

        if role == Qt.ItemDataRole.DisplayRole:
            return self._history[index.row()]

        return None

    def add_player_id(self, player_id):
        """添加玩家ID"""
        if player_id not in self._history:
            self.beginInsertRows(QModelIndex(), len(self._history), len(self._history))
            self._history.append(player_id)
            self.endInsertRows()

    def remove_player_id(self, row):
        """删除指定行的玩家ID"""
        if 0 <= row < len(self._history):
            self.beginRemoveRows(QModelIndex(), row, row)
            del self._history[row]
            self.endRemoveRows()

    def clear_all(self):
        """清空所有记录"""
        if self._history:
            self.beginRemoveRows(QModelIndex(), 0, len(self._history) - 1)
            self._history.clear()
            self.endRemoveRows()

    def get_history(self):
        """获取历史记录列表"""
        return self._history.copy()


class PlayerIDComboBox(QComboBox):
    """自定义玩家ID下拉框 - 失去焦点时保存历史记录，带删除功能"""

    item_deleted = pyqtSignal(str)  # 项被删除时发射信号
    history_cleared = pyqtSignal()  # 历史被清空时发射信号

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setEditable(True)
        # 使用标准的字符串列表模型
        from PyQt6.QtCore import QStringListModel
        self.setModel(QStringListModel())
        self.view().setStyleSheet("""
            QListView {
                background-color: #202225;
                color: white;
                border: 1px solid #5865F2;
                selection-background-color: #5865F2;
                selection-color: white;
                padding: 4px;
            }
            QListView::item {
                padding: 4px;
                border-bottom: 1px solid #36393F;
            }
                QListView::item:last {
                border-bottom: none;
            }
            QListView::item:hover {
                background-color: #40444b;
            }
        """)

    def focusOutEvent(self, event):
        """失去焦点时保存到历史记录"""
        # 获取当前文本
        current_text = self.currentText().strip()

        # 调用父类的事件处理
        super().focusOutEvent(event)

        # 如果是有效ID，保存到历史（延迟执行以避免干扰焦点事件）
        if current_text and current_text.isdigit():
            # 通过父级ContentArea保存历史记录
            parent = self.parent()
            while parent and not hasattr(parent, '_add_player_id_to_history'):
                parent = parent.parent()

            if parent and hasattr(parent, '_add_player_id_to_history'):
                # 延迟执行以确保焦点事件已完成
                from PyQt6.QtCore import QTimer
                def save_history():
                    parent._add_player_id_to_history(current_text)
                    # 确保文本不会被清空
                    self.setCurrentText(current_text)
                
                QTimer.singleShot(50, save_history)  # 延迟50毫秒执行

    def paintEvent(self, event):
        """重绘事件 - 添加清空按钮样式"""
        super().paintEvent(event)

    def showPopup(self):
        """显示弹出列表"""
        # 在显示之前确保下拉列表包含最新历史记录
        parent = self.parent()
        while parent and not hasattr(parent, '_player_id_history'):
            parent = parent.parent()

        if parent and hasattr(parent, '_player_id_history'):
            # 保存当前文本
            current_text = self.currentText()
            
            # 阻塞信号以避免递归
            self.blockSignals(True)
            
            # 清空并重新添加项目（直接操作列表项）
            self.clear()
            self.addItems(parent._player_id_history)
            
            # 恢复当前文本
            self.setCurrentText(current_text)
            
            # 恢复信号
            self.blockSignals(False)

        # 调用父类的showPopup方法来显示标准弹出窗口
        super().showPopup()
        
        # 获取弹出窗口的视图（即列表视图）
        list_view = self.view()
        
        # 设置样式
        list_view.setStyleSheet("""
            QListView {
                background-color: #202225;
                color: white;
                border: 1px solid #5865F2;
                selection-background-color: #5865F2;
                selection-color: white;
                padding: 4px;
            }
            QListView::item {
                padding: 4px;
                border-bottom: 1px solid #36393F;
            }
            QListView::item:last {
                border-bottom: none;
            }
            QListView::item:hover {
                background-color: #40444b;
            }
        """)

    def keyPressEvent(self, event):
        """处理键盘按键事件，特别是回车键"""
        from PyQt6.QtCore import Qt
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            # 获取当前文本
            current_text = self.currentText().strip()
            
            # 如果是有效ID，保存到历史
            if current_text and current_text.isdigit():
                # 通过父级ContentArea保存历史记录
                parent = self.parent()
                while parent and not hasattr(parent, '_add_player_id_to_history'):
                    parent = parent.parent()

                if parent and hasattr(parent, '_add_player_id_to_history'):
                    # 延迟执行以确保焦点事件已完成
                    from PyQt6.QtCore import QTimer
                    def save_and_keep_text():
                        parent._add_player_id_to_history(current_text)
                        # 保持当前文本
                        self.setCurrentText(current_text)
                    
                    QTimer.singleShot(50, save_and_keep_text)
            
            # 处理完回车键后，保持当前文本
            super().keyPressEvent(event)
            # 确保文本不会被清空
            self.setCurrentText(current_text)
        else:
            # 对于其他按键，正常处理
            super().keyPressEvent(event)

    def _clear_history(self):
        """清空历史记录"""
        # 通过父级ContentArea清空历史
        parent = self.parent()
        while parent and not hasattr(parent, '_clear_player_id_history'):
            parent = parent.parent()

        if parent and hasattr(parent, '_clear_player_id_history'):
            parent._clear_player_id_history()
            self.history_cleared.emit()


# 移除了 HistoryItemDelegate 类，因为删除功能依赖于自定义模型


class ContentArea(QFrame):
    """内容展示区域（固定宽度 968px）"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self._player_id_history = []  # 玩家ID历史记录
        self.setup_ui()

    def setup_ui(self):
        self.setObjectName("ContentArea")
        self.setFixedWidth(968)
        self.setStyleSheet("""
            #ContentArea {
                background-color: #36393F;
                border: none;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # 顶部栏（用于面包屑 + 右侧信息）
        self.topbar = QFrame()
        self.topbar.setFixedHeight(48)
        self.topbar.setStyleSheet("""
            QFrame {
                background-color: #36393F;
                border-bottom: 1px solid #202225;
            }
        """)
        topbar_layout = QHBoxLayout(self.topbar)
        topbar_layout.setContentsMargins(20, 0, 20, 0)
        topbar_layout.setSpacing(12)

        # 左侧：当前位置
        self.breadcrumb = QLabel("# 欢迎")
        self.breadcrumb.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        self.breadcrumb.setStyleSheet("color: white;")
        topbar_layout.addWidget(self.breadcrumb)
        topbar_layout.addStretch()

        # 右侧：管理员与状态 + 分隔 + 玩家ID
        self.account_label = QLabel("管理员: — (离线)")
        self.account_label.setStyleSheet("color: #DCDDDE;")
        self.account_label.setFont(QFont("Segoe UI", 10))
        topbar_layout.addWidget(self.account_label)

        sep = QLabel("|")
        sep.setStyleSheet("color: #72767D;")
        topbar_layout.addWidget(sep)

        pid_lbl = QLabel("玩家ID")
        pid_lbl.setStyleSheet("color: #B9BBBE;")
        pid_lbl.setFont(QFont("Segoe UI", 10))
        topbar_layout.addWidget(pid_lbl)

        # 使用自定义ComboBox支持历史记录下拉选择
        self.player_id = PlayerIDComboBox(self)
        self.player_id.setPlaceholderText("输入或选择玩家ID")
        self.player_id.setFixedWidth(150)
        self.player_id.setFixedHeight(28)
        self.player_id.setStyleSheet("""
            PlayerIDComboBox {
                background-color: #202225;
                color: white;
                border: 1px solid #202225;
                border-radius: 4px;
                padding: 2px 6px;
            }
            PlayerIDComboBox:focus {
                border: 1px solid #5865F2;
            }
            PlayerIDComboBox QLineEdit {
                background-color: transparent;
                color: white;
                border: none;
                padding: 0;
            }
            PlayerIDComboBox::down-arrow {
                width: 12px;
                height: 12px;
                image: none;
                border-left: 4px solid #72767D;
                border-bottom: 4px solid #72767D;
                margin-right: 4px;
            }
            PlayerIDComboBox::drop-down {
                border: none;
                width: 20px;
                background-color: transparent;
            }
            PlayerIDComboBox QAbstractItemView {
                background-color: #202225;
                color: white;
                border: 1px solid #5865F2;
                selection-background-color: #5865F2;
                selection-color: white;
            }
        """)
        # 加载历史记录
        self._load_player_id_history()
        topbar_layout.addWidget(self.player_id)

        layout.addWidget(self.topbar)

        # 内容堆栈
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background-color: #36393F;")

        # 欢迎页
        welcome = self.create_welcome_page()
        self.stack.addWidget(welcome)

        layout.addWidget(self.stack)

    def create_welcome_page(self):
        """创建欢迎页"""
        page = QWidget()
        page.setStyleSheet("background-color: #36393F;")
        layout = QVBoxLayout(page)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setSpacing(30)

        # 大Logo
        logo = QLabel("🎮")
        logo.setFont(QFont("Segoe UI Emoji", 72))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setStyleSheet("color: #5865F2;")
        layout.addWidget(logo)

        # 欢迎标题
        title = QLabel("欢迎使用 GMTools")
        title.setFont(QFont("Segoe UI", 32, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white;")
        layout.addWidget(title)

        # 描述
        desc = QLabel("Discord风格的游戏管理工具")
        desc.setFont(QFont("Segoe UI", 14))
        desc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        desc.setStyleSheet("color: #B9BBBE;")
        layout.addWidget(desc)

        # 开始按钮
        start_btn = QPushButton("开始使用")
        start_btn.setFixedSize(200, 44)
        start_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.Bold))
        start_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        start_btn.setStyleSheet("""
            QPushButton {
                background-color: #5865F2;
                color: white;
                border: none;
                border-radius: 8px;
            }
            QPushButton:hover { background-color: #4752C4; }
            QPushButton:pressed { background-color: #3C45A5; }
        """)
        layout.addWidget(start_btn, alignment=Qt.AlignmentFlag.AlignCenter)
        return page

    def add_module(self, widget):
        self.stack.addWidget(widget)

    def switch_to(self, index):
        self.stack.setCurrentIndex(index)

    def set_breadcrumb(self, text):
        self.breadcrumb.setText(f"# {text}")

    def set_account_display(self, account: str, connected: bool):
        status = "在线" if connected else "离线"
        color = "#3BA55D" if connected else "#ED4245"
        account_disp = account or "—"
        self.account_label.setText(
            f"管理员: {account_disp} (<span style='color:{color};'>{status}</span>)"
        )
        self.account_label.setTextFormat(Qt.TextFormat.RichText)

    def get_player_id(self):
        return self.player_id.currentText().strip()

    def _add_player_id_to_history(self, player_id):
        """添加玩家ID到历史记录"""
        # 如果已在历史记录中，先移除
        if player_id in self._player_id_history:
            self._player_id_history.remove(player_id)

        # 添加到开头
        self._player_id_history.insert(0, player_id)

        # 限制历史记录数量（最多保存10个）
        if len(self._player_id_history) > 10:
            self._player_id_history = self._player_id_history[:10]

        # 更新ComboBox显示（延迟执行以避免干扰当前操作）
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(100, self._update_player_id_combobox)

        # 保存到文件
        self._save_player_id_history()

    def _remove_player_id_from_history(self, player_id):
        """从历史记录中删除指定ID"""
        if player_id in self._player_id_history:
            self._player_id_history.remove(player_id)
            # 更新ComboBox显示（延迟执行）
            from PyQt6.QtCore import QTimer
            QTimer.singleShot(100, self._update_player_id_combobox)
            # 保存到文件
            self._save_player_id_history()

    def _clear_player_id_history(self):
        """清空所有历史记录"""
        self._player_id_history.clear()
        # 更新ComboBox显示（延迟执行）
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(100, self._update_player_id_combobox)
        # 保存到文件
        self._save_player_id_history()

    def _update_player_id_combobox(self):
        """更新玩家ID下拉列表"""
        # 保存当前文本和光标位置
        current_text = self.player_id.currentText()
        cursor_pos = self.player_id.lineEdit().cursorPosition() if self.player_id.lineEdit() else 0

        # 直接操作下拉列表项而不是更新模型
        # 阻塞信号以避免递归
        self.player_id.blockSignals(True)
        
        # 清空并重新添加项目（这种方式在QComboBox的编辑模式下更稳定）
        self.player_id.clear()
        self.player_id.addItems(self._player_id_history)
        
        # 恢复当前文本（这会保持用户输入的内容）
        self.player_id.setCurrentText(current_text)
        
        # 如果存在行编辑器，恢复光标位置
        if self.player_id.lineEdit():
            self.player_id.lineEdit().setCursorPosition(cursor_pos)

        # 恢复信号
        self.player_id.blockSignals(False)
        
        # 调试信息
        print(f"[DEBUG] 更新下拉列表，历史记录数量: {len(self._player_id_history)}")
        print(f"[DEBUG] 当前文本: '{current_text}'")

    def _load_player_id_history(self):
        """加载玩家ID历史记录"""
        try:
            import json
            import os

            # 历史记录文件路径
            history_file = os.path.join(os.path.dirname(__file__), "..", "player_id_history.json")

            if os.path.exists(history_file):
                with open(history_file, 'r', encoding='utf-8') as f:
                    self._player_id_history = json.load(f)
                    # 确保是列表且不超过10个
                    if isinstance(self._player_id_history, list):
                        self._player_id_history = [str(id) for id in self._player_id_history if str(id).isdigit()]
                        if len(self._player_id_history) > 10:
                            self._player_id_history = self._player_id_history[:10]
                    else:
                        self._player_id_history = []
            else:
                self._player_id_history = []

            # 初始化下拉列表，添加历史记录
            print(f"[DEBUG] 加载历史记录完成，数量: {len(self._player_id_history)}")
            self._update_player_id_combobox()

        except Exception as e:
            print(f"[WARN] 加载玩家ID历史记录失败: {e}")
            self._player_id_history = []

    def _save_player_id_history(self):
        """保存玩家ID历史记录"""
        try:
            import json
            import os

            # 历史记录文件路径
            history_file = os.path.join(os.path.dirname(__file__), "..", "player_id_history.json")

            with open(history_file, 'w', encoding='utf-8') as f:
                json.dump(self._player_id_history, f, ensure_ascii=False, indent=2)

        except Exception as e:
            print(f"[WARN] 保存玩家ID历史记录失败: {e}")


class DiscordMainWindow(QMainWindow):
    """GMTools - Discord两栏式主窗口"""
    logout_signal = pyqtSignal()
    show_result_signal = pyqtSignal(int, str)  # seq_no, message
    fill_data_signal = pyqtSignal(dict)  # parsed data

    def __init__(self, client=None, parent=None):
        super().__init__(parent)
        self.client = client
        self.account_name = ""
        self._connected = False
        self._drag_pos = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("GMTools")
        self.setMinimumHeight(720)
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, False)

        # 连接信号
        self.show_result_signal.connect(self._show_result_message)
        self.fill_data_signal.connect(self._fill_character_data)

        # 主容器
        central = QWidget()
        central.setObjectName("CentralWidget")
        self.setCentralWidget(central)

        # 主布局
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # 顶部自定义标题栏
        self.window_controls = WindowControls()
        main_layout.addWidget(self.window_controls)

        # 两栏布局容器：服务器栏（固定72） + 内容区（固定968）
        content = QWidget()
        content_layout = QHBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # 服务器栏（最左侧 72px）
        self.server_bar = ServerBar()
        self.server_bar.server_changed.connect(self.on_server_changed)
        content_layout.addWidget(self.server_bar)

        # 内容区域（固定 968px）
        self.content_area = ContentArea()
        content_layout.addWidget(self.content_area)

        # 右侧留白（随着窗口宽度变化）
        spacer = QWidget()
        spacer.setStyleSheet("background-color: #313338;")
        content_layout.addWidget(spacer, 1)

        main_layout.addWidget(content, 1)

        # 初始化模块
        self.init_modules()

        # 设置初始状态
        self.on_server_changed(-1)  # 显示主页

        # 安装拖动事件过滤（标题栏 + 顶部工具栏 + 服务器栏可拖动）
        self.window_controls.installEventFilter(self)
        self.content_area.topbar.installEventFilter(self)
        self.server_bar.installEventFilter(self)

    def eventFilter(self, obj, event):
        # 在标题栏、内容顶部栏、服务器栏上按下左键可拖动窗口
        if obj in (self.window_controls, self.content_area.topbar, self.server_bar):
            if event.type() == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
                self._drag_pos = event.globalPosition().toPoint() - self.pos()
                return True
            elif event.type() == QEvent.Type.MouseMove and event.buttons() & Qt.MouseButton.LeftButton and self._drag_pos:
                self.move(event.globalPosition().toPoint() - self._drag_pos)
                return True
            elif event.type() == QEvent.Type.MouseButtonRelease:
                self._drag_pos = None
                return True
        return super().eventFilter(obj, event)

    def init_modules(self):
        """初始化模块（兼容 init_ui/setup_ui）"""
        self.modules = []
        module_classes = [
            AccountRechargeModule,
            GameModule,
            CharacterModule,
            PetModule,
            GiftModule,
            EquipmentModule,
        ]
        # 欢迎页占 index 0，后续模块从 1 开始
        for ModuleClass in module_classes:
            module = ModuleClass(self.client)
            if hasattr(module, "init_ui") and callable(getattr(module, "init_ui")):
                module.init_ui()
            elif hasattr(module, "setup_ui") and callable(getattr(module, "setup_ui")):
                module.setup_ui()
            if hasattr(module, 'set_main_window'):
                module.set_main_window(self)
            module.set_client(self.client)
            self.content_area.add_module(module)
            self.modules.append(module)

    def on_server_changed(self, index):
        """服务器（模块）切换"""
        if index == -1:  # 主页
            self.content_area.switch_to(0)
            self.content_area.set_breadcrumb("欢迎")
        else:
            module_names = ["账号充值", "游戏管理", "角色管理", "宝宝管理", "赠送道具", "定制装备"]
            if 0 <= index < len(module_names):
                name = module_names[index]
                self.content_area.switch_to(index + 1)  # +1 因为第0个是欢迎页
                self.content_area.set_breadcrumb(name)

    def set_client(self, client):
        self.client = client
        for module in self.modules:
            module.set_client(client)

    def set_account(self, account):
        """设置当前账号并展示于右上角"""
        self.account_name = account
        self.content_area.set_account_display(account, self._connected)
        # 同时设置各个模块的账号，以便发送命令时使用
        for module in self.modules:
            module._current_account = account

    def update_connection_status(self, connected):
        """更新在线状态显示"""
        self._connected = connected
        self.content_area.set_account_display(self.account_name, connected)

    def get_player_id(self):
        """提供给各模块使用"""
        # 从ContentArea的ComboBox获取当前文本
        return self.content_area.get_player_id()

    def validate_player_id(self):
        pid = self.get_player_id()
        return bool(pid and pid.isdigit())

    def on_receive_data(self, data: dict):
        """接收服务器数据并显示结果"""
        from PyQt6.QtCore import QTimer
        seq_no = data.get("seq_no")
        content = data.get("content", "")

        print(f"[DEBUG] 主窗口收到数据 - 序号: {seq_no}, 内容长度: {len(content)}")
        print(f"[DEBUG] 内容前100字符: {content[:100]}")
        print(f"[DEBUG] 开始条件判断...")

        # 序号10是获取玩家信息的响应，包含复杂数据
        if seq_no == 10:
            print("[DEBUG] 序号为10，进入处理分支...")
            print(f"[DEBUG] 检查content.startswith({{): {content.startswith('{')}")
            if content.startswith('{'):
                print("[DEBUG] 内容以{开始，准备解析...")
                # 解析Lua字典格式的数据
                try:
                    print("[DEBUG] 开始调用_parse_lua_dict...")
                    parsed_data = self._parse_lua_dict(content)
                    print(f"[DEBUG] 解析完成，解析结果: {parsed_data}")
                    if parsed_data:
                        print("[DEBUG] 开始填充数据...")
                        # 使用信号跨线程调用数据填充
                        print(f"[DEBUG] 准备发射fill_data_signal, 数据: {parsed_data}")
                        self.fill_data_signal.emit(parsed_data)
                        print("[DEBUG] 已触发数据填充信号")
                    else:
                        print("[DEBUG] 解析结果为空")
                except Exception as e:
                    print(f"[ERROR] 解析角色数据失败: {e}")
                    import traceback
                    traceback.print_exc()
            else:
                print("[DEBUG] 内容不以{开始，跳过解析")
        else:
            print(f"[DEBUG] 序号不是10，当前序号: {seq_no}")

        # 清理内容（去掉颜色代码）
        clean_content = content.replace("#Y/", "").replace("#Y", "").replace("#R/", "").replace("#R", "")

        # 使用信号跨线程调用显示消息框
        self.show_result_signal.emit(seq_no, clean_content)

    def _show_result_message(self, seq_no, clean_content):
        """显示结果消息框"""
        try:
            from PyQt6.QtWidgets import QMessageBox
            print(f"[DEBUG] 显示消息框 - 序号: {seq_no}")

            # 确保窗口在前台并激活
            self.raise_()
            self.activateWindow()

            # 显示消息框
            QMessageBox.information(self, f"操作结果 (序号: {seq_no})", clean_content)
            print("[DEBUG] 消息框显示完成")
        except Exception as e:
            print(f"[ERROR] 显示消息框失败: {e}")
            import traceback
            traceback.print_exc()

    def _parse_lua_dict(self, lua_str: str) -> dict:
        """
        解析Lua字典格式字符串为Python字典

        Args:
            lua_str: Lua字典格式字符串，如: {强化技能={人物固伤=0,人物防御=0}}

        Returns:
            dict: 解析后的Python字典
        """
        import re
        try:
            # 去掉外层大括号
            if lua_str.startswith('{') and lua_str.endswith('}'):
                content = lua_str[1:-1]
            else:
                content = lua_str

            result = {}
            self._parse_dict_content(content, result)
            return result
        except Exception as e:
            print(f"[ERROR] 解析Lua字典失败: {e}")
            import traceback
            traceback.print_exc()
            return {}

    def _parse_dict_content(self, content: str, result: dict):
        """递归解析字典内容"""
        import re

        # 使用栈来追踪大括号深度
        items = []
        current_key = None
        brace_depth = 0
        in_value = False

        # 按字符遍历，处理嵌套字典
        i = 0
        while i < len(content):
            char = content[i]

            # 跳过空格和逗号
            if char in ' \t,':
                i += 1
                continue

            # 遇到等号，开始解析值
            if char == '=':
                # 提取键名
                if current_key is None:
                    # 获取键名（从最近的分隔符或开头到当前位置）
                    start = max([idx for idx in [0] + [m.end() for m in re.finditer(r'[,]+', content[:i])]] or [0])
                    current_key = content[start:i].strip()

                # 跳过等号和空格
                i += 1
                while i < len(content) and content[i] in ' \t':
                    i += 1
                continue

            # 遇到大括号，增加深度并提取整个字典值
            if char == '{':
                if brace_depth == 0:
                    # 这是值的开始
                    start = i
                brace_depth += 1
            elif char == '}':
                brace_depth -= 1
                if brace_depth == 0:
                    # 这是值的结束
                    value = content[start:i+1]
                    if current_key:
                        # 递归解析嵌套字典
                        nested_dict = {}
                        self._parse_dict_content(value[1:-1], nested_dict)
                        result[current_key] = nested_dict
                        current_key = None
            else:
                # 普通字符，检查是否为数字或字符串
                if brace_depth == 0 and current_key:
                    # 提取值（到下一个分隔符或结束）
                    match = re.match(r'([^,}]*)', content[i:])
                    if match:
                        value = match.group(1).strip()
                        # 尝试转换为数字
                        try:
                            if value.isdigit():
                                result[current_key] = int(value)
                            else:
                                result[current_key] = int(value) if value.replace('-', '').isdigit() else value
                        except:
                            result[current_key] = value
                        current_key = None
                        i += match.end() - 1

            i += 1

    def _fill_character_data(self, data: dict):
        """填充角色数据到UI"""
        print("[DEBUG] _fill_character_data 方法被调用!")
        print(f"[DEBUG] 接收到的数据: {data}")
        try:
            print("[DEBUG] 开始填充角色数据...")
            print(f"[DEBUG] 解析出的数据: {data}")

            # 查找角色管理模块
            character_module = None
            for module in self.modules:
                module_name = module.__class__.__name__
                print(f"[DEBUG] 找到模块: {module_name}")
                if 'Character' in module_name:
                    character_module = module
                    print(f"[DEBUG] 找到角色管理模块: {module_name}")
                    break

            if not character_module:
                print("[WARN] 未找到角色管理模块")
                return

            # 查找所有QLineEdit
            all_inputs = character_module.findChildren(QLineEdit)
            print(f"[DEBUG] 找到 {len(all_inputs)} 个输入框")

            # 处理InputRow包装的输入框
            try:
                from modules.account_recharge_module import InputRow
                input_rows = character_module.findChildren(InputRow)
                print(f"[DEBUG] 找到 {len(input_rows)} 个InputRow")

                # 合并所有输入框（包括InputRow内部的）
                all_editable_inputs = []
                for inp in all_inputs:
                    all_editable_inputs.append(inp)
                for row in input_rows:
                    all_editable_inputs.append(row.input)
            except:
                print(f"[DEBUG] 跳过InputRow处理")
                all_editable_inputs = all_inputs

            print(f"[DEBUG] 总计 {len(all_editable_inputs)} 个可编辑输入框")
            for inp in all_editable_inputs:
                obj_name = inp.objectName()
                placeholder = inp.placeholderText() if hasattr(inp, 'placeholderText') else ''
                print(f"[DEBUG] 输入框: 对象名='{obj_name}', 占位符='{placeholder}', 当前文本='{inp.text()}'")

            # 填充强化技能数据
            if '强化技能' in data:
                print("[DEBUG] 开始填充强化技能数据...")
                enhanced_skills = data['强化技能']
                print(f"[DEBUG] 强化技能数据: {enhanced_skills}")

                # 检查CharacterModule是否有预定义的输入框字典
                if hasattr(character_module, 'enhancement_inputs'):
                    print(f"[DEBUG] 找到预定义强化技能输入框")
                    for skill_name, value in enhanced_skills.items():
                        if skill_name in character_module.enhancement_inputs:
                            input_widget = character_module.enhancement_inputs[skill_name]
                            input_widget.setText(str(value))
                            print(f"[DEBUG] 已设置 {skill_name}: {value}")
                        else:
                            print(f"[DEBUG] 未找到输入框: {skill_name}")
                else:
                    print(f"[DEBUG] 未找到enhancement_inputs字典，使用传统匹配方式...")
                    # 回退到传统匹配方式
                    for skill_name, value in enhanced_skills.items():
                        print(f"[DEBUG] 处理技能: {skill_name} = {value}")
                        # 查找所有输入框并尝试匹配
                        for child in all_editable_inputs:
                            obj_name = child.objectName().lower()
                            placeholder = child.placeholderText().lower() if child.placeholderText() else ""

                            # 尝试多种匹配方式
                            if (('hp' in obj_name or '气血' in obj_name or '血量' in obj_name) and
                                ('人物气血' in skill_name or '气血' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('mp' in obj_name or '魔法' in obj_name or '法力' in obj_name) and
                                  ('人物魔法' in skill_name or '魔法' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('attack' in obj_name or '攻击' in obj_name) and
                                  ('人物攻击' in skill_name or '攻击' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('defense' in obj_name or '防御' in obj_name) and
                                  ('人物防御' in skill_name or '防御' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('speed' in obj_name or '速度' in obj_name) and
                                  ('人物速度' in skill_name or '速度' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('heal' in obj_name or '治疗' in obj_name) and
                                  ('人物治疗' in skill_name or '治疗' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")
                            elif (('damage' in obj_name or '固伤' in obj_name) and
                                  ('人物固伤' in skill_name or '固伤' in skill_name)):
                                child.setText(str(value))
                                print(f"[DEBUG] 匹配并设置 {skill_name} -> {child.objectName()}: {value}")

            # 填充修炼数据
            if '修炼' in data:
                cultivation = data['修炼']
                print(f"[DEBUG] 修炼数据: {cultivation}")
                if '当前' in cultivation:
                    current = cultivation['当前']
                    print(f"[DEBUG] 当前修炼类型: {current}")

            # 填充生活技能数据
            if '生活技能' in data:
                print("[DEBUG] 开始填充生活技能数据...")
                life_skills = data['生活技能']
                print(f"[DEBUG] 生活技能数据: {life_skills}")

                # 检查CharacterModule是否有预定义的生活技能输入框字典
                if hasattr(character_module, 'life_inputs'):
                    print(f"[DEBUG] 找到预定义生活技能输入框")
                    for skill_name, value in life_skills.items():
                        if skill_name in character_module.life_inputs:
                            input_widget = character_module.life_inputs[skill_name]
                            input_widget.setText(str(value))
                            print(f"[DEBUG] 已设置 {skill_name}: {value}")
                        else:
                            print(f"[DEBUG] 未找到生活技能输入框: {skill_name}")
                else:
                    print(f"[DEBUG] 未找到life_inputs字典")

            print("[DEBUG] 角色数据填充完成")
        except Exception as e:
            print(f"[ERROR] 填充角色数据失败: {e}")
            import traceback
            traceback.print_exc()

    def closeEvent(self, event):
        if self.client:
            self.client._is_closing = True  # 标记正在关闭，避免回调阻塞
            self.client.disconnect()
        event.accept()