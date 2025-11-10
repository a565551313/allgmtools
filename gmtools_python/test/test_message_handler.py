#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试消息处理功能
验证序号=7显示信息框，其他序号记录到操作日志
"""

import sys
import os
from PyQt6.QtWidgets import QApplication

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient


def test_message_handler():
    """测试消息处理功能"""
    print("=" * 60)
    print("  测试消息处理功能")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    try:
        # 创建客户端
        client = GMToolsClient()

        # 创建主窗口
        main_window = MainWindow(client)

        # 设置客户端（这会绑定消息处理函数）
        main_window.set_client(client)

        print("[OK] 主窗口和客户端创建成功")
        print()

        # 测试消息数据
        test_messages = [
            {"seq_no": 1, "content": "登录成功", "raw_data": "test"},
            {"seq_no": 2, "content": "查询角色信息完成", "raw_data": "test"},
            {"seq_no": 6, "content": "游戏管理操作成功", "raw_data": "test"},
            {"seq_no": 7, "content": "#Y/玩家不在线无法操作", "raw_data": "test"},  # 这个会显示信息框
            {"seq_no": 8, "content": "装备添加成功", "raw_data": "test"},
            {"seq_no": 100, "content": "批量操作完成", "raw_data": "test"},
        ]

        print("开始模拟接收消息：")
        print("-" * 60)

        for i, msg in enumerate(test_messages, 1):
            print(f"\n测试 {i}: 序号={msg['seq_no']}, 内容='{msg['content']}'")
            print(f"  预期处理方式: {'显示信息框' if msg['seq_no'] == 7 else '记录到操作日志'}")
            print(f"  实际处理:")

            # 模拟接收到消息
            try:
                main_window.handle_global_receive(msg)
                print(f"  [OK] 处理成功")
            except Exception as e:
                print(f"  [FAIL] 处理失败: {e}")

        print()
        print("-" * 60)
        print()
        print("测试完成！")
        print()
        print("注意：")
        print("1. 序号=7的消息会显示信息框（需要手动关闭）")
        print("2. 其他序号的消息会记录到游戏管理模块的操作日志中")
        print("3. 请查看游戏管理模块选项卡中的'操作日志'区域")
        print()
        print("5秒后将自动关闭测试窗口...")
        print()

        # 5秒后自动关闭
        from PyQt6.QtCore import QTimer
        QTimer.singleShot(5000, app.quit)

        # 运行应用
        app.exec()

        print("测试窗口已关闭")
        return True

    except Exception as e:
        print(f"[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_message_handler()
    sys.exit(0 if success else 1)
