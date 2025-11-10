import sys
import os

# Add parent directory to path (to access ui module)
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication

def test_animated_button_states():
    app = QApplication([])
    from ui.animated_button import AnimatedButton
    btn = AnimatedButton("登录", 255, 44)
    assert btn.base_text == "登录"
    assert btn.base_width == 255
    # Test setting loading state
    btn.set_loading(True)
    # Check that it shows loading animation
    assert btn.loading
