#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试历史记录删除和清空功能
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from ui.discord_main_window import DiscordMainWindow, PlayerIDComboBox


def test_delete_and_clear():
    """测试删除和清空功能"""
    print("=" * 60)
    print("测试历史记录删除和清空功能")
    print("=" * 60)

    app = QApplication([])
    window = DiscordMainWindow()

    # Test 1: 添加多个历史记录
    print("\n[1] 添加多个历史记录...")
    window.content_area._add_player_id_to_history('1001')
    window.content_area._add_player_id_to_history('1002')
    window.content_area._add_player_id_to_history('1003')
    window.content_area._add_player_id_to_history('1004')
    window.content_area._add_player_id_to_history('1005')

    count = len(window.content_area._player_id_history)
    print(f"    历史记录数量: {count}")
    assert count == 5, "应该有5条记录"
    print("    [PASS] 添加成功")

    # Test 2: 测试删除功能
    print("\n[2] 测试删除功能...")
    initial_count = len(window.content_area._player_id_history)
    window.content_area._remove_player_id_from_history('1003')
    new_count = len(window.content_area._player_id_history)
    print(f"    删除前: {initial_count}, 删除后: {new_count}")
    assert new_count == initial_count - 1, "记录数量应该减少1"
    assert '1003' not in window.content_area._player_id_history, "1003应该被删除"
    print("    [PASS] 删除成功")

    # Test 3: 测试清空功能
    print("\n[3] 测试清空功能...")
    window.content_area._add_player_id_to_history('2001')
    window.content_area._add_player_id_to_history('2002')
    print(f"    清空前: {len(window.content_area._player_id_history)} 条记录")
    window.content_area._clear_player_id_history()
    print(f"    清空后: {len(window.content_area._player_id_history)} 条记录")
    assert len(window.content_area._player_id_history) == 0, "记录应该全部清空"
    print("    [PASS] 清空成功")

    # Test 4: 测试数量限制（最多10个）
    print("\n[4] 测试数量限制（最多10个）...")
    for i in range(15):  # 添加15个
        window.content_area._add_player_id_to_history(str(3000 + i))

    count = len(window.content_area._player_id_history)
    print(f"    添加15个后实际数量: {count}")
    assert count == 10, f"应该限制为10个，实际为{count}个"
    print("    [PASS] 数量限制正常")

    # Test 5: 验证模型更新
    print("\n[5] 验证模型更新...")
    model = window.content_area.player_id.model()
    print(f"    模型类型: {type(model).__name__}")
    assert hasattr(model, '_history'), "模型应该有_history属性"
    assert len(model._history) == 10, "模型中应该有10个记录"
    print("    [PASS] 模型正常")

    # Test 6: 测试重复ID处理
    print("\n[6] 测试重复ID处理...")
    window.content_area._clear_player_id_history()
    window.content_area._add_player_id_to_history('4001')
    window.content_area._add_player_id_to_history('4002')
    window.content_area._add_player_id_to_history('4001')  # 重复添加
    count = len(window.content_area._player_id_history)
    print(f"    添加重复ID后数量: {count}")
    assert count == 2, "重复ID应该移到最后面，不会增加数量"
    assert window.content_area._player_id_history[0] == '4001', "重复ID应该在最前面"
    print("    [PASS] 重复处理正常")

    print("\n" + "=" * 60)
    print("所有测试通过！")
    print("删除和清空功能工作正常！")
    print("=" * 60)

    window.close()
    del window
    del app


if __name__ == "__main__":
    try:
        test_delete_and_clear()
    except Exception as e:
        print(f"\n[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
