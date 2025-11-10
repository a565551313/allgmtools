from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from .theme import DiscordTheme

class PasswordInput(QWidget):
    def __init__(self, icon: str, placeholder: str):
        super().__init__()
        self.placeholder = placeholder
        self.init_ui(icon)

    def init_ui(self, icon: str):
        self.setFixedSize(255, 42)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.icon_label = QLabel(icon)
        self.icon_label.setFont(QFont("Segoe UI Emoji", 10))
        self.icon_label.setFixedSize(30, 42)
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_label.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(self.icon_label)

        separator = QLabel("|")
        separator.setFont(QFont("Microsoft YaHei", 9))
        separator.setFixedWidth(2)
        separator.setAlignment(Qt.AlignmentFlag.AlignCenter)
        separator.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(separator)

        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText(self.placeholder)
        self.line_edit.setFont(QFont("Microsoft YaHei", 11))
        self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.line_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                border: none;
                color: {DiscordTheme.TEXT_NORMAL};
                padding: 5px 10px;
            }}
        """)
        layout.addWidget(self.line_edit)

        self.toggle_btn = QPushButton("👁")
        self.toggle_btn.setFont(QFont("Segoe UI Emoji", 10))
        self.toggle_btn.setFixedSize(30, 42)
        self.toggle_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                color: {DiscordTheme.TEXT_MUTED};
            }}
            QPushButton:hover {{
                color: {DiscordTheme.TEXT_NORMAL};
            }}
        """)
        self.toggle_btn.clicked.connect(self.toggle_password)
        layout.addWidget(self.toggle_btn)

    def toggle_password(self):
        if self.line_edit.echoMode() == QLineEdit.EchoMode.Password:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_btn.setText("🙈")
        else:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_btn.setText("👁")

    def text(self):
        return self.line_edit.text()

    def setText(self, text):
        self.line_edit.setText(text)
