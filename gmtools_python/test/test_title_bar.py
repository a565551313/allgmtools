import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt

def test_frameless_window_initialized():
    app = QApplication([])
    from ui.login_window import LoginWindow
    window = LoginWindow()
    assert window.windowFlags() & Qt.WindowType.FramelessWindowHint
    assert window.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
