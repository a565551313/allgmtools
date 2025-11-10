#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试invokeMethod调用
"""

import sys
import os
from PyQt6.QtWidgets import QApplication, QMessageBox

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.main_window import MainWindow
from network.client import GMToolsClient
from PyQt6.QtCore import QMetaObject, Q_ARG, Qt


def test_invoke_method():
    """测试invokeMethod是否被正确调用"""
    print("=" * 60)
    print("  调试invokeMethod调用")
    print("=" * 60)
    print()

    # 创建QApplication
    app = QApplication(sys.argv)

    # 创建窗口并显示
    client = GMToolsClient()
    main_window = MainWindow(client)
    main_window.show()  # 显示窗口

    # 设置客户端
    main_window.set_client(client)

    print("[OK] 窗口已显示（请查看桌面）")
    print()

    # 直接调用show_info_dialog来测试
    print("直接调用show_info_dialog方法...")
    QMetaObject.invokeMethod(
        main_window,
        "show_info_dialog",
        Qt.ConnectionType.QueuedConnection,
        Q_ARG(str, "这是一个测试消息")
    )
    print("[OK] invokeMethod已调用")
    print("信息框应该弹出了！")
    print()

    # 直接调用add_operation_log来测试
    print("直接调用add_operation_log方法...")
    QMetaObject.invokeMethod(
        main_window,
        "add_operation_log",
        Qt.ConnectionType.QueuedConnection,
        Q_ARG(int, 123),
        Q_ARG(str, "测试日志消息")
    )
    print("[OK] add_operation_log已调用")
    print()

    print("请查看：")
    print("1. 桌面上的信息框")
    print("2. 游戏管理 > 操作日志中的记录")
    print()

    # 5秒后自动退出
    from PyQt6.QtCore import QTimer
    QTimer.singleShot(5000, app.quit)

    # 运行事件循环
    app.exec()

    print()
    print("测试完成！")


if __name__ == "__main__":
    test_invoke_method()
