#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
最终验证脚本 - 检查所有修复是否成功
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def main():
    print("=" * 70)
    print(" GMTOOLS - FINAL VERIFICATION")
    print("=" * 70)

    # Test 1: Import DiscordMainWindow
    print("\n[Test 1/6] Import DiscordMainWindow...")
    try:
        from ui.discord_main_window import DiscordMainWindow
        print("    [PASS] Import successful")
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Test 2: Import QApplication
    print("\n[Test 2/6] Import QApplication...")
    try:
        from PyQt6.QtWidgets import QApplication
        print("    [PASS] Import successful")
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Test 3: Create application and window
    print("\n[Test 3/6] Create application and window...")
    try:
        app = QApplication([])
        window = DiscordMainWindow()
        print("    [PASS] Creation successful")
    except RecursionError:
        print("    [FAIL] Recursion error!")
        return False
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Test 4: Check player ID widget
    print("\n[Test 4/6] Check player_id widget...")
    try:
        has_widget = hasattr(window.content_area, 'player_id')
        if has_widget:
            print("    [PASS] player_id widget exists")
        else:
            print("    [FAIL] player_id widget missing")
            return False
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Test 5: Test history functionality
    print("\n[Test 5/6] Test history functionality...")
    try:
        window.content_area._add_player_id_to_history('1001')
        window.content_area._add_player_id_to_history('1002')
        history_count = len(window.content_area._player_id_history)
        if history_count >= 2:
            print(f"    [PASS] History works ({history_count} items)")
        else:
            print(f"    [FAIL] History issue ({history_count} items)")
            return False
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Test 6: Import main.py
    print("\n[Test 6/6] Check main.py...")
    try:
        import main
        print("    [PASS] main.py imports successfully")
    except SyntaxError as e:
        print(f"    [FAIL] Syntax error: {e}")
        return False
    except Exception as e:
        print(f"    [FAIL] {e}")
        return False

    # Cleanup
    try:
        window.close()
        del window
        del app
    except:
        pass

    print("\n" + "=" * 70)
    print(" [SUCCESS] ALL TESTS PASSED - PROJECT READY!")
    print("=" * 70)
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
