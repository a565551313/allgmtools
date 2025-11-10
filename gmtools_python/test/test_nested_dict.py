#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试嵌套字典转Lua表功能
"""

import sys
sys.path.insert(0, '.')

from modules.base_module import BaseModule


def test_dict_to_lua_table():
    """测试字典转Lua表"""
    # 创建测试实例
    class TestModule(BaseModule):
        def init_ui(self):
            pass

    module = TestModule()

    # 测试1：简单字典
    data1 = {"名称": "11", "数量": "1"}
    result1 = module._dict_to_lua_table(data1)
    print(f"测试1 - 简单字典:")
    print(f"  输入: {data1}")
    print(f"  输出: {result1}")
    expected1 = '["名称"]="11",["数量"]="1"'
    print(f"  期望: {expected1}")
    print(f"  结果: {'✓ PASS' if result1 == expected1 else '✗ FAIL'}")
    print()

    # 测试2：嵌套字典
    data2 = {"名称": "11", "数量": "1", "参数": "测试"}
    result2 = module._dict_to_lua_table(data2)
    print(f"测试2 - 嵌套字典:")
    print(f"  输入: {data2}")
    print(f"  输出: {result2}")
    expected2 = '["名称"]="11",["数量"]="1",["参数"]="测试"'
    print(f"  期望: {expected2}")
    print(f"  结果: {'✓ PASS' if result2 == expected2 else '✗ FAIL'}")
    print()

    # 测试3：完整send_command测试
    print(f"测试3 - 完整send_command测试:")
    from unittest.mock import Mock
    mock_client = Mock()
    mock_client.connected = True
    module = TestModule(mock_client)

    test_data = {
        "玩家id": "1",
        "给予数据": {"名称": "11", "数量": "1"}
    }

    # 模拟send方法
    sent_data = []
    def mock_send(seq_no, content, account):
        sent_data.append((seq_no, content, account))
        return True

    mock_client.send = mock_send

    # 执行send_command
    module.send_command(9, "给予道具", test_data)

    if sent_data:
        seq_no, content, account = sent_data[0]
        print(f"  序号: {seq_no}")
        print(f"  账号: {account}")
        print(f"  内容: {content[:100]}...")

        # 检查内容是否包含正确的Lua表格式
        has_give_data = '"给予数据"={' in content
        has_lua_table = '["名称"]="11"' in content and '["数量"]="1"' in content

        print(f"  检查'给予数据'表结构: {'✓ 包含' if has_give_data else '✗ 缺失'}")
        print(f"  检查Lua表格式: {'✓ 正确' if has_lua_table else '✗ 错误'}")
        print(f"  整体结果: {'✓ PASS' if has_give_data and has_lua_table else '✗ FAIL'}")
    else:
        print("  ✗ 没有发送数据")


if __name__ == "__main__":
    test_dict_to_lua_table()
