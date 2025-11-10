#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
立即测试信息框弹出功能
"""

import sys
import os
from PyQt6.QtWidgets import QApplication, QMessageBox

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient


def test_popup_now():
    """立即测试弹窗功能"""
    print("=" * 60)
    print("  立即测试弹窗功能")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    # 创建窗口（不显示，只用于调用方法）
    client = GMToolsClient()
    main_window = MainWindow(client)
    main_window.set_client(client)

    print("[OK] 窗口和客户端已创建")
    print()

    # 立即发送序号=7的消息
    print("正在发送序号=7的测试消息...")
    print("应该会立即弹出信息框")
    print()

    # 调用处理函数
    main_window.handle_global_receive({
        "seq_no": 7,
        "content": "#Y/玩家不在线无法操作",
        "raw_data": "test"
    })

    print("消息已发送（通过invokeMethod排队到GUI线程）")
    print("信息框应该会立即弹出！")
    print()
    print("请查看桌面上的信息框，然后点击确定关闭。")
    print("窗口会保持5秒，然后自动关闭。")
    print()

    # 5秒后自动退出
    from PyQt6.QtCore import QTimer
    QTimer.singleShot(5000, app.quit)

    # 运行事件循环
    app.exec()

    print()
    print("测试完成！")
    print()
    print("如果您看到了信息框，说明功能正常！")


if __name__ == "__main__":
    test_popup_now()
