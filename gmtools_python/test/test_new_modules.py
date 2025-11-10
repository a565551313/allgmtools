#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试新模块导入"""

import sys
import os

# 添加项目根目录
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

try:
    from network.client import GMToolsClient
    from ui.main_window import MainWindow

    print("=== Testing MainWindow ===")
    client = GMToolsClient()
    main_window = MainWindow(client)

    tab_count = main_window.tab_widget.count()
    print(f"MainWindow created successfully!")
    print(f"Number of tabs: {tab_count}")
    print("\nTabs list:")
    for i in range(tab_count):
        tab_text = main_window.tab_widget.tabText(i)
        print(f"  {i+1}. {tab_text}")

    print("\n=== All tests passed! ===")

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
