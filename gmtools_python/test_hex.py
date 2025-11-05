#!/usr/bin/env python3
"""
验证数据包十六进制格式
"""

import sys
import os
import msgpack

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.encryptor import GMToolsEncryptor
from config.settings import PACKET_HEADER, SEPARATOR

def create_login_packet():
    """创建登录数据包并输出十六进制"""
    seq_no = 1
    account = "a123456"
    password = "123456"
    content = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'

    # 组装数据（不含账号字段）
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"
    print(f"原始数据: {data[:100]}...")

    # 加密
    encrypted = GMToolsEncryptor.encrypt(data)
    print(f"加密后: {encrypted[:100]}...")

    # MessagePack打包
    packed = msgpack.packb([encrypted])
    print(f"MessagePack: {packed[:20]}... (长度: {len(packed)})")

    # 添加标头（不添加长度头）
    final = PACKET_HEADER + packed
    print(f"\n最终数据包十六进制:")
    hex_str = final.hex(' ')
    print(hex_str)

    # 提取前40字节对比
    print(f"\n前40字节: {final[:40].hex(' ')}")

    # 对比分析.txt中的LUA版本
    lua_hex = "91 DA 01 74 71 4C 2C 64 65 2C 63 6A 2C 78 69 2C 71 4C 2C 43 4F 2C 76 64 2C 56 50 2C 58 43 2C 68 59 2C 71 36 2C 30 57 2C 71 4C 2C 64 65 2C 41 75 2C 43 4F 2C 32 33 2C 32 57 2C 65 73 2C 59 78 2C 76 74 2C 78 69 2C 43 62 2C 6A 31 2C 76 74 2C 5A 75 2C 32 33 2C 55 63 2C 76 74 2C 63 4B 2C 43 62 2C 78 69 2C 50 66 2C 4E 52 2C 76 64 2C 57 61 2C 45 54 2C 56 50 2C 6A 31 2C 68 59 2C 43 78 2C 57 61 2C 43 4F 2C 63 4B 2C 77 64 2C 78 69 2C 44 54 2C 6D 50 2C 69 73 2C 33 43 2C 41 75 2C 53 39 2C 71 4C 2C 61 62 2C 71 4C 2C 71 36 2C 32 33 2C 64 65 2C 51 69 2C 68 59 2C 50 57 2C 70 46 2C 6A 31 2C 68 59 2C 56 50 2C 64 63 2C 41 61 2C 77 64 2C 53 39 2C 33 43 2C 44 54 2C 6D 50 2C 69 73 2C 33 43 2C 44 54 2C 55 63 2C 71 4C 2C 64 65 2C 41 75 2C 43 4F 2C 32 33 2C 32 57 2C 75 32 2C 5A 75 2C 41 75 2C 48 75 2C 71 36 2C 4A 41 2C 64 63 2C 44 47 2C 65 73 2C 71 36 2C 6D 50 2C 4E 52 2C 44 54 2C 41 61 2C 41 75 2C 44 32 2C 44 54 2C 50 38 2C 6D 50 2C 63 4B 2C 43 62 2C 50 38 2C 76 74 2C 44 47 2C 76 64 2C 53 39 2C 71 4C 2C 61 62 2C 71 4C 2C 71 36 2C 32 33 2C 33 43 2C 6D 39 2C 6E 42 2C 58 43 2C 61 62 2C 63 6A 2C 78 69 2C 71 4C 2C 43 4F 2C 76 64 2C 56 50 2C"

    print(f"\nLUA版本前40字节: {lua_hex[:120]}")
    print(f"Pyth版本前40字节: {final[:40].hex(' ')}")

    # 对比前40字节
    python_hex = final[:40].hex(' ')
    if python_hex == lua_hex[:120]:
        print("\n[SUCCESS] 十六进制格式与LUA版本完全匹配！")
    else:
        print("\n[WARNING] 十六进制格式不匹配")
        print(f"LUA:  {lua_hex[:120]}")
        print(f"Py:   {python_hex}")

if __name__ == "__main__":
    print("=" * 60)
    print("数据包格式验证")
    print("=" * 60)
    create_login_packet()
