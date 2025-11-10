"""
GMTools登录界面
使用PyQt6实现
"""

from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QFrame,
    QApplication,
    QMessageBox,
    QGroupBox,
)
from PyQt6.QtCore import Qt, QTimer, QObject, pyqtSignal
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

        # 创建数据处理信号器
        self.data_handler = DataHandler()
        self.data_handler.show_message.connect(self._show_message_box)
        self.data_handler.login_success.connect(self.open_main_window)

        self.init_ui()

    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口属性
        self.setWindowTitle("梦江南超级GM工具")
        self.setFixedSize(450, 380)  # 减少高度，因为删除了服务器信息组

        # 设置窗口背景色
        self.setStyleSheet("""
            QWidget {
                background-color: #F5F6FA;
            }
        """)

        # ========== 主布局 ==========
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(15)

        # ========== 标题 ==========
        title_label = QLabel("GMTools 登录")
        title_label.setFont(QFont("Microsoft YaHei", 14, QFont.Weight.Bold))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setFixedHeight(50)
        title_label.setStyleSheet("""
            QLabel {
                color: #2C3E50;
                background-color: white;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        main_layout.addWidget(title_label)

        # ========== 登录信息组 ==========
        login_group = QGroupBox("登录信息")
        login_group.setFont(QFont("Microsoft YaHei", 9, QFont.Weight.Bold))
        login_group.setStyleSheet("""
            QGroupBox {
                border: 2px solid #D5DBDB;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 15px;
                background-color: white;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 15px;
                padding: 0 5px;
                color: #34495E;
            }
        """)
        
        login_layout = QVBoxLayout(login_group)
        login_layout.setContentsMargins(15, 15, 15, 15)
        login_layout.setSpacing(10)

        # 账号行
        username_layout = QHBoxLayout()
        username_layout.setSpacing(10)

        username_label = QLabel("账号:")
        username_label.setFont(QFont("Microsoft YaHei", 9))
        username_label.setFixedWidth(80)

        self.account_input = QLineEdit(GM_ACCOUNT)
        self.account_input.setPlaceholderText("请输入账号")
        self.account_input.setFont(QFont("Microsoft YaHei", 9))
        self.account_input.setFixedHeight(32)
        self.account_input.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #BDC3C7;
                border-radius: 4px;
                padding: 5px 10px;
                color: #2C3E50;
            }
            QLineEdit:focus {
                border: 2px solid #3498DB;
            }
        """)

        username_layout.addWidget(username_label)
        username_layout.addWidget(self.account_input)
        login_layout.addLayout(username_layout)

        # 密码行
        password_layout = QHBoxLayout()
        password_layout.setSpacing(10)

        password_label = QLabel("密码:")
        password_label.setFont(QFont("Microsoft YaHei", 9))
        password_label.setFixedWidth(80)

        self.password_edit = QLineEdit(GM_PASSWORD)
        self.password_edit.setPlaceholderText("请输入密码")
        self.password_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_edit.setFont(QFont("Microsoft YaHei", 9))
        self.password_edit.setFixedHeight(32)
        self.password_edit.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #BDC3C7;
                border-radius: 4px;
                padding: 5px 10px;
                color: #2C3E50;
            }
            QLineEdit:focus {
                border: 2px solid #3498DB;
            }
        """)
        self.password_edit.returnPressed.connect(self.login)

        password_layout.addWidget(password_label)
        password_layout.addWidget(self.password_edit)
        login_layout.addLayout(password_layout)
        
        main_layout.addWidget(login_group)

        # ========== 状态显示 ==========
        self.status_label = QLabel("● 未连接")
        self.status_label.setFont(QFont("Microsoft YaHei", 9))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setFixedHeight(35)
        self.status_label.setStyleSheet("""
            QLabel {
                background-color: #FADBD8;
                color: #C0392B;
                border-radius: 4px;
                padding: 8px;
            }
        """)
        main_layout.addWidget(self.status_label)

        # ========== 按钮区域 ==========
        button_layout = QHBoxLayout()
        button_layout.setSpacing(15)

        self.connect_btn = QPushButton("连接服务器")
        self.connect_btn.setFont(QFont("Microsoft YaHei", 10, QFont.Weight.Bold))
        self.connect_btn.setFixedHeight(45)
        self.connect_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.connect_btn.setStyleSheet("""
            QPushButton {
                background-color: #3498DB;
                color: white;
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #2980B9;
            }
            QPushButton:pressed {
                background-color: #21618C;
            }
            QPushButton:disabled {
                background-color: #BDC3C7;
                color: #7F8C8D;
            }
        """)
        self.connect_btn.clicked.connect(self.connect_to_server)
        button_layout.addWidget(self.connect_btn)

        self.login_btn = QPushButton("登录系统")
        self.login_btn.setFont(QFont("Microsoft YaHei", 10, QFont.Weight.Bold))
        self.login_btn.setFixedHeight(45)
        self.login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_btn.setEnabled(False)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #27AE60;
                color: white;
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
            QPushButton:pressed {
                background-color: #1E8449;
            }
            QPushButton:disabled {
                background-color: #BDC3C7;
                color: #7F8C8D;
            }
        """)
        self.login_btn.clicked.connect(self.login)
        button_layout.addWidget(self.login_btn)

        main_layout.addLayout(button_layout)

        # ========== 版权信息 ==========
        copyright_label = QLabel("© 2025 GMTools All Rights Reserved.")
        copyright_label.setFont(QFont("Microsoft YaHei", 8))
        copyright_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        copyright_label.setStyleSheet("color: #95A5A6; background-color: transparent;")
        main_layout.addWidget(copyright_label)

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

        self.connect_btn.setEnabled(False)
        self.connect_btn.setText("连接中...")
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
            if self.connect_btn:
                self.connect_btn.setText("已连接")
            if self.login_btn:
                self.login_btn.setEnabled(True)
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
                # 达到最大重试次数，允许手动重试
                if self.connect_btn:
                    self.connect_btn.setEnabled(True)
                    self.connect_btn.setText("连接服务器")
                if self.login_btn:
                    self.login_btn.setEnabled(False)
                self.update_status("● 连接失败，请手动重试", "error")
                # QMessageBox需要窗口存在才能显示
                QMessageBox.warning(self, "连接失败", "无法连接到服务器！\n\n已自动重试3次\n\n请检查：\n1. 服务器是否启动\n2. 地址和端口是否正确\n\n然后点击'连接服务器'按钮手动重试")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def on_disconnect(self):
        """断开连接"""
        # 检查UI对象是否仍然有效，避免在对象销毁后访问
        try:
            if self.connect_btn:
                self.connect_btn.setEnabled(True)
                self.connect_btn.setText("连接服务器")
            if self.login_btn:
                self.login_btn.setEnabled(False)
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
        self.password_edit.setText("")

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
        password = self.password_edit.text().strip()

        if not account or not password:
            QMessageBox.warning(self, "提示", "请输入账号和密码！")
            return

        self.login_btn.setEnabled(False)
        self.login_btn.setText("登录中...")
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
                self.login_btn.setEnabled(True)
                self.login_btn.setText("登录系统")
            if hasattr(self, 'client') and self.client and self.client.connected:
                self.update_status("● 已连接", "success")
        except RuntimeError as e:
            # 忽略"已删除的C++对象"错误
            pass

    def update_status(self, text: str, status_type: str = "info"):
        """更新状态显示"""
        # 检查UI对象是否仍然有效
        try:
            if not self.status_label:
                return

            styles = {
                "success": "background-color: #D5F4E6; color: #27AE60;",
                "error": "background-color: #FADBD8; color: #C0392B;",
                "info": "background-color: #FCF3CF; color: #F39C12;",
            }

            self.status_label.setText(text)
            self.status_label.setStyleSheet(f"""
                QLabel {{
                    {styles.get(status_type, styles['info'])}
                    border-radius: 4px;
                    padding: 8px;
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