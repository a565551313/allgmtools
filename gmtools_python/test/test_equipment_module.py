#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定制装备模块单元测试
测试 equipment_module.py 的所有功能
"""

import unittest
from unittest.mock import Mock, MagicMock
import sys
import os

# 添加模块路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication
from modules.equipment_module import EquipmentModule


class TestEquipmentModule(unittest.TestCase):
    """定制装备模块测试类"""

    @classmethod
    def setUpClass(cls):
        """测试类初始化 - 必需用于 QWidget 测试"""
        cls.app = QApplication([])

    def setUp(self):
        """每个测试方法执行前调用"""
        # 创建模拟客户端
        self.mock_client = Mock()
        self.mock_client.send = Mock(return_value=True)

        # 创建设备模块实例
        self.module = EquipmentModule(client=self.mock_client)
        self.module.setup_ui()  # 初始化 UI

    def test_module_initialization(self):
        """测试模块初始化"""
        self.assertIsNotNone(self.module)
        self.assertEqual(self.module.client, self.mock_client)
        self.assertEqual(len(self.module.equipment_types), 6)
        self.assertEqual(len(self.module.equipment_fields), 19)
        self.assertEqual(len(self.module.ornament_parts), 4)
        self.assertEqual(len(self.module.pet_equip_types), 3)

    def test_validate_character_id_valid(self):
        """测试有效角色ID验证"""
        self.module.character_id_input.setText("12345")
        result = self.module.validate_character_id()
        self.assertTrue(result)

    def test_validate_character_id_empty(self):
        """测试空角色ID验证"""
        self.module.character_id_input.setText("")
        result = self.module.validate_character_id()
        self.assertFalse(result)

    def test_validate_character_id_non_numeric(self):
        """测试非数字角色ID验证"""
        self.module.character_id_input.setText("abc123")
        result = self.module.validate_character_id()
        self.assertFalse(result)

    def test_send_equipment_success(self):
        """测试发送装备定制成功"""
        # 设置有效的装备数据
        self.module.character_id_input.setText("12345")
        self.module.equipment_inputs["等级"].setText("150")
        self.module.equipment_type_combo.setCurrentText("武器")
        self.module.equipment_inputs["伤害"].setText("800")

        # 执行发送装备
        self.module.send_equipment()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 4)
        self.assertIn("12345", content)
        self.assertIn("武器", content)
        self.assertIn("150", content)

    def test_send_equipment_missing_level(self):
        """测试发送装备 - 缺少等级"""
        self.module.character_id_input.setText("12345")
        self.module.equipment_inputs["等级"].setText("")  # 留空
        self.module.equipment_type_combo.setCurrentText("武器")

        # 执行发送装备 - 应该显示错误
        self.module.send_equipment()

        # 验证没有调用客户端发送
        self.assertFalse(self.mock_client.send.called)

    def test_send_equipment_missing_type(self):
        """测试发送装备 - 缺少类型"""
        self.module.character_id_input.setText("12345")
        self.module.equipment_inputs["等级"].setText("150")
        self.module.equipment_type_combo.setCurrentText("")  # 留空

        # 执行发送装备 - 应该显示错误
        self.module.send_equipment()

        # 验证没有调用客户端发送
        self.assertFalse(self.mock_client.send.called)

    def test_send_ornament_success(self):
        """测试发送灵饰定制成功"""
        # 设置有效的灵饰数据
        self.module.character_id_input.setText("12345")
        self.module.ornament_inputs["等级"].setText("120")
        self.module.ornament_part_combo.setCurrentText("戒指")
        self.module.ornament_inputs["属性"].setText("100")

        # 执行发送灵饰
        self.module.send_ornament()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 5)
        self.assertIn("12345", content)
        self.assertIn("戒指", content)
        self.assertIn("120", content)

    def test_send_pet_equipment_success(self):
        """测试发送宝宝装备定制成功"""
        # 设置有效的宝宝装备数据
        self.module.character_id_input.setText("12345")
        self.module.pet_equip_inputs["等级"].setText("100")
        self.module.pet_equip_type_combo.setCurrentText("护腕")
        self.module.pet_equip_inputs["属性"].setText("50")
        self.module.sub_attr1_combo.setCurrentText("伤害")
        self.module.sub_attr2_combo.setCurrentText("灵力")

        # 执行发送宝宝装备
        self.module.send_pet_equipment()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 8)
        self.assertIn("12345", content)
        self.assertIn("护腕", content)
        self.assertIn("100", content)

    def test_send_affix_success(self):
        """测试发送词条定制成功"""
        # 设置有效的词条数据
        self.module.character_id_input.setText("12345")
        self.module.affix_equip_type_combo.setCurrentText("武器")
        self.module.affix_inputs["境界"].setText("传说")
        self.module.affix_inputs["词条1"].setText("伤害")
        self.module.affix_inputs["数值1"].setText("100")
        self.module.mythic_affix_input.setText("神话词条测试")

        # 执行发送词条
        self.module.send_affix()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 10)
        self.assertIn("12345", content)
        self.assertIn("武器", content)
        self.assertIn("传说", content)

    def test_get_equipment(self):
        """测试获取装备信息"""
        self.module.character_id_input.setText("12345")
        self.module.get_equipment()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 4)
        self.assertIn("12345", content)

    def test_get_ornament(self):
        """测试获取灵饰信息"""
        self.module.character_id_input.setText("12345")
        self.module.get_ornament()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 5)
        self.assertIn("12345", content)

    def test_get_pet_equipment(self):
        """测试获取宝宝装备信息"""
        self.module.character_id_input.setText("12345")
        self.module.get_pet_equipment()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 8)
        self.assertIn("12345", content)

    def test_get_affix(self):
        """测试获取词条信息"""
        self.module.character_id_input.setText("12345")
        self.module.get_affix()

        # 验证客户端发送方法被调用
        self.assertTrue(self.mock_client.send.called)

        # 验证发送的数据
        call_args = self.mock_client.send.call_args
        seq_no = call_args[0][0]
        content = call_args[0][1]

        self.assertEqual(seq_no, 10)
        self.assertIn("12345", content)

    def test_ornament_attr_map(self):
        """测试灵饰属性映射"""
        # 验证戒指的属性
        self.assertIn("戒指", self.module.ornament_attr_map)
        self.assertIn("主属", self.module.ornament_attr_map["戒指"])
        self.assertIn("附加", self.module.ornament_attr_map["戒指"])
        self.assertIn("伤害", self.module.ornament_attr_map["戒指"]["主属"])
        self.assertIn("固定伤害", self.module.ornament_attr_map["戒指"]["附加"])

        # 验证手镯的属性
        self.assertIn("手镯", self.module.ornament_attr_map)
        self.assertIn("封印命中等级", self.module.ornament_attr_map["手镯"]["主属"])

        # 验证佩饰的属性
        self.assertIn("佩饰", self.module.ornament_attr_map)
        self.assertIn("速度", self.module.ornament_attr_map["佩饰"]["主属"])

        # 验证耳饰的属性
        self.assertIn("耳饰", self.module.ornament_attr_map)
        self.assertIn("法术伤害", self.module.ornament_attr_map["耳饰"]["主属"])

    def test_equipment_types(self):
        """测试装备类型列表"""
        expected_types = ["武器", "衣服", "头盔", "项链", "腰带", "鞋子"]
        self.assertEqual(self.module.equipment_types, expected_types)

    def test_ornament_parts(self):
        """测试灵饰部位列表"""
        expected_parts = ["戒指", "手镯", "佩饰", "耳饰"]
        self.assertEqual(self.module.ornament_parts, expected_parts)

    def test_pet_equip_types(self):
        """测试宝宝装备类型列表"""
        expected_types = ["护腕", "项圈", "铠甲"]
        self.assertEqual(self.module.pet_equip_types, expected_types)

    def test_ui_creation(self):
        """测试UI创建"""
        # 验证UI组件创建
        self.assertIsNotNone(self.module.tab_widget)
        self.assertIsNotNone(self.module.character_id_input)
        self.assertIsNotNone(self.module.equipment_tab)
        self.assertIsNotNone(self.module.ornament_tab)
        self.assertIsNotNone(self.module.pet_equip_tab)
        self.assertIsNotNone(self.module.affix_tab)

        # 验证标签页数量
        self.assertEqual(self.module.tab_widget.count(), 4)

        # 验证输入框创建
        self.assertIsNotNone(self.module.equipment_inputs)
        self.assertIsNotNone(self.module.ornament_inputs)
        self.assertIsNotNone(self.module.pet_equip_inputs)
        self.assertIsNotNone(self.module.affix_inputs)

    def tearDown(self):
        """每个测试方法执行后调用"""
        # 清理资源
        pass

    @classmethod
    def tearDownClass(cls):
        """测试类清理 - 关闭 QApplication"""
        cls.app.quit()


if __name__ == '__main__':
    # 运行测试
    unittest.main(verbosity=2)
