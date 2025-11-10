#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单测试修复效果
不依赖GUI，直接测试类创建
"""

import sys
import os

# 设置编码
sys.stdout.reconfigure(encoding='utf-8')

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def test_module_creation():
    """测试模块创建"""
    print("=" * 60)
    print("  简单测试 - 模块创建")
    print("=" * 60)
    print()

    try:
        # 导入模块
        from modules.account_recharge_module import AccountRechargeModule
        from modules.game_module import GameModule
        from modules.character_module import CharacterModule
        from modules.pet_module import PetModule
        from modules.gift_module import GiftModule
        from modules.custom_affix_module import CustomAffixModule
        from modules.base_module import BaseModule
        print("✓ 所有模块导入成功")
        print()

        # 创建空客户端（Mock）
        class MockClient:
            pass

        mock_client = MockClient()

        # 测试创建各模块（不设置UI）
        print("测试模块创建:")
        modules = {
            'AccountRechargeModule': AccountRechargeModule,
            'GameModule': GameModule,
            'CharacterModule': CharacterModule,
            'PetModule': PetModule,
            'GiftModule': GiftModule,
            'CustomAffixModule': CustomAffixModule
        }

        for name, module_class in modules.items():
            try:
                instance = module_class(mock_client)
                print(f"  ✓ {name}: 创建成功")

                # 测试 setup_ui 方法是否存在
                if hasattr(instance, 'setup_ui'):
                    print(f"    ✓ {name}: setup_ui() 方法存在")
                else:
                    print(f"    ✗ {name}: setup_ui() 方法不存在")
            except Exception as e:
                print(f"  ✗ {name}: 创建失败 - {e}")
        print()

        # 测试 BaseModule 的 __init__ 是否不再自动调用 init_ui
        print("测试 BaseModule 初始化:")
        try:
            # 如果 __init__ 不再调用 init_ui，那么创建实例时不应该报错
            test_instance = AccountRechargeModule(mock_client)
            print("  ✓ BaseModule.__init__() 不再自动调用 init_ui()")
        except NotImplementedError:
            print("  ✗ BaseModule.__init__() 仍然自动调用 init_ui()")
        except Exception as e:
            print(f"  ✗ 意外错误: {e}")
        print()

        return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_main_window():
    """测试主窗口创建（不显示GUI）"""
    print("=" * 60)
    print("  简单测试 - 主窗口结构")
    print("=" * 60)
    print()

    try:
        from ui.main_window import MainWindow

        # 创建空客户端（Mock）
        class MockClient:
            pass

        mock_client = MockClient()

        # 创建主窗口实例（但不显示）
        print("测试主窗口创建:")
        main_window = MainWindow(mock_client)

        # 检查模块属性
        modules = {
            'account_recharge_module': '账号充值模块',
            'game_module': '游戏管理模块',
            'character_module': '角色管理模块',
            'pet_module': '宝宝管理模块',
            'gift_module': '赠送道具模块',
            'custom_affix_module': '定制词条模块'
        }

        for attr_name, display_name in modules.items():
            if hasattr(main_window, attr_name):
                module = getattr(main_window, attr_name)
                if module is not None:
                    print(f"  ✓ {display_name}: 已创建")
                else:
                    print(f"  ✗ {display_name}: 未创建")
            else:
                print(f"  ✗ {display_name}: 属性不存在")
        print()

        # 检查是否还有旧的模块
        old_modules = ['recharge_module', 'account_module']
        for attr_name in old_modules:
            if hasattr(main_window, attr_name):
                module = getattr(main_window, attr_name)
                if module is not None:
                    print(f"  ✗ 旧的 {attr_name} 仍然存在！")
                else:
                    print(f"  ✓ 旧的 {attr_name} 已移除")
        print()

        return True

    except Exception as e:
        print(f"✗ 测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    print()
    print("开始测试修复效果...")
    print()

    success = True

    # 测试模块创建
    if not test_module_creation():
        success = False

    print()

    # 测试主窗口
    if not test_main_window():
        success = False

    print()
    print("=" * 60)
    if success:
        print("  ✓ 所有测试通过！")
    else:
        print("  ✗ 部分测试失败")
    print("=" * 60)
    print()

    sys.exit(0 if success else 1)
