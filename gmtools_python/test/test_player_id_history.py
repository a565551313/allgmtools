#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试玩家ID历史记录功能
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from ui.discord_main_window import DiscordMainWindow


def test_player_id_history():
    """测试玩家ID历史记录功能"""
    print("=" * 60)
    print("测试玩家ID历史记录功能")
    print("=" * 60)

    # 创建应用程序
    app = QApplication([])

    # 创建主窗口
    window = DiscordMainWindow()

    # 测试1: 添加玩家ID到历史记录
    print("\n测试1: 添加玩家ID到历史记录")
    window.content_area._add_player_id_to_history('12345')
    window.content_area._add_player_id_to_history('67890')
    window.content_area._add_player_id_to_history('99999')

    print(f"History: {window.content_area._player_id_history}")
    assert '12345' in window.content_area._player_id_history, "12345 should be in history"
    assert '67890' in window.content_area._player_id_history, "67890 should be in history"
    assert '99999' in window.content_area._player_id_history, "99999 should be in history"
    print("[PASS] Test 1")

    # Test 2: Duplicate should move to front
    print("\nTest 2: Duplicate should move to front")
    window.content_area._add_player_id_to_history('12345')  # Add 12345 again
    print(f"History: {window.content_area._player_id_history}")
    assert window.content_area._player_id_history[0] == '12345', "12345 should be first"
    print("[PASS] Test 2")

    # Test 3: Set current player ID
    print("\nTest 3: Set current player ID")
    test_pid = '88888'
    window.content_area.player_id.setCurrentText(test_pid)
    current = window.content_area.get_player_id()
    print(f"Current player ID: {current}")
    assert current == test_pid, f"Current player ID should be {test_pid}"
    print("[PASS] Test 3")

    # Test 4: Validate player ID
    print("\nTest 4: Validate player ID")
    valid = window.content_area.player_id.currentText().strip().isdigit()
    print(f"Is current ID valid (digits only): {valid}")
    assert valid, "Current ID should be digits only"
    print("[PASS] Test 4")

    # Test 5: History limit
    print("\nTest 5: History limit (max 50)")
    for i in range(60):
        window.content_area._add_player_id_to_history(str(1000 + i))
    print(f"History count: {len(window.content_area._player_id_history)}")
    assert len(window.content_area._player_id_history) <= 50, "History should not exceed 50 items"
    print("[PASS] Test 5")

    print("\n" + "=" * 60)
    print("All tests PASSED!")
    print("=" * 60)

    # 清理
    window.close()
    del window
    del app


if __name__ == "__main__":
    try:
        test_player_id_history()
    except Exception as e:
        print(f"\n[FAIL] Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
