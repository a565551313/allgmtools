#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
完整流程测试：登录 → 跳转到主窗口 → 消息处理
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient


def test_complete_flow():
    """测试完整流程"""
    print("=" * 60)
    print("  完整流程测试")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    try:
        # 创建客户端
        client = GMToolsClient()

        # 创建主窗口（模拟登录成功后）
        print("1. 创建主窗口...")
        main_window = MainWindow(client)

        # 设置客户端
        print("2. 设置客户端（绑定on_receive）...")
        main_window.set_client(client)

        print("3. 验证on_receive绑定...")
        if client.on_receive and client.on_receive.__name__ == 'handle_global_receive':
            print("   [OK] on_receive已正确绑定到handle_global_receive")
        else:
            print(f"   [FAIL] on_receive绑定异常: {client.on_receive}")
            return False

        # 模拟登录成功
        print("4. 模拟登录成功（序号=7）...")
        login_data = {
            "seq_no": 7,
            "content": "#Y/登录成功",
            "raw_data": "test"
        }
        main_window.handle_global_receive(login_data)
        print("   [OK] 登录成功消息已发送（会显示信息框）")

        # 模拟其他操作
        print("5. 模拟其他操作消息...")
        operation_messages = [
            {"seq_no": 1, "content": "操作成功", "raw_data": "test"},
            {"seq_no": 6, "content": "游戏管理操作完成", "raw_data": "test"},
            {"seq_no": 8, "content": "装备查询完成", "raw_data": "test"},
        ]

        for msg in operation_messages:
            main_window.handle_global_receive(msg)
            print(f"   [OK] 序号={msg['seq_no']} 已处理（会记录到日志）")

        print()
        print("=" * 60)
        print("所有测试通过！")
        print()
        print("预期结果：")
        print("- 登录成功消息（序号=7）显示信息框")
        print("- 其他消息记录到游戏管理模块的操作日志")
        print("=" * 60)
        print()

        # 3秒后自动关闭
        QTimer.singleShot(3000, app.quit)
        app.exec()

        return True

    except Exception as e:
        print(f"[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_complete_flow()
    sys.exit(0 if success else 1)
