#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
带GUI的实际测试
验证消息处理功能是否正常工作
"""

import sys
import os
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient


def test_with_gui():
    """带GUI的测试"""
    print("=" * 60)
    print("  带GUI的完整功能测试")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    try:
        # 创建客户端
        client = GMToolsClient()

        # 创建主窗口
        main_window = MainWindow(client)
        main_window.show()  # 关键：显示窗口

        # 设置客户端（这会绑定消息处理函数）
        main_window.set_client(client)

        print("[OK] 主窗口已创建并显示")
        print("[OK] 客户端已设置")
        print()

        # 测试消息数据
        test_messages = [
            {"seq_no": 1, "content": "登录成功", "raw_data": "test"},
            {"seq_no": 2, "content": "查询角色信息完成", "raw_data": "test"},
            {"seq_no": 6, "content": "游戏管理操作成功", "raw_data": "test"},
            {"seq_no": 7, "content": "#Y/玩家不在线无法操作", "raw_data": "test"},
            {"seq_no": 8, "content": "装备添加成功", "raw_data": "test"},
        ]

        print("测试步骤：")
        print("1. 窗口已显示（请查看桌面）")
        print("2. 切换到'游戏管理'选项卡")
        print("3. 查看'操作日志'区域")
        print("4. 按回车键开始发送测试消息")
        print()

        # 等待用户按回车
        input("请按回车键开始测试...")

        print()
        print("开始发送测试消息...")
        print("-" * 60)

        for i, msg in enumerate(test_messages, 1):
            print(f"\n发送消息 {i}/{len(test_messages)}: 序号={msg['seq_no']}, 内容='{msg['content']}'")

            # 模拟接收到消息
            try:
                main_window.handle_global_receive(msg)
                print(f"  [OK] 已发送（通过invokeMethod排队到GUI线程）")
            except Exception as e:
                print(f"  [FAIL] 发送失败: {e}")
                import traceback
                traceback.print_exc()
                return False

            # 每次发送后稍等一下，让用户看到效果
            if msg['seq_no'] == 7:
                print("  [注意] 序号=7的消息会弹出信息框，请关闭它")
                QTimer.singleShot(500, app.processEvents)  # 稍微延迟处理事件
            else:
                print("  [日志] 消息已记录到操作日志")

        print()
        print("-" * 60)
        print()
        print("所有消息发送完成！")
        print()
        print("请检查：")
        print("1. 序号=7的消息是否弹出了信息框？")
        print("2. 其他消息是否记录到了'游戏管理 > 操作日志'中？")
        print()

        # 让用户查看结果
        input("请按回车键关闭测试窗口...")

        return True

    except Exception as e:
        print(f"[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_with_gui()
    if success:
        print()
        print("测试完成！")
    else:
        print()
        print("测试失败！")
    sys.exit(0 if success else 1)
