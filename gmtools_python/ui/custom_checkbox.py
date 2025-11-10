from PyQt6.QtWidgets import QCheckBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from .theme import DiscordTheme

class CustomCheckbox(QCheckBox):
    def __init__(self, text: str):
        super().__init__(text)
        self.setFont(QFont("Microsoft YaHei", 9))
        self.setStyleSheet(f"""
            QCheckBox {{
                color: {DiscordTheme.TEXT_NORMAL};
                spacing: 8px;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {DiscordTheme.TEXT_MUTED};
                border-radius: 4px;
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
            }}
            QCheckBox::indicator:hover {{
                border-color: {DiscordTheme.ACCENT};
            }}
            QCheckBox::indicator:checked {{
                background-color: {DiscordTheme.ACCENT};
                border-color: {DiscordTheme.ACCENT};
            }}
            QCheckBox::indicator:checked:hover {{
                background-color: {DiscordTheme.ACCENT_HOVER};
            }}
        """)
