#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试线程安全的消息处理
模拟网络线程向主窗口发送消息
"""

import sys
import os
import threading
import time
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import QTimer

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient


def test_thread_safety():
    """测试线程安全的消息处理"""
    print("=" * 60)
    print("  测试线程安全的消息处理")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    try:
        # 创建客户端
        client = GMToolsClient()

        # 创建主窗口
        main_window = MainWindow(client)
        main_window.show()  # 显示窗口

        # 设置客户端（这会绑定消息处理函数）
        main_window.set_client(client)

        print("[OK] 主窗口和客户端创建成功")
        print("[OK] 窗口已显示")
        print()

        # 模拟从不同线程发送消息
        def send_message_from_thread(seq_no, content, delay=0):
            """从线程发送消息"""
            time.sleep(delay)
            print(f"[线程] 准备发送消息: 序号={seq_no}, 内容='{content}'")
            try:
                # 模拟客户端回调（这会在当前线程中调用）
                main_window.handle_global_receive({
                    "seq_no": seq_no,
                    "content": content,
                    "raw_data": "test"
                })
                print(f"[线程] 消息已发送（通过invokeMethod延迟到GUI线程）")
            except Exception as e:
                print(f"[线程] 发送失败: {e}")
                import traceback
                traceback.print_exc()

        # 启动多个线程模拟并发消息
        threads = []

        # 线程1: 序号=1
        t1 = threading.Thread(target=send_message_from_thread, args=(1, "登录成功", 0.5))
        threads.append(t1)

        # 线程2: 序号=2
        t2 = threading.Thread(target=send_message_from_thread, args=(2, "查询角色信息完成", 1.0))
        threads.append(t2)

        # 线程3: 序号=7 (信息框)
        t3 = threading.Thread(target=send_message_from_thread, args=(7, "#Y/玩家不在线无法操作", 1.5))
        threads.append(t3)

        # 线程4: 序号=6
        t4 = threading.Thread(target=send_message_from_thread, args=(6, "游戏管理操作成功", 2.0))
        threads.append(t4)

        # 启动所有线程
        print("启动测试线程...")
        for t in threads:
            t.start()

        print()
        print("-" * 60)
        print("测试说明：")
        print("1. 模拟了4个线程同时发送消息")
        print("2. 序号=7的消息会显示信息框（请手动关闭）")
        print("3. 其他序号的消息会记录到操作日志")
        print("4. 请查看游戏管理模块选项卡中的'操作日志'区域")
        print("-" * 60)
        print()

        # 等待所有线程完成
        for t in threads:
            t.join()

        print()
        print("所有消息发送完成！")
        print("请查看界面上的变化...")
        print()

        # 5秒后自动关闭
        print("5秒后将自动关闭测试窗口...")
        QTimer.singleShot(5000, app.quit)

        # 运行应用
        app.exec()

        print("测试窗口已关闭")
        print()
        print("[OK] 线程安全测试完成！")
        return True

    except Exception as e:
        print(f"[FAIL] 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_thread_safety()
    sys.exit(0 if success else 1)
