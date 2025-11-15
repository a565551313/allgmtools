#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试失去焦点保存历史记录功能
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from ui.discord_main_window import DiscordMainWindow, PlayerIDComboBox


def test_focus_out_save():
    """测试失去焦点时保存历史记录"""
    print("=" * 60)
    print("测试失去焦点保存历史记录功能")
    print("=" * 60)

    app = QApplication([])
    window = DiscordMainWindow()

    # Test 1: Check type
    print("\n[1] Check PlayerIDComboBox type...")
    assert isinstance(window.content_area.player_id, PlayerIDComboBox), "Should be PlayerIDComboBox"
    print("    [PASS] Type is correct")

    # Test 2: Check initial history
    print("\n[2] Check initial history...")
    initial_count = len(window.content_area._player_id_history)
    print(f"    Initial history count: {initial_count}")

    # Test 3: Simulate focus out event
    print("\n[3] Simulate setting player ID and focus out...")
    window.content_area.player_id.blockSignals(True)
    window.content_area.player_id.setCurrentText('99999')
    window.content_area.player_id.blockSignals(False)

    from PyQt6.QtCore import QEvent
    from PyQt6.QtGui import QFocusEvent

    focus_event = QFocusEvent(QEvent.Type.FocusOut)
    window.content_area.player_id.focusOutEvent(focus_event)

    print(f"    Set player ID: 99999")
    print(f"    History count after focus out: {len(window.content_area._player_id_history)}")

    assert '99999' in window.content_area._player_id_history, "99999 should be saved"
    print("    [PASS] Saved on focus out")

    # Test 4: Test no auto-save during typing
    print("\n[4] Test no auto-save during typing...")
    window.content_area._player_id_history.clear()
    print("    Cleared history")

    window.content_area.player_id.blockSignals(True)
    window.content_area.player_id.setCurrentText('88888')
    print("    Set text: 88888 (no focus out)")
    print(f"    History count: {len(window.content_area._player_id_history)}")

    assert '88888' not in window.content_area._player_id_history, "Should not save without focus out"
    print("    [PASS] No auto-save during typing")

    # Test 5: Test invalid ID not saved
    print("\n[5] Test invalid ID not saved...")
    window.content_area.player_id.blockSignals(True)
    window.content_area.player_id.setCurrentText('abc123')
    window.content_area.player_id.blockSignals(False)

    focus_event = QFocusEvent(QEvent.Type.FocusOut)
    window.content_area.player_id.focusOutEvent(focus_event)

    assert 'abc123' not in window.content_area._player_id_history, "Invalid ID should not save"
    print("    [PASS] Invalid ID not saved")

    # Test 6: Test empty string not saved
    print("\n[6] Test empty string not saved...")
    window.content_area._player_id_history.clear()
    window.content_area.player_id.blockSignals(True)
    window.content_area.player_id.setCurrentText('')
    window.content_area.player_id.blockSignals(False)

    focus_event = QFocusEvent(QEvent.Type.FocusOut)
    window.content_area.player_id.focusOutEvent(focus_event)

    assert len(window.content_area._player_id_history) == 0, "Empty string should not save"
    print("    [PASS] Empty string not saved")

    print("\n" + "=" * 60)
    print("All tests PASSED!")
    print("Focus out save works correctly!")
    print("=" * 60)

    window.close()
    del window
    del app


if __name__ == "__main__":
    try:
        test_focus_out_save()
    except Exception as e:
        print(f"\n[FAIL] Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
