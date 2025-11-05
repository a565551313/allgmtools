#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
连接保持测试
测试发送数据后连接是否保持
"""

import sys
import os
import time

# 添加项目根目录
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from network.client import GMToolsClient
from config.settings import GM_ACCOUNT, GM_PASSWORD

def test_connection_persistence():
    """测试连接持久性"""
    print("=" * 60)
    print("连接保持测试 - 验证发送数据后连接不断开")
    print("=" * 60)

    client = GMToolsClient()

    # 连接回调
    def on_connect():
        print("[CONNECT] 已连接")

    def on_disconnect():
        print("[DISCONNECT] 已断开")

    def on_receive(data):
        print(f"[RECEIVE] 收到数据: {data}")

    def on_error(e):
        print(f"[ERROR] 错误: {e}")

    client.on_connect = on_connect
    client.on_disconnect = on_disconnect
    client.on_receive = on_receive
    client.on_error = on_error

    # 连接到服务器
    print(f"\n1. 连接到服务器 {client.host}:{client.port}...")
    if not client.connect():
        print("[FAIL] 连接失败!")
        return False

    time.sleep(1)  # 等待连接稳定

    # 发送登录数据
    print(f"\n2. 发送登录数据...")
    success = client.send_login(GM_ACCOUNT, GM_PASSWORD, 1)
    if not success:
        print("[FAIL] 发送失败!")
        return False

    print("[OK] 登录数据已发送")

    # 等待并检查连接状态
    print(f"\n3. 等待5秒，检查连接是否保持...")
    for i in range(5):
        time.sleep(1)
        if client.connected:
            print(f"   - 第{i+1}秒: 连接状态 - 已连接 ✓")
        else:
            print(f"   - 第{i+1}秒: 连接状态 - 已断开 ✗")
            break

    # 检查最终连接状态
    print(f"\n4. 最终连接状态检查:")
    if client.connected:
        print("   ✓ 连接保持成功!")
    else:
        print("   ✗ 连接已断开!")

    # 尝试发送第二条消息
    if client.connected:
        print(f"\n5. 尝试发送第二条消息...")
        time.sleep(1)
        test_data = "do local ret={['test']='hello'} return ret end"
        success2 = client.send(2, test_data, "")

        if success2:
            print("   ✓ 第二条消息发送成功!")
        else:
            print("   ✗ 第二条消息发送失败!")

    # 等待响应
    print(f"\n6. 等待5秒，检查是否收到响应...")
    for i in range(5):
        time.sleep(1)

    # 最终状态
    print(f"\n" + "=" * 60)
    print(f"测试结果:")
    print(f"  初始连接: {'✓' if client.connected else '✗'}")
    print(f"  登录发送: {'✓' if success else '✗'}")
    print(f"  连接保持: {'✓' if client.connected else '✗'}")
    print(f"  第二条消息: {'✓' if 'success2' in locals() and success2 else '✗'}")
    print("=" * 60)

    # 等待用户输入
    input("\n按Enter键退出并断开连接...")
    client.disconnect()
    return True

if __name__ == "__main__":
    try:
        test_connection_persistence()
    except KeyboardInterrupt:
        print("\n\n[INTERRUPT] 测试被用户中断")
    except Exception as e:
        print(f"\n\n[EXCEPTION] 测试异常: {e}")
        import traceback
        traceback.print_exc()
