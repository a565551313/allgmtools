#!/usr/bin/env python3
"""
测试数据接收修复效果
模拟接收数据并验证包长计算是否正确
"""

import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

import msgpack
from network.client import GMToolsClient
from utils.encryptor import GMToolsEncryptor
from network.dynamic_header import calculate_packet_header

def test_packet_length_calculation():
    """测试包长计算是否正确"""
    print("=" * 60)
    print("测试包长计算修复效果")
    print("=" * 60)

    # 创建一个客户端实例
    client = GMToolsClient()

    # 测试数据
    test_data_list = [
        "do local ret={序号=1,内容=\"#Y/登录成功\"} return ret end",
        "do local ret={序号=2,内容=\"#Y/获取角色列表成功\"} return ret end",
        "do local ret={序号=3,内容=\"#Y/这是一个很长的测试消息内容，包含了很多字符和特殊符号！@#$%^&*()_+-=[]{}|;':,./<>?\"} return ret end",
    ]

    for i, test_data in enumerate(test_data_list, 1):
        print(f"\n测试用例 {i}:")
        print("-" * 60)
        print(f"原始数据: {test_data[:50]}...")

        # 加密
        encrypted_data = GMToolsEncryptor.encrypt(test_data)
        print(f"加密后数据长度: {len(encrypted_data)} 字节")

        # 使用MessagePack打包
        packed = msgpack.packb([encrypted_data], use_bin_type=True)
        print(f"MessagePack打包后长度: {len(packed)} 字节")

        # 计算包头
        packet_header = calculate_packet_header(len(packed))
        final_packet = packet_header + packed
        print(f"最终数据包长度: {len(final_packet)} 字节 (包头:{len(packet_header)} + 数据:{len(packed)})")

        # 测试_calculate_consumed_bytes方法
        consumed = client._calculate_consumed_bytes(packed)
        print(f"calculate_consumed_bytes计算结果: {consumed} 字节")
        print(f"实际MessagePack长度: {len(packed)} 字节")

        # 验证是否正确
        if consumed == len(packed):
            print("[OK] 包长计算正确！")
        else:
            print(f"[FAIL] 包长计算错误！差异: {abs(consumed - len(packed))} 字节")

        # 验证数据包可以正确解析
        try:
            # 模拟接收端解析
            if len(final_packet) >= 4:
                # 验证包头
                header = final_packet[:4]
                print(f"包头: {header.hex()}")

                # 解包数据部分
                data_part = final_packet[4:]
                unpacker = msgpack.Unpacker(raw=False)
                unpacker.feed(data_part)
                unpacked = next(iter(unpacker))

                if isinstance(unpacked, list) and len(unpacked) > 0:
                    decrypted = GMToolsEncryptor.decrypt(unpacked[0])
                    print(f"解密后数据: {decrypted[:50]}...")
                    print("[OK] 数据包可以正确解析！")
        except Exception as e:
            print(f"[FAIL] 数据包解析失败: {e}")

def test_buffer_processing():
    """测试Buffer处理逻辑"""
    print("\n" + "=" * 60)
    print("测试Buffer处理逻辑")
    print("=" * 60)

    client = GMToolsClient()

    # 创建多个数据包
    packets = []
    for i in range(3):
        data = f"do local ret={{序号={i+1},内容=\"测试数据{i+1}\"}} return ret end"
        encrypted = GMToolsEncryptor.encrypt(data)
        packed = msgpack.packb([encrypted], use_bin_type=True)
        header = calculate_packet_header(len(packed))
        packet = header + packed
        packets.append(packet)
        print(f"数据包 {i+1}: 总长度={len(packet)} (头:{len(header)} + 数据:{len(packed)})")

    # 合并所有数据包
    combined_buffer = b''.join(packets)
    print(f"\n合并后Buffer长度: {len(combined_buffer)} 字节")

    # 模拟逐步处理
    processed = 0
    packet_count = 0
    buffer = combined_buffer

    while len(buffer) - processed >= 4:
        packet_count += 1
        packet_start = processed
        data_start = packet_start + 4
        remaining_data = buffer[data_start:]

        try:
            temp_unpacker = msgpack.Unpacker(raw=False)
            temp_unpacker.feed(remaining_data)
            unpacked = next(iter(temp_unpacker))

            if isinstance(unpacked, list) and len(unpacked) > 0:
                decrypted = GMToolsEncryptor.decrypt(unpacked[0])
                print(f"\n处理数据包 {packet_count}: {decrypted[:30]}...")

            # 计算实际消耗的字节数
            consumed = client._calculate_consumed_bytes(remaining_data)
            packet_length = 4 + consumed
            processed += packet_length

            print(f"  位置: {packet_start}, 数据部分: {len(remaining_data)} 字节")
            print(f"  消耗: {consumed} 字节, 包长: {packet_length} 字节")
            print(f"  已处理: {processed} 字节, 剩余: {len(buffer) - processed} 字节")

        except msgpack.OutOfData:
            print(f"\n数据不完整，剩余: {len(buffer) - processed} 字节")
            break
        except Exception as e:
            print(f"\n处理失败: {e}")
            break

    print(f"\n最终已处理: {processed} 字节, Buffer剩余: {len(buffer) - processed} 字节")
    if processed == len(buffer):
        print("[OK] 所有数据都被正确处理！")
    else:
        print(f"[FAIL] 有 {len(buffer) - processed} 字节数据未被处理")

if __name__ == "__main__":
    try:
        test_packet_length_calculation()
        test_buffer_processing()
        print("\n" + "=" * 60)
        print("测试完成！")
        print("=" * 60)
    except Exception as e:
        print(f"\n测试过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
