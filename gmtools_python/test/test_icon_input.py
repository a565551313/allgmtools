import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_icon_input_renders():
    app = QApplication([])
    from ui.icon_input import IconInput
    input_widget = IconInput("👤", "输入账号...")
    assert input_widget.icon_label.text() == "👤"
    assert input_widget.placeholder == "输入账号..."
