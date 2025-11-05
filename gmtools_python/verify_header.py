#!/usr/bin/env python3
"""
验证标头是否正确添加
"""

import sys
import os
import msgpack

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.encryptor import GMToolsEncryptor
from config.settings import PACKET_HEADER, SEPARATOR

def verify():
    print("=" * 60)
    print("标头验证测试")
    print("=" * 60)

    # 创建测试数据
    seq_no = 1
    account = "a123456"
    password = "123456"
    content = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"

    print(f"原始数据: {data[:100]}...")

    # 加密
    encrypted = GMToolsEncryptor.encrypt(data)
    print(f"加密后: {encrypted[:50]}...")

    # MessagePack打包
    packed = msgpack.packb([encrypted])
    print(f"MessagePack长度: {len(packed)}")

    # 添加标头
    final_data = PACKET_HEADER + packed
    print(f"最终数据包长度: {len(final_data)}")

    # 检查标头
    print(f"\n标头检查:")
    print(f"  PACKET_HEADER: {PACKET_HEADER.hex(' ')}")
    print(f"  数据前4字节:  {final_data[:4].hex(' ')}")
    print(f"  匹配: {'✅' if final_data[:4] == PACKET_HEADER else '❌'}")

    print(f"\n完整数据包前20字节:")
    print(f"  {final_data[:20].hex(' ')}")

    # 模拟服务端验证
    print(f"\n模拟服务端验证:")
    if final_data[:4] == PACKET_HEADER:
        print(f"  ✅ 标头匹配")
        pure_data = final_data[4:]
        print(f"  去掉标头后: {pure_data[:20].hex(' ')}")
        print(f"  这就是服务端日志中显示的数据!")
    else:
        print(f"  ❌ 标头不匹配")

if __name__ == "__main__":
    verify()
