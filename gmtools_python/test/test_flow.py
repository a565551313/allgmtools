import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_simplified_login_flow():
    app = QApplication([])
    from ui.login_window import LoginWindow
    window = LoginWindow()
    # Should not have connect button
    assert not hasattr(window, 'connect_btn')
    # Should have password_input (new component)
    assert hasattr(window, 'password_input')
    # Should have AnimatedButton
    assert hasattr(window, 'login_btn')
