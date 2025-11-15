#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试全新Discord风格UI
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication
from ui.discord_main_window import DiscordMainWindow


class MockClient:
    def __init__(self):
        self.connected = False

    def connect(self):
        self.connected = True

    def disconnect(self):
        self.connected = False

    def send(self, seq_no, content, extra):
        print(f"[客户端] 发送命令。")
        return True


def main():
    app = QApplication(sys.argv)

    client = MockClient()
    client.connect()

    window = DiscordMainWindow(client=client)
    window.set_account("测试用户")
    window.update_connection_status(True)
    window.show()

    print("\n" + "="*60)
    print("全新Discord风格UI已启动！")
    print("="*60)
    print("\n特点:")
    print("  - 极简标题栏")
    print("  - 窄侧边导航栏（72px）")
    print("  - 现代化按钮设计")
    print("  - 大面积内容区域")
    print("  - 简洁状态栏")
    print("="*60)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
