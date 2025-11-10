import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_main_layout_discord_theme():
    app = QApplication([])
    from ui.login_window import LoginWindow
    from ui.theme import DiscordTheme
    window = LoginWindow()
    # Check main background color is set
    stylesheet = window.styleSheet()
    assert 'background-color' in stylesheet
    assert DiscordTheme.BACKGROUND_PRIMARY in stylesheet
