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

def test_title_bar_renders():
    app = QApplication([])
    from ui.custom_title_bar import CustomTitleBar
    bar = CustomTitleBar("GMTools - 登录")
    assert bar.title_label.text() == "GMTools - 登录"
    assert hasattr(bar, 'minimize_btn')
    assert hasattr(bar, 'close_btn')

def test_login_window_has_title_bar():
    app = QApplication([])
    from ui.login_window import LoginWindow
    window = LoginWindow()
    # Check if title bar is added to layout
    assert window.title_bar is not None
