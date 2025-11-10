#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
账号充值组合模块
整合账号操作和充值操作功能
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QGridLayout, QGroupBox, QTabWidget, QTextEdit, QComboBox
)
from PyQt6.QtCore import Qt
from .base_module import BaseModule


class AccountRechargeModule(BaseModule):
    """账号充值组合模块"""

    def __init__(self, client=None):
        super().__init__(client)
        self.main_window = None  # 主窗口引用

    def set_main_window(self, main_window):
        """设置主窗口引用"""
        self.main_window = main_window

    def get_character_id(self) -> str:
        """从主窗口获取玩家ID"""
        if self.main_window and hasattr(self.main_window, 'get_player_id'):
            return self.main_window.get_player_id()
        else:
            return ""

    def validate_character_id(self) -> bool:
        """验证角色ID"""
        if self.main_window and hasattr(self.main_window, 'validate_player_id'):
            return self.main_window.validate_player_id()
        else:
            return False

    def init_ui(self):
        """初始化界面"""
        # 主布局
        main_layout = QVBoxLayout()
        self.setLayout(main_layout)

        # 创建选项卡控件
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)

        # 创建充值选项卡
        self.create_recharge_tab()

        # 创建账号选项卡
        self.create_account_tab()

    def create_recharge_tab(self):
        """创建充值操作选项卡"""
        recharge_widget = QWidget()
        recharge_layout = QVBoxLayout(recharge_widget)

        # 充值金额输入
        amount_layout = QHBoxLayout()
        recharge_layout.addLayout(amount_layout)
        self.amount_label = QLabel("充值金额:")
        amount_layout.addWidget(self.amount_label)
        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("请输入充值金额")
        amount_layout.addWidget(self.amount_input)

        # GM等级选择（用于充值GM等级）
        self.gm_level_label = QLabel("GM等级:")
        amount_layout.addWidget(self.gm_level_label)
        self.gm_level_combo = QComboBox()
        self.gm_level_combo.setMinimumWidth(100)
        self.gm_level_combo.setPlaceholderText("选择GM等级")
        for i in range(8):
            self.gm_level_combo.addItem(f"GM{i}")
        amount_layout.addWidget(self.gm_level_combo)
        amount_layout.addStretch()

        # 充值操作按钮组
        recharge_group = QGroupBox("充值操作")
        recharge_layout.addWidget(recharge_group)
        recharge_btn_layout = QGridLayout(recharge_group)

        # 充值按钮列表
        self.recharge_buttons = [
            ("充值仙玉", self.on_recharge_xy),
            ("充值点卡", self.on_recharge_dk),
            ("充值银子", self.on_recharge_yz),
            ("充值储备", self.on_recharge_cc),
            ("充值经验", self.on_recharge_jy),
            ("充值累充", self.on_recharge_lc),
            ("充值帮贡", self.on_recharge_bg),
            ("充值门贡", self.on_recharge_mg),
            ("打造熟练", self.on_recharge_dz),
            ("裁缝熟练", self.on_recharge_cf),
            ("炼金熟练", self.on_recharge_lj),
            ("淬灵熟练", self.on_recharge_cl),
            ("活跃积分", self.on_recharge_hy),
            ("比武积分", self.on_recharge_bi),
            ("充值GM等级", self.on_recharge_gm_level),
            ("充值GM币", self.on_recharge_gm_coin),
            ("充值记录", self.on_recharge_record),
        ]

        # 创建按钮 (4列布局)
        for idx, (text, callback) in enumerate(self.recharge_buttons):
            row = idx // 4
            col = idx % 4
            button = QPushButton(text)
            button.clicked.connect(callback)
            recharge_btn_layout.addWidget(button, row, col)

        # 八卦设置按钮组
        bagua_group = QGroupBox("八卦设置")
        recharge_layout.addWidget(bagua_group)
        bagua_layout = QHBoxLayout(bagua_group)

        # 8个卦象按钮
        self.bagua_buttons = [
            ("乾", self.on_bagua_qian),
            ("巽", self.on_bagua_xun),
            ("坎", self.on_bagua_kan),
            ("艮", self.on_bagua_gen),
            ("坤", self.on_bagua_kun),
            ("震", self.on_bagua_zhen),
            ("离", self.on_bagua_li),
            ("兑", self.on_bagua_dui)
        ]

        for text, callback in self.bagua_buttons:
            button = QPushButton(text)
            button.setFixedWidth(50)
            button.clicked.connect(callback)
            bagua_layout.addWidget(button)

        bagua_layout.addStretch()

        # 消息显示区域
        self.recharge_message_label = QLabel("充值操作准备就绪")
        self.recharge_message_label.setStyleSheet("color: blue;")
        recharge_layout.addWidget(self.recharge_message_label)

        # 添加到选项卡
        self.tab_widget.addTab(recharge_widget, "充值操作")

    def create_account_tab(self):
        """创建账号操作选项卡"""
        account_widget = QWidget()
        account_layout = QVBoxLayout(account_widget)

        # 账号信息输入 (用于封禁/解封等)
        account_name_layout = QHBoxLayout()
        account_layout.addLayout(account_name_layout)
        self.account_name_label = QLabel("账号:")
        account_name_layout.addWidget(self.account_name_label)
        self.account_name_input = QLineEdit()
        self.account_name_input.setPlaceholderText("请输入要操作的账号")
        account_name_layout.addWidget(self.account_name_input)

        # 密码修改输入
        pwd_layout = QHBoxLayout()
        account_layout.addLayout(pwd_layout)
        self.pwd_label = QLabel("新密码:")
        pwd_layout.addWidget(self.pwd_label)
        self.pwd_input = QLineEdit()
        self.pwd_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.pwd_input.setPlaceholderText("请输入新密码")
        pwd_layout.addWidget(self.pwd_input)

        # 坐骑/称谓输入
        mount_layout = QHBoxLayout()
        account_layout.addLayout(mount_layout)
        self.mount_label = QLabel("称谓:")
        mount_layout.addWidget(self.mount_label)
        self.mount_input = QLineEdit()
        self.mount_input.setPlaceholderText("请输入称谓名称")
        mount_layout.addWidget(self.mount_input)

        # 账号操作按钮组
        account_group = QGroupBox("账号操作")
        account_layout.addWidget(account_group)
        account_btn_layout = QGridLayout(account_group)

        # 账号操作按钮列表
        self.account_buttons = [
            ("玩家信息", self.on_player_info),
            ("踢出战斗", self.on_kick_battle),
            ("强制下线", self.on_force_offline),
            ("封禁账号", self.on_ban_account),
            ("解封账号", self.on_unban_account),
            ("封禁IP", self.on_ban_ip),
            ("解封IP", self.on_unban_ip),
            ("开通管理", self.on_open_admin),
            ("关闭管理", self.on_close_admin),
        ]

        # 创建按钮 (3列布局)
        for idx, (text, callback) in enumerate(self.account_buttons):
            row = idx // 3
            col = idx % 3
            button = QPushButton(text)
            button.clicked.connect(callback)
            account_btn_layout.addWidget(button, row, col)

        # 其他操作按钮组
        other_group = QGroupBox("其他操作")
        account_layout.addWidget(other_group)
        other_btn_layout = QGridLayout(other_group)

        button1 = QPushButton("修改密码")
        button1.clicked.connect(self.on_change_password)
        other_btn_layout.addWidget(button1, 0, 0)

        button2 = QPushButton("给予称谓")
        button2.clicked.connect(self.on_give_title)
        other_btn_layout.addWidget(button2, 0, 1)

        # 消息显示区域
        self.account_message_label = QLabel("账号操作准备就绪")
        self.account_message_label.setStyleSheet("color: blue;")
        account_layout.addWidget(self.account_message_label)

        # 添加到选项卡
        self.tab_widget.addTab(account_widget, "账号操作")

    # ========== 充值操作处理方法 ==========

    def on_recharge_xy(self):
        """充值仙玉"""
        self._send_recharge("充值仙玉")

    def on_recharge_dk(self):
        """充值点卡"""
        self._send_recharge("充值点卡")

    def on_recharge_yz(self):
        """充值银子"""
        self._send_recharge("充值银子")

    def on_recharge_cc(self):
        """充值储备"""
        self._send_recharge("充值储备")

    def on_recharge_jy(self):
        """充值经验"""
        self._send_recharge("充值经验")

    def on_recharge_lc(self):
        """充值累充"""
        self._send_recharge("充值累充")

    def on_recharge_bg(self):
        """充值帮贡"""
        self._send_recharge("充值帮贡")

    def on_recharge_mg(self):
        """充值门贡"""
        self._send_recharge("充值门贡")

    def on_recharge_dz(self):
        """打造熟练"""
        self._send_recharge("打造熟练")

    def on_recharge_cf(self):
        """裁缝熟练"""
        self._send_recharge("裁缝熟练")

    def on_recharge_lj(self):
        """炼金熟练"""
        self._send_recharge("炼金熟练")

    def on_recharge_cl(self):
        """淬灵熟练"""
        self._send_recharge("淬灵熟练")

    def on_recharge_hy(self):
        """活跃积分"""
        self._send_recharge("活跃积分")

    def on_recharge_bi(self):
        """比武积分"""
        self._send_recharge("比武积分")

    def on_recharge_gm_level(self):
        """充值GM等级"""
        account_id = self.get_character_id()
        amount = self.amount_input.text().strip()
        gm_level = self.gm_level_combo.currentText()

        if not account_id:
            self.show_error_message("请输入角色ID")
            return

        if not amount:
            self.show_error_message("请输入充值金额")
            return

        if not gm_level:
            self.show_error_message("请选择GM等级")
            return

        # 验证GM等级格式
        if not gm_level.startswith("GM"):
            self.show_error_message("GM等级格式错误")
            return

        # 验证GM等级不超过7
        try:
            level_num = int(gm_level[2:])
            if level_num > 7:
                self.show_error_message("GM等级不能超过7")
                return
        except ValueError:
            self.show_error_message("GM等级格式错误")
            return

        # 发送充值GM等级命令 (序号=2)
        success = self.send_command(2, "充值GM等级", {
            "玩家id": account_id,
            "数额": amount,
            "GM等级": gm_level
        })

        if success:
            self.recharge_message_label.setText(f"正在执行: 充值GM等级")
        else:
            self.show_error_message("发送命令失败")

    def on_recharge_gm_coin(self):
        """充值GM币"""
        self._send_recharge("充值GM币")

    def on_recharge_record(self):
        """充值记录"""
        account_id = self.get_character_id()

        if not account_id:
            self.show_error_message("请输入角色ID")
            return

        # 发送充值命令 (序号=2)
        success = self.send_command(2, "充值记录", {
            "玩家id": account_id,
            "数额": ""  # 充值记录不需要金额
        })

        if success:
            self.recharge_message_label.setText(f"正在执行: 充值记录")
        else:
            self.show_error_message("发送命令失败")

    # ========== 八卦设置处理方法 ==========

    def on_bagua_qian(self):
        """设置乾卦"""
        self._send_bagua("乾")

    def on_bagua_xun(self):
        """设置巽卦"""
        self._send_bagua("巽")

    def on_bagua_kan(self):
        """设置坎卦"""
        self._send_bagua("坎")

    def on_bagua_gen(self):
        """设置艮卦"""
        self._send_bagua("艮")

    def on_bagua_kun(self):
        """设置坤卦"""
        self._send_bagua("坤")

    def on_bagua_zhen(self):
        """设置震卦"""
        self._send_bagua("震")

    def on_bagua_li(self):
        """设置离卦"""
        self._send_bagua("离")

    def on_bagua_dui(self):
        """设置兑卦"""
        self._send_bagua("兑")

    def _send_bagua(self, bagua_name: str):
        """发送八卦设置"""
        # 发送八卦设置命令 (序号=2)
        success = self.send_command(2, "八卦设置", {
            "数额": bagua_name
        })

        if success:
            self.recharge_message_label.setText(f"已设置八卦: {bagua_name}")
        else:
            self.show_error_message("发送八卦设置失败")

    def _send_recharge(self, command: str):
        """
        发送充值命令

        Args:
            command: 充值类型
        """
        account_id = self.get_character_id()
        amount = self.amount_input.text().strip()

        if not account_id:
            self.show_error_message("请输入角色ID")
            return

        if not amount:
            self.show_error_message("请输入充值金额")
            return

        # 发送充值命令 (序号=2)
        success = self.send_command(2, command, {
            "玩家id": account_id,
            "数额": amount
        })

        if success:
            self.recharge_message_label.setText(f"正在执行: {command}")
        else:
            self.show_error_message("发送命令失败")

    # ========== 账号操作处理方法 ==========

    def on_player_info(self):
        """获取玩家信息"""
        self._send_account_cmd("玩家信息", "角色ID")

    def on_kick_battle(self):
        """踢出战斗"""
        self._send_account_cmd("踢出战斗", "角色ID")

    def on_force_offline(self):
        """强制下线"""
        self._send_account_cmd("强制下线", "角色ID")

    def on_ban_account(self):
        """封禁账号"""
        self._send_account_cmd("封禁账号", "账号")

    def on_unban_account(self):
        """解封账号"""
        self._send_account_cmd("解封账号", "账号")

    def on_ban_ip(self):
        """封禁IP"""
        self._send_account_cmd("封禁IP", "账号")

    def on_unban_ip(self):
        """解封IP"""
        self._send_account_cmd("解封IP", "账号")

    def on_open_admin(self):
        """开通管理"""
        self._send_account_cmd("开通管理", "账号")

    def on_close_admin(self):
        """关闭管理"""
        self._send_account_cmd("关闭管理", "账号")

    def on_change_password(self):
        """修改密码"""
        account = self.account_name_input.text().strip()
        password = self.pwd_input.text().strip()

        if not account:
            self.show_message("请输入账号", "error")
            return

        if not password:
            self.show_message("请输入新密码", "error")
            return

        success = self.send_command(3, "修改密码", {
            "账号": account,
            "密码": password
        })

        if success:
            self.show_message("已发送修改密码命令", "info")
            self.account_message_label.setText(f"正在执行: 修改密码")
        else:
            self.show_message("发送命令失败", "error")

    def on_give_title(self):
        """给予称谓"""
        account_id = self.get_character_id()
        title = self.mount_input.text().strip()

        if not account_id:
            self.show_message("请输入角色ID", "error")
            return

        if not title:
            self.show_message("请输入称谓名称", "error")
            return

        success = self.send_command(3, "给予称谓", {
            "玩家id": account_id,
            "坐骑名称": title
        })

        if success:
            self.show_message("已发送给予称谓命令", "info")
            self.account_message_label.setText(f"正在执行: 给予称谓")
        else:
            self.show_message("发送命令失败", "error")

    def _send_account_cmd(self, command: str, id_type: str):
        """
        发送账号操作命令

        Args:
            command: 操作类型
            id_type: ID类型 ("角色ID" 或 "账号")
        """
        if id_type == "角色ID":
            value = self.get_character_id()
        else:
            value = self.account_name_input.text().strip()

        if not value:
            self.show_message(f"请输入{id_type}", "error")
            return

        # 根据命令类型选择使用哪个ID
        data_key = "玩家id" if id_type == "角色ID" else "账号"
        data = {data_key: value}

        # 发送命令 (序号=3)
        success = self.send_command(3, command, data)

        if success:
            self.show_message(f"已发送 {command} 命令", "info")
            self.account_message_label.setText(f"正在执行: {command}")
        else:
            self.show_message("发送命令失败", "error")

    def set_client(self, client):
        """设置网络客户端"""
        super().set_client(client)
        # 移除on_receive设置，由MainWindow统一处理

