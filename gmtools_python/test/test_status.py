import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_status_update_with_theme():
    app = QApplication([])
    from ui.login_window import LoginWindow
    from ui.theme import DiscordTheme
    window = LoginWindow()
    window.update_status("● 已连接", "success")
    # Check that the status label has the success color
    assert DiscordTheme.SUCCESS in window.status_label.styleSheet()
