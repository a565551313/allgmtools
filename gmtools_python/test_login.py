#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GMTools登录功能测试脚本
"""

import sys
import os
import time
from typing import Dict, Any

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入自定义模块
from utils.encryptor import GMToolsEncryptor
from network.client import GMToolsClient
from config.settings import SEPARATOR, SERVER_HOST, SERVER_PORT, GM_ACCOUNT, GM_PASSWORD


def test_encryption():
    """测试加密功能"""
    print("\n" + "=" * 60)
    print("测试1: 加密解密功能")
    print("=" * 60)

    # 测试数据
    test_data = "1fgffgf12345*-*12345fgf12345*-*12345"

    # 加密
    encrypted = GMToolsEncryptor.encrypt(test_data)
    print(f"原始数据: {test_data}")
    print(f"加密后:   {encrypted[:100]}...")

    # 解密
    decrypted = GMToolsEncryptor.decrypt(encrypted)
    print(f"解密后:   {decrypted}")

    # 验证
    if test_data == decrypted:
        print("[PASS] 加密解密测试通过!")
        return True
    else:
        print("[FAIL] 加密解密测试失败!")
        return False


def test_encrypt_lua_equivalent():
    """测试与Lua等价的加密"""
    print("\n" + "=" * 60)
    print("测试2: 与Lua等价性测试")
    print("=" * 60)

    # 模拟登录数据包
    # 格式: 序号 + 分隔符 + 内容 + 分隔符 + 账号
    seq_no = 1
    account = "a123456"
    password = "123456"

    # Lua代码字符串格式（根据分析.txt）
    content_str = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'

    # 组装数据（不含账号字段）
    raw_data = f"{seq_no}{SEPARATOR}{content_str}{SEPARATOR}"
    print(f"原始数据: {raw_data[:100]}...")

    # 加密
    encrypted = GMToolsEncryptor.encrypt(raw_data)
    print(f"加密后:   {encrypted[:100]}...")

    # 解密验证
    decrypted = GMToolsEncryptor.decrypt(encrypted)
    print(f"解密后:   {decrypted[:100]}...")

    if raw_data == decrypted:
        print("[PASS] 登录数据包加密测试通过!")
        return True
    else:
        print("[FAIL] 登录数据包加密测试失败!")
        print(f"期望: {raw_data}")
        print(f"实际: {decrypted}")
        return False


def test_client_connection():
    """测试客户端连接"""
    print("\n" + "=" * 60)
    print("测试3: 客户端连接测试")
    print("=" * 60)

    client = GMToolsClient()

    # 设置回调
    client.on_connect = lambda: print("  -> 连接成功!")
    client.on_disconnect = lambda: print("  -> 连接断开!")
    client.on_error = lambda e: print(f"  -> 错误: {e}")
    client.on_receive = lambda data: print(f"  -> 收到数据: {data}")

    print(f"正在连接服务器 {SERVER_HOST}:{SERVER_PORT}...")

    if client.connect():
        print("[PASS] 连接成功!")

        # 等待一下
        time.sleep(1)

        # 断开连接
        client.disconnect()
        return True
    else:
        print("[FAIL] 连接失败!")
        return False


def test_login_packet():
    """测试登录数据包发送"""
    print("\n" + "=" * 60)
    print("测试4: 登录数据包发送测试")
    print("=" * 60)

    client = GMToolsClient()

    print(f"正在连接服务器 {SERVER_HOST}:{SERVER_PORT}...")

    if not client.connect():
        print("[FAIL] 连接失败,无法测试登录!")
        return False

    print("发送登录数据包...")

    # 发送登录数据
    result = client.send_login(GM_ACCOUNT, GM_PASSWORD, seq_no=1)

    if result:
        print("[PASS] 登录数据包发送成功!")
    else:
        print("[FAIL] 登录数据包发送失败!")

    # 等待响应
    print("等待服务器响应 (5秒)...")
    time.sleep(5)

    # 断开连接
    client.disconnect()

    return result


def run_all_tests():
    """运行所有测试"""
    print("\n" + "#" * 60)
    print("# GMTools Python移植版 - 登录功能测试")
    print("#" * 60)

    results = []

    # 测试1: 加密功能
    results.append(("加密解密", test_encryption()))

    # 测试2: 等价性
    results.append(("等价性", test_encrypt_lua_equivalent()))

    # 测试3: 连接
    results.append(("连接", test_client_connection()))

    # 测试4: 登录
    results.append(("登录", test_login_packet()))

    # 显示结果
    print("\n" + "=" * 60)
    print("测试结果汇总")
    print("=" * 60)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for test_name, result in results:
        status = "[PASS] 通过" if result else "[FAIL] 失败"
        print(f"  {test_name:20s} {status}")

    print("=" * 60)
    print(f"总计: {passed}/{total} 测试通过")

    if passed == total:
        print("All tests passed!")
        return 0
    else:
        print("Warning: Some tests failed!")
        return 1


if __name__ == "__main__":
    sys.exit(run_all_tests())
