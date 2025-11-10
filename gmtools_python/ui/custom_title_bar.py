from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from .theme import DiscordTheme

class CustomTitleBar(QWidget):
    titleClicked = pyqtSignal()
    minimizeClicked = pyqtSignal()
    closeClicked = pyqtSignal()

    def __init__(self, title: str):
        super().__init__()
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                border-top-left-radius: 12px;
                border-top-right-radius: 12px;
            }}
        """)
        self.init_ui(title)

    def init_ui(self, title: str):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 5, 0)
        layout.setSpacing(0)

        self.title_label = QLabel(title)
        self.title_label.setFont(QFont("Microsoft YaHei", 10, QFont.Weight.Bold))
        self.title_label.setStyleSheet(f"color: {DiscordTheme.TEXT_NORMAL};")
        self.title_label.setCursor(Qt.CursorShape.OpenHandCursor)
        self.title_label.mousePressEvent = lambda e: self.titleClicked.emit()
        layout.addWidget(self.title_label)

        layout.addStretch()

        self.minimize_btn = QPushButton("—")
        self.minimize_btn.setFixedSize(30, 30)
        self.minimize_btn.clicked.connect(self.minimizeClicked.emit)
        self.minimize_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {DiscordTheme.TEXT_MUTED};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.BACKGROUND_SECONDARY};
            }}
        """)
        layout.addWidget(self.minimize_btn)

        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(30, 30)
        self.close_btn.clicked.connect(self.closeClicked.emit)
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {DiscordTheme.TEXT_MUTED};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.ERROR};
            }}
        """)
        layout.addWidget(self.close_btn)
