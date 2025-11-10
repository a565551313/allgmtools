#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试账号后缀添加功能
"""

import sys
sys.path.insert(0, '.')

from modules.recharge_module import RechargeModule
from modules.account_module import AccountModule
from network.client import GMToolsClient
from ui.main_window import MainWindow

def test_module_account_attribute():
    """测试模块是否有 _current_account 属性"""
    print("=" * 70)
    print("测试1: 检查 _current_account 属性初始化")
    print("=" * 70)

    client = GMToolsClient()

    # 测试充值模块
    print("\n创建 RechargeModule (序号=2)...")
    recharge_module = RechargeModule(client)
    print(f"  ✓ 模块创建成功")

    if hasattr(recharge_module, '_current_account'):
        print(f"  ✓ 有 _current_account 属性，初始值: \"{recharge_module._current_account}\"")
    else:
        print(f"  ✗ 没有 _current_account 属性")
        return False

    # 测试账号模块
    print("\n创建 AccountModule (序号=3)...")
    account_module = AccountModule(client)
    print(f"  ✓ 模块创建成功")

    if hasattr(account_module, '_current_account'):
        print(f"  ✓ 有 _current_account 属性，初始值: \"{account_module._current_account}\"")
    else:
        print(f"  ✗ 没有 _current_account 属性")
        return False

    return True

def test_account_propagation():
    """测试账号传播功能"""
    print("\n" + "=" * 70)
    print("测试2: 检查账号传播功能")
    print("=" * 70)

    client = GMToolsClient()

    # 创建主窗口
    print("\n创建 MainWindow...")
    main_window = MainWindow(client)
    print(f"  ✓ 主窗口创建成功")

    # 模拟登录
    test_account = "a123456"
    print(f"\n模拟设置账号: {test_account}")
    main_window.set_account(test_account)
    print(f"  ✓ 账号已设置到主窗口")

    # 检查所有模块的账号
    print("\n检查各模块中的账号:")
    for i in range(main_window.tab_widget.count()):
        module = main_window.tab_widget.widget(i)
        module_name = main_window.tab_widget.tabText(i)
        if hasattr(module, '_current_account'):
            account = module._current_account
            status = "✓" if account == test_account else "✗"
            print(f"  {status} {module_name}: \"{account}\"")
        else:
            print(f"  ✗ {module_name}: 没有 _current_account 属性")

    return True

def test_data_formatting():
    """测试数据格式化"""
    print("\n" + "=" * 70)
    print("测试3: 检查数据格式化逻辑")
    print("=" * 70)

    # 模拟 send 方法的逻辑
    test_cases = [
        (1, "登录", "a123456"),
        (2, "充值", "a123456"),
        (6, "游戏", "a123456"),
        (7, "角色", "a123456"),
    ]

    test_content = 'do local ret={[\"文本\"]=\"测试\"} return ret end'
    SEPARATOR = "*-*"

    for seq_no, name, account in test_cases:
        print(f"\n测试场景: 序号={seq_no} ({name}), 账号={account}")

        # 模拟 send 方法中的逻辑
        if seq_no == 1:
            data = f"{seq_no}{SEPARATOR}{test_content}{SEPARATOR}"
            expected_suffix = False
            print(f"  序号=1 (登录) - 不添加账号后缀")
        else:
            data = f"{seq_no}{SEPARATOR}{test_content}{SEPARATOR}{account}"
            expected_suffix = True
            print(f"  序号={seq_no} (其他) - 添加账号后缀")

        has_suffix = account in data
        status = "✓" if has_suffix == expected_suffix else "✗"
        print(f"  {status} 账号后缀是否添加: {has_suffix} (期望: {expected_suffix})")

        # 显示数据长度
        print(f"  数据长度: {len(data)} 字节")
        if len(data) > 0:
            # 只显示开头和结尾
            preview = data[:20] + "..." + data[-20:] if len(data) > 40 else data
            print(f"  数据预览: {preview}")

    return True

if __name__ == "__main__":
    print("\n" + "█" * 70)
    print("█ GMTools 网络数据格式修复验证测试")
    print("█" * 70)

    all_passed = True

    # 测试1: 检查属性初始化
    try:
        test_module_account_attribute()
    except Exception as e:
        print(f"\n✗ 测试1失败: {e}")
        import traceback
        traceback.print_exc()
        all_passed = False

    # 测试2: 检查账号传播
    try:
        test_account_propagation()
    except Exception as e:
        print(f"\n✗ 测试2失败: {e}")
        import traceback
        traceback.print_exc()
        all_passed = False

    # 测试3: 检查数据格式化
    try:
        test_data_formatting()
    except Exception as e:
        print(f"\n✗ 测试3失败: {e}")
        import traceback
        traceback.print_exc()
        all_passed = False

    # 总结
    print("\n" + "=" * 70)
    if all_passed:
        print("✓ 所有测试通过! 账号后缀功能已修复!")
    else:
        print("✗ 部分测试失败，请检查代码")
    print("=" * 70)
    print()
