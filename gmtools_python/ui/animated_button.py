from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont
from .theme import DiscordTheme

class AnimatedButton(QPushButton):
    def __init__(self, text: str, width: int, height: int):
        super().__init__(text)
        self.base_text = text
        self.base_width = width
        self.base_height = height
        self.loading = False
        self.init_ui()

    def init_ui(self):
        self.setFixedSize(self.base_width, self.base_height)
        self.setFont(QFont("Microsoft YaHei", 12, QFont.Weight.Bold))
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {DiscordTheme.ACCENT};
                color: {DiscordTheme.TEXT_NORMAL};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.ACCENT_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {DiscordTheme.ACCENT_ACTIVE};
            }}
            QPushButton:disabled {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                color: {DiscordTheme.TEXT_MUTED};
            }}
        """)
        self.loading_dots_timer = QTimer()
        self.loading_dots_timer.timeout.connect(self.update_loading_text)

    def set_loading(self, loading: bool):
        self.loading = loading
        if loading:
            self.setEnabled(False)
            self.setText(f"{self.base_text}.")
            self.loading_dots_timer.start(500)
        else:
            self.setEnabled(True)
            self.setText(self.base_text)
            self.loading_dots_timer.stop()

    def update_loading_text(self):
        current_text = self.text()
        if current_text.endswith("..."):
            self.setText(self.base_text)
        else:
            self.setText(current_text + ".")
