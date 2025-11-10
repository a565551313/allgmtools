import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_custom_checkbox():
    app = QApplication([])
    from ui.custom_checkbox import CustomCheckbox
    cb = CustomCheckbox("记住密码")
    assert cb.text() == "记住密码"
    assert not cb.isChecked()
    cb.setChecked(True)
    assert cb.isChecked()
