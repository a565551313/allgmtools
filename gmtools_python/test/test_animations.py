import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_window_fade_in():
    app = QApplication([])
    from ui.login_window import LoginWindow
    window = LoginWindow()
    assert hasattr(window, 'fade_in_animation')
