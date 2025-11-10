#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
动态包头计算器
根据MessagePack数据长度动态计算正确的PACKET_HEADER
"""

def calculate_packet_header(msgpack_length):
    """
    根据MessagePack数据长度计算4字节包头

    Args:
        msgpack_length: MessagePack打包后的数据长度

    Returns:
        bytes: 4字节的包头
    """
    # 后两个字节固定（从Lua源码观察得出）
    last_two_bytes = b"\x80\xcb"

    # 当长度超过512字节时需要进位
    if msgpack_length > 512:
        # 进位机制：长度超过512，字节0从0x04开始，字节1为0x02
        # 长度512 -> 0x00 0x01
        # 长度513 -> 0x01 0x01
        # ...
        # 长度516 -> 0x04 0x02 (开始进位)
        base_value = 0x80 + (msgpack_length - 384)
        first_byte = base_value & 0xFF
        second_byte = 0x02  # 进位后第二个字节为0x02
    else:
        # 线性关系：first_byte = 0x80 + (length - 384)
        # 长度每增加1，第一字节增加1
        first_byte = (0x80 + (msgpack_length - 384)) & 0xFF
        second_byte = 0x01

    # 组装包头
    header = bytes([first_byte, second_byte]) + last_two_bytes

    return header


def get_packet_header_for_data(packed_data):
    """
    为实际的MessagePack数据计算包头

    Args:
        packed_data: MessagePack打包后的数据（bytes）

    Returns:
        bytes: 4字节的包头
    """
    return calculate_packet_header(len(packed_data))


# 测试
if __name__ == "__main__":
    test_cases = [
        # 长度 ≤ 512，不进位
        376,  # 已知案例
        384,  # 已知案例
        386,  # 用户提到
        360,  # 预测
        368,  # 预测
        372,  # 预测
        380,  # 预测
        388,  # 预测
        392,  # 预测
        396,  # 预测
        400,  # 预测
        512,  # 边界值：恰好512字节

        # 长度 > 512，进位机制
        513,  # 开始进位
        516,  # 用户验证案例
        520,  # 预测
        600,  # 预测
        800,  # 预测
        939,  # 用户测试案例
    ]

    print("Dynamic PACKET_HEADER Calculator")
    print("=" * 50)
    print("\n【长度 ≤ 512，不进位】")
    for length in test_cases:
        if length <= 512:
            header = calculate_packet_header(length)
            print(f"Length {length:3d} -> Header: {header.hex()}")

    print("\n【长度 > 512，进位机制】")
    for length in test_cases:
        if length > 512:
            header = calculate_packet_header(length)
            print(f"Length {length:3d} -> Header: {header.hex()}")
