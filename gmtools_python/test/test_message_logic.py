#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化测试：验证消息处理逻辑
不启动GUI，只测试核心逻辑
"""

import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


class MockGameModule:
    """模拟游戏管理模块"""
    def __init__(self):
        self.logs = []

    def add_log(self, message):
        """添加日志"""
        self.logs.append(message)
        print(f"  [日志] {message}")


class MockMainWindow:
    """模拟主窗口"""
    def __init__(self):
        self.game_module = MockGameModule()

    def handle_global_receive(self, data: dict):
        """
        全局接收消息处理函数
        根据序号决定处理方式：
        - 序号=7：显示信息框
        - 其他序号：添加到游戏管理模块的操作日志
        """
        if not data:
            return

        seq_no = data.get("seq_no")
        content = data.get("content", "")

        if seq_no is None:
            return

        print(f"[全局处理] 收到序号: {seq_no}, 内容: {content}")

        # 序号=7：显示信息框提示
        if seq_no == 7:
            print(f"  [信息框] 将显示: {content}")
        else:
            # 其他序号：添加到游戏管理模块的操作日志
            if self.game_module:
                self.game_module.add_log(f"[序号{seq_no}] {content}")


def test_message_logic():
    """测试消息处理逻辑"""
    print("=" * 60)
    print("  测试消息处理逻辑")
    print("=" * 60)
    print()

    # 创建模拟窗口
    main_window = MockMainWindow()

    # 测试消息数据
    test_messages = [
        {"seq_no": 1, "content": "登录成功"},
        {"seq_no": 2, "content": "查询角色信息完成"},
        {"seq_no": 6, "content": "游戏管理操作成功"},
        {"seq_no": 7, "content": "#Y/玩家不在线无法操作"},  # 这个会显示信息框
        {"seq_no": 8, "content": "装备添加成功"},
        {"seq_no": 100, "content": "批量操作完成"},
    ]

    print("开始模拟接收消息：")
    print("-" * 60)

    for i, msg in enumerate(test_messages, 1):
        print(f"\n测试 {i}: 序号={msg['seq_no']}, 内容='{msg['content']}'")
        print(f"  预期处理: {'显示信息框' if msg['seq_no'] == 7 else '记录到操作日志'}")

        # 模拟接收到消息
        try:
            main_window.handle_global_receive(msg)
            print(f"  [OK] 处理成功")
        except Exception as e:
            print(f"  [FAIL] 处理失败: {e}")
            import traceback
            traceback.print_exc()
            return False

    print()
    print("-" * 60)
    print()
    print("所有消息处理完成！")
    print()
    print("操作日志记录：")
    for log in main_window.game_module.logs:
        print(f"  - {log}")
    print()

    # 验证测试结果
    print("验证结果：")
    print("-" * 60)

    expected_logs = [
        "[序号1] 登录成功",
        "[序号2] 查询角色信息完成",
        "[序号6] 游戏管理操作成功",
        "[序号8] 装备添加成功",
        "[序号100] 批量操作完成",
    ]

    if main_window.game_module.logs == expected_logs:
        print("[OK] 所有测试通过！")
        print("  - 序号=7 显示信息框（未记录到日志）")
        print("  - 其他序号正确记录到操作日志")
        return True
    else:
        print("[FAIL] 测试失败！")
        print("预期日志：", expected_logs)
        print("实际日志：", main_window.game_module.logs)
        return False


if __name__ == "__main__":
    success = test_message_logic()
    print()
    sys.exit(0 if success else 1)
