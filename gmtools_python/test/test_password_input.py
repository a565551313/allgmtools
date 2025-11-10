import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication
from PyQt6.QtWidgets import QLineEdit

def test_password_input_toggle():
    app = QApplication([])
    from ui.password_input import PasswordInput
    input_widget = PasswordInput("🔒", "请输入密码")
    input_widget.setText("test123")
    assert input_widget.line_edit.echoMode() == QLineEdit.EchoMode.Password
    # Simulate click toggle
    input_widget.toggle_btn.click()
    assert input_widget.line_edit.echoMode() == QLineEdit.EchoMode.Normal
