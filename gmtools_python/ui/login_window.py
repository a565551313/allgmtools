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
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')


class LoginWindow(QWidget):
    """GMTools登录窗口"""

    def __init__(self):
        """初始化登录窗口"""
        super().__init__()
        self.client = None
        self.init_ui()

    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口属性
        self.setWindowTitle("梦江南超级GM工具")
        self.setFixedSize(450, 500)
        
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

        # ========== 服务器信息组 ==========
        server_group = QGroupBox("服务器信息")
        server_group.setFont(QFont("Microsoft YaHei", 9, QFont.Weight.Bold))
        server_group.setStyleSheet("""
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
        
        server_layout = QVBoxLayout(server_group)
        server_layout.setContentsMargins(15, 15, 15, 15)
        server_layout.setSpacing(10)

        # 服务器地址行
        host_layout = QHBoxLayout()
        host_layout.setSpacing(10)
        
        host_label = QLabel("服务器地址:")
        host_label.setFont(QFont("Microsoft YaHei", 9))
        host_label.setFixedWidth(80)
        
        self.host_edit = QLineEdit("127.0.0.1")
        self.host_edit.setReadOnly(True)
        self.host_edit.setFont(QFont("Microsoft YaHei", 9))
        self.host_edit.setFixedHeight(32)
        self.host_edit.setStyleSheet("""
            QLineEdit {
                background-color: #ECF0F1;
                border: 1px solid #BDC3C7;
                border-radius: 4px;
                padding: 5px 10px;
                color: #2C3E50;
            }
        """)
        
        host_layout.addWidget(host_label)
        host_layout.addWidget(self.host_edit)
        server_layout.addLayout(host_layout)

        # 服务器端口行
        port_layout = QHBoxLayout()
        port_layout.setSpacing(10)
        
        port_label = QLabel("服务器端口:")
        port_label.setFont(QFont("Microsoft YaHei", 9))
        port_label.setFixedWidth(80)
        
        self.port_edit = QLineEdit("8080")
        self.port_edit.setReadOnly(True)
        self.port_edit.setFont(QFont("Microsoft YaHei", 9))
        self.port_edit.setFixedHeight(32)
        self.port_edit.setStyleSheet("""
            QLineEdit {
                background-color: #ECF0F1;
                border: 1px solid #BDC3C7;
                border-radius: 4px;
                padding: 5px 10px;
                color: #2C3E50;
            }
        """)
        
        port_layout.addWidget(port_label)
        port_layout.addWidget(self.port_edit)
        server_layout.addLayout(port_layout)
        
        main_layout.addWidget(server_group)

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
        
        username_label = QLabel("GM账号:")
        username_label.setFont(QFont("Microsoft YaHei", 9))
        username_label.setFixedWidth(80)
        
        self.username_edit = QLineEdit("a123456")
        self.username_edit.setPlaceholderText("请输入GM账号")
        self.username_edit.setFont(QFont("Microsoft YaHei", 9))
        self.username_edit.setFixedHeight(32)
        self.username_edit.setStyleSheet("""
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
        username_layout.addWidget(self.username_edit)
        login_layout.addLayout(username_layout)

        # 密码行
        password_layout = QHBoxLayout()
        password_layout.setSpacing(10)
        
        password_label = QLabel("密码:")
        password_label.setFont(QFont("Microsoft YaHei", 9))
        password_label.setFixedWidth(80)
        
        self.password_edit = QLineEdit("123456")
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
            self.client.on_receive = self.on_receive_data
            self.client.on_error = self.on_error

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
        self.connect_btn.setText("已连接")
        self.login_btn.setEnabled(True)
        self.update_status("● 已连接", "success")

    def on_connect_failed(self):
        """连接失败"""
        self.connect_btn.setEnabled(True)
        self.connect_btn.setText("连接服务器")
        self.login_btn.setEnabled(False)
        self.update_status("● 连接失败", "error")
        QMessageBox.warning(self, "连接失败", "无法连接到服务器！\n\n请检查：\n1. 服务器是否启动\n2. 地址和端口是否正确")

    def on_disconnect(self):
        """断开连接"""
        self.connect_btn.setEnabled(True)
        self.connect_btn.setText("连接服务器")
        self.login_btn.setEnabled(False)
        self.update_status("● 未连接", "error")

    def on_error(self, error: Exception):
        """错误处理"""
        print(f"[错误] {str(error)}")

    def on_receive_data(self, data: dict):
        """接收数据"""
        raw_data = data.get("raw_data", "")
        print(f"[UI] 收到数据: {raw_data[:100]}...")

    def login(self):
        """执行登录"""
        if not self.client:
            QMessageBox.warning(self, "提示", "客户端未初始化！")
            return

        if not self.client.connected:
            QMessageBox.warning(self, "提示", "请先连接服务器！")
            return

        account = self.username_edit.text().strip()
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
            if hasattr(self, 'login_btn'):
                self.login_btn.setEnabled(True)
                self.login_btn.setText("登录系统")
            if hasattr(self, 'client') and self.client and self.client.connected:
                self.update_status("● 已连接", "success")
        except:
            pass

    def update_status(self, text: str, status_type: str = "info"):
        """更新状态显示"""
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

    def closeEvent(self, event):
        """窗口关闭事件"""
        if self.client:
            try:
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