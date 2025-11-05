#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
连接保持测试 - 简化版
"""

import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from network.client import GMToolsClient
from config.settings import GM_ACCOUNT, GM_PASSWORD

def test_connection():
    print("=" * 60)
    print("连接保持测试")
    print("=" * 60)

    client = GMToolsClient()

    def on_connect():
        print("[OK] 已连接")

    def on_disconnect():
        print("[WARN] 已断开")

    def on_receive(data):
        print(f"[RECV] 收到数据: {data}")

    def on_error(e):
        print(f"[ERR] 错误: {e}")

    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_receive = on_receive
    client.on_error = on_error

    # 连接
    print("\n1. 连接服务器...")
    if not client.connect():
        print("[FAIL] 连接失败!")
        return

    time.sleep(1)

    # 发送登录
    print("\n2. 发送登录数据...")
    success = client.send_login(GM_ACCOUNT, GM_PASSWORD, 1)
    print(f"[SEND] 登录数据已发送: {success}")

    # 检查连接状态
    print("\n3. 等待5秒，每秒检查连接状态...")
    for i in range(5):
        time.sleep(1)
        status = "已连接" if client.connected else "已断开"
        print(f"   第{i+1}秒: {status}")

    # 发送第二条消息
    print("\n4. 尝试发送第二条消息...")
    if client.connected:
        test_data = "do local ret={['test']='hello'} return ret end"
        success2 = client.send(2, test_data, "")
        print(f"[SEND] 第二条消息发送: {success2}")
    else:
        print("[WARN] 连接已断开，无法发送")

    # 最终状态
    print("\n" + "=" * 60)
    print("最终结果:")
    print(f"  连接状态: {'保持' if client.connected else '断开'}")
    print("=" * 60)

    # 不自动断开，等待用户观察
    print("\n按Ctrl+C手动断开连接，或等待30秒自动退出...")
    try:
        for i in range(30):
            time.sleep(1)
            if not client.connected:
                print(f"[INFO] 第{i+1}秒: 连接已断开")
                break
            print(f"[INFO] 第{i+1}秒: 连接保持中...")
    except KeyboardInterrupt:
        print("\n[USER] 用户中断")

    client.disconnect()
    print("[BYE] 测试结束")

if __name__ == "__main__":
    try:
        test_connection()
    except Exception as e:
        print(f"\n[EXCEPTION] 测试异常: {e}")
        import traceback
        traceback.print_exc()
