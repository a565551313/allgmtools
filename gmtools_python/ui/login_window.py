"""
GMTools登录界面
使用PyQt6实现
"""

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QApplication,
    QMessageBox,
)
from PyQt6.QtCore import Qt, QTimer, QObject, pyqtSignal, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')

# 导入配置
from config.settings import GM_ACCOUNT, GM_PASSWORD


class DataHandler(QObject):
    """数据处理信号器"""
    show_message = pyqtSignal(str, str, int)  # title, message, message_type (0=info, 1=warning)
    login_success = pyqtSignal()  # 登录成功信号

    def __init__(self, parent=None):
        super().__init__(parent)


class LoginWindow(QWidget):
    """GMTools登录窗口"""

    def __init__(self):
        """初始化登录窗口"""
        super().__init__()

        # Set window to frameless with rounded corners
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Window)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(426, 326)

        self.client = None
        self.main_window = None  # 主窗口引用
        self.auto_retry_count = 0
        self.max_auto_retry = 3

        # Fade in animation
        self.fade_in_animation = QPropertyAnimation(self, b"windowOpacity")
        self.fade_in_animation.setDuration(500)
        self.fade_in_animation.setStartValue(0.0)
        self.fade_in_animation.setEndValue(1.0)
        self.fade_in_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)

        # 创建数据处理信号器
        self.data_handler = DataHandler()
        self.data_handler.show_message.connect(self._show_message_box)
        self.data_handler.login_success.connect(self.open_main_window)

        self.init_ui()

    def init_ui(self):
        """初始化用户界面"""
        # Handle both direct execution and module import
        try:
            from .theme import DiscordTheme
            from .custom_title_bar import CustomTitleBar
            from .icon_input import IconInput
            from .password_input import PasswordInput
            from .animated_button import AnimatedButton
            from .custom_checkbox import CustomCheckbox
        except ImportError:
            # Running as script
            from theme import DiscordTheme
            from custom_title_bar import CustomTitleBar
            from icon_input import IconInput
            from password_input import PasswordInput
            from animated_button import AnimatedButton
            from custom_checkbox import CustomCheckbox

        # Set main background
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {DiscordTheme.BACKGROUND_PRIMARY};
                color: {DiscordTheme.TEXT_NORMAL};
            }}
        """)

        # ========== 主布局 ==========
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Custom title bar
        self.title_bar = CustomTitleBar("GMTools - 登录")
        self.title_bar.minimizeClicked.connect(self.showMinimized)
        self.title_bar.closeClicked.connect(self.close)
        main_layout.addWidget(self.title_bar)

        # Content container with rounded bottom corners
        content_widget = QWidget()
        content_widget.setStyleSheet(f"""
            QWidget {{
                background-color: {DiscordTheme.BACKGROUND_PRIMARY};
                border-bottom-left-radius: 12px;
                border-bottom-right-radius: 12px;
            }}
        """)
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(20)

        # Welcome labels
        welcome_label = QLabel("欢迎回来！")
        welcome_label.setFont(QFont("Microsoft YaHei", 18, QFont.Weight.Bold))
        welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        welcome_label.setStyleSheet(f"color: {DiscordTheme.TEXT_NORMAL};")
        content_layout.addWidget(welcome_label)

        subtitle_label = QLabel("很高兴再次见到您！")
        subtitle_label.setFont(QFont("Microsoft YaHei", 10))
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_label.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        content_layout.addWidget(subtitle_label)

        # Spacer
        content_layout.addSpacing(10)

        # Input fields
        self.account_input = IconInput("👤", "输入账号...")
        self.account_input.setText(GM_ACCOUNT)
        content_layout.addWidget(self.account_input)

        self.password_input = PasswordInput("🔒", "请输入密码")
        self.password_input.setText(GM_PASSWORD)
        content_layout.addWidget(self.password_input)

        # Spacer
        content_layout.addSpacing(5)

        # Checkboxes
        checkbox_layout = QHBoxLayout()
        checkbox_layout.setSpacing(20)
        checkbox_layout.addStretch()

        self.remember_cb = CustomCheckbox("记住密码")
        checkbox_layout.addWidget(self.remember_cb)

        self.auto_login_cb = CustomCheckbox("自动登录")
        checkbox_layout.addWidget(self.auto_login_cb)

        checkbox_layout.addStretch()
        content_layout.addLayout(checkbox_layout)

        # Login button
        self.login_btn = AnimatedButton("登 录", 255, 44)
        self.login_btn.clicked.connect(self.login)
        content_layout.addWidget(self.login_btn)

        # Center the button
        button_container = QHBoxLayout()
        button_container.addStretch()
        button_container.addWidget(self.login_btn)
        button_container.addStretch()
        content_layout.addLayout(button_container)

        # Status label
        self.status_label = QLabel("● 未连接")
        self.status_label.setFont(QFont("Microsoft YaHei", 9))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setFixedHeight(30)
        self.status_label.setStyleSheet(f"""
            QLabel {{
                background-color: {DiscordTheme.ERROR};
                color: {DiscordTheme.TEXT_NORMAL};
                border-radius: 4px;
                padding: 5px;
            }}
        """)
        content_layout.addWidget(self.status_label)

        main_layout.addWidget(content_widget)

    def set_client(self, client):
        """设置网络客户端"""
        self.client = client
        if self.client:
            self.client.on_connect = self.on_connect_success
            self.client.on_disconnect = self.on_disconnect
            # 登录窗口需要on_receive来处理登录消息
            self.client.on_receive = self.on_receive_data
            self.client.on_error = self.on_error

    def showEvent(self, event):
        """窗口显示事件 - 自动连接"""
        super().showEvent(event)
        # Start fade in animation
        self.fade_in_animation.start()
        # 窗口显示后延迟一点再连接，确保UI完全初始化
        QTimer.singleShot(500, self.auto_connect)

    def auto_connect(self):
        """自动连接到服务器"""
        if self.client and not self.client.connected:
            self.connect_to_server()
        # 连接成功后无需额外操作，等待登录即可

    def connect_to_server(self):
        """连接到服务器"""
        if not self.client:
            QMessageBox.warning(self, "提示", "客户端未初始化！")
            return

        self.update_status("连接中...", "info")

        import threading
        thread = threading.Thread(target=self._connect_thread, daemon=True)
        thread.start()

    def _connect_thread(self):
        """连接线程"""
        try:
            if self.client.connect():
                QTimer.singleShot(0, self.on_connect_success)
            else:
                QTimer.singleShot(0, self.on_connect_failed)
        except Exception as e:
            QTimer.singleShot(0, lambda: self.on_error(e))
            QTimer.singleShot(0, self.on_connect_failed)

    def on_connect_success(self):
        """连接成功"""
        # 检查UI对象是否仍然有效
        try:
            if self.login_btn:
                self.login_btn.set_loading(False)
            self.update_status("● 已连接", "success")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def on_connect_failed(self):
        """连接失败"""
        # 检查UI对象是否仍然有效
        try:
            self.auto_retry_count += 1

            # 如果还有重试次数，延迟后自动重试
            if self.auto_retry_count < self.max_auto_retry:
                retry_delay = 2000 * self.auto_retry_count  # 递增延迟：2s, 4s
                self.update_status(f"● 连接失败，{retry_delay//1000}秒后自动重试...", "error")
                QTimer.singleShot(retry_delay, self.auto_connect)
            else:
                # 达到最大重试次数
                if self.login_btn:
                    self.login_btn.set_loading(False)
                self.update_status("● 连接失败，请检查网络设置", "error")
                # QMessageBox需要窗口存在才能显示
                QMessageBox.warning(self, "连接失败", "无法连接到服务器！\n\n已自动重试3次\n\n请检查：\n1. 服务器是否启动\n2. 地址和端口是否正确")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def on_disconnect(self):
        """断开连接"""
        # 检查UI对象是否仍然有效，避免在对象销毁后访问
        try:
            if self.login_btn:
                self.login_btn.set_loading(False)
            self.update_status("● 未连接", "error")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误，这是正常现象
            pass

    def on_error(self, error: Exception):
        """错误处理"""
        print(f"[错误] {str(error)}")

    def _show_message_box(self, title: str, message: str, message_type: int):
        """显示消息框 - 在UI线程中执行"""
        # 使用QTimer.singleShot确保在下一个事件循环中执行，避免阻塞
        if message_type == 0:
            QTimer.singleShot(0, lambda: QMessageBox.information(self, title, message))
        elif message_type == 1:
            QTimer.singleShot(0, lambda: QMessageBox.warning(self, title, message))

    def open_main_window(self):
        """打开主窗口"""
        # 延迟执行，确保消息框先显示
        QTimer.singleShot(500, self._create_and_show_main_window)

    def _create_and_show_main_window(self):
        """创建并显示主窗口"""
        from .main_window import MainWindow

        # 创建主窗口
        self.main_window = MainWindow(self.client)

        # 设置主窗口（这会绑定on_receive回调）
        self.main_window.set_client(self.client)
        self.main_window.set_account(self.account_input.text())

        # 绑定连接状态事件到主窗口（覆盖登录窗口的回调）
        self.client.on_connect = lambda: self.main_window.update_connection_status(True)
        self.client.on_disconnect = lambda: self.main_window.update_connection_status(False)

        # 立即更新连接状态（可能已经连接了）
        self.main_window.update_connection_status(self.client.connected)

        # 隐藏登录窗口
        self.hide()

        # 显示主窗口
        self.main_window.show()

        # 连接登出信号
        self.main_window.logout_signal.connect(self.on_logout)

    def on_logout(self):
        """处理登出"""
        # 重新显示登录窗口
        self.show()
        self.account_input.setText("")
        self.password_input.setText("")

    def on_receive_data(self, data: dict):
        """接收数据"""
        seq_no = data.get("seq_no")
        content = data.get("content", "")
        raw_data = data.get("raw_data", "")

        print(f"[UI] 收到数据: {raw_data[:100]}...")
        print(f"[UI] 序号: {seq_no}, 内容: {content}")

        # 根据序号处理响应
        if seq_no is not None:
            # 序号=7：登录成功
            if seq_no == 7:
                # 清理内容前缀（如#Y/）
                clean_content = content.replace("#Y/", "").replace("#Y", "")
                print(f"[UI] 准备弹出登录成功信息框")
                # 使用信号在UI线程中显示信息框
                self.data_handler.show_message.emit(
                    "登录成功", f"登录成功！\n\n{clean_content}", 0
                )
                # 发送登录成功信号，打开主窗口
                self.data_handler.login_success.emit()

            # 序号=8：功能界面数据刷新
            elif seq_no == 8:
                print(f"[UI] 收到功能界面刷新数据: {content[:100]}...")

            # 序号=10：角色信息
            elif seq_no == 10:
                print(f"[UI] 收到角色信息数据: {content[:100]}...")

            # 序号=11：召唤兽信息
            elif seq_no == 11:
                print(f"[UI] 收到召唤兽信息数据: {content[:100]}...")

            # 序号=12：道具信息
            elif seq_no == 12:
                print(f"[UI] 收到道具信息数据: {content[:100]}...")

            # 序号=13：账号信息
            elif seq_no == 13:
                print(f"[UI] 收到账号信息数据: {content[:100]}...")
                # 可以在此处保存账号信息

            # 序号=14：坐骑信息
            elif seq_no == 14:
                print(f"[UI] 收到坐骑信息数据: {content[:100]}...")

            # 序号=999：登录失败（任何错误）
            elif seq_no == 999:
                print(f"[UI] 准备弹出登录失败信息框")
                # 使用信号在UI线程中显示信息框
                self.data_handler.show_message.emit(
                    "登录失败", content, 1
                )

    def login(self):
        """执行登录"""
        if not self.client:
            QMessageBox.warning(self, "提示", "客户端未初始化！")
            return

        if not self.client.connected:
            QMessageBox.warning(self, "提示", "请先连接服务器！")
            return

        account = self.account_input.text().strip()
        password = self.password_input.text().strip()

        if not account or not password:
            QMessageBox.warning(self, "提示", "请输入账号和密码！")
            return

        self.login_btn.set_loading(True)
        self.update_status("正在登录...", "info")

        try:
            if self.client.send_login(account, password):
                QTimer.singleShot(2000, self.reset_login_button)
            else:
                self.reset_login_button()
                QMessageBox.warning(self, "提示", "发送登录请求失败！")
        except Exception as e:
            self.reset_login_button()
            QMessageBox.critical(self, "错误", f"登录失败：{str(e)}")

    def reset_login_button(self):
        """重置登录按钮"""
        try:
            if self.login_btn:
                self.login_btn.set_loading(False)
            if hasattr(self, 'client') and self.client and self.client.connected:
                self.update_status("● 已连接", "success")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def update_status(self, text: str, status_type: str = "info"):
        """更新状态显示"""
        try:
            # Handle both direct execution and module import
            try:
                from .theme import DiscordTheme
            except ImportError:
                from theme import DiscordTheme

            if not self.status_label:
                return

            styles = {
                "success": f"background-color: {DiscordTheme.SUCCESS}; color: {DiscordTheme.TEXT_NORMAL};",
                "error": f"background-color: {DiscordTheme.ERROR}; color: {DiscordTheme.TEXT_NORMAL};",
                "info": f"background-color: {DiscordTheme.ACCENT}; color: {DiscordTheme.TEXT_NORMAL};",
            }

            self.status_label.setText(text)
            self.status_label.setStyleSheet(f"""
                QLabel {{
                    {styles.get(status_type, styles['info'])}
                    border-radius: 4px;
                    padding: 5px;
                }}
            """)
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def closeEvent(self, event):
        """窗口关闭事件"""
        if self.client:
            try:
                # 通知客户端正在关闭，避免在析构时调用UI回调
                self.client._is_closing = True
                self.client.disconnect()
            except:
                pass
        event.accept()


def main():
    """主函数 - 测试用"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = LoginWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()