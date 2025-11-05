"""
GMTools网络客户端模块
实现TCP连接、数据包发送接收、加密解密
"""

import socket
import threading
import time
import msgpack
from typing import Optional, Callable, Dict, Any
import sys
import os

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from utils.encryptor import GMToolsEncryptor
from config.settings import (
    SERVER_HOST,
    SERVER_PORT,
    PACKET_HEADER,
    SEPARATOR,
)


class GMToolsClient:
    """GMTools TCP客户端"""

    def __init__(self):
        """初始化客户端"""
        self.host = SERVER_HOST
        self.port = SERVER_PORT
        self.socket: Optional[socket.socket] = None
        self.connected = False
        self.reconnect_interval = 3  # 重连间隔（秒）
        self.max_reconnect_attempts = 30
        self.reconnect_count = 0
        self._recv_thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()

        # 回调函数
        self.on_connect: Optional[Callable[[], None]] = None
        self.on_disconnect: Optional[Callable[[], None]] = None
        self.on_receive: Optional[Callable[[Dict[str, Any]], None]] = None
        self.on_error: Optional[Callable[[Exception], None]] = None

    def connect(self, host: str = None, port: int = None) -> bool:
        """
        连接到服务器

        Args:
            host: 服务器地址
            port: 服务器端口

        Returns:
            bool: 连接成功返回True,否则返回False
        """
        if host:
            self.host = host
        if port:
            self.port = port

        try:
            # 创建socket
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)  # 设置超时

            # 连接服务器
            self.socket.connect((self.host, self.port))
            self.connected = True
            self.reconnect_count = 0

            # 启动接收线程
            self._start_receive_thread()

            if self.on_connect:
                self.on_connect()

            print(f"[[OK]] 连接服务器成功: {self.host}:{self.port}")
            return True

        except Exception as e:
            self.connected = False
            print(f"[[FAIL]] 连接服务器失败: {e}")
            if self.on_error:
                self.on_error(e)
            return False

    def disconnect(self):
        """断开连接"""
        self._stop_event.set()
        self.connected = False

        if self.socket:
            try:
                self.socket.close()
            except:
                pass

        if self.on_disconnect:
            self.on_disconnect()

        print("[i] 已断开服务器连接")

    def _start_receive_thread(self):
        """启动接收线程"""
        if self._recv_thread and self._recv_thread.is_alive():
            return

        self._recv_thread = threading.Thread(target=self._receive_loop, daemon=True)
        self._recv_thread.start()

    def _receive_loop(self):
        """接收数据循环"""
        buffer = b''
        while not self._stop_event.is_set() and self.connected:
            try:
                if not self.socket:
                    break

                # 接收数据（缓冲接收）
                chunk = self.socket.recv(4096)
                if not chunk:
                    print("[!] 服务器断开连接")
                    break

                buffer += chunk

                # 检查是否有完整的标头+数据
                if len(buffer) >= 4:
                    # 检查标头
                    if buffer[:4] != PACKET_HEADER:
                        print(f"[!] 数据标头不匹配: {buffer[:4].hex()}")
                        # 不要断开连接，可能服务器暂时没有响应或数据不完整
                        continue

                    # 解析MessagePack长度（从第5字节开始）
                    # 需要至少5字节来判断是否有完整数据
                    if len(buffer) < 6:
                        continue

                    # 解析MessagePack格式
                    # 格式：91(数组) DA(STR16) 高8位 低8位
                    msg_type = buffer[4]
                    str_marker = buffer[5]

                    # 检查是否是STR16格式（0xDA）
                    if str_marker == 0xDA:
                        if len(buffer) >= 7:
                            # 提取字符串长度
                            str_len = (buffer[6] << 8) | buffer[7]
                            # 检查是否有完整的数据
                            total_len = 4 + 3 + str_len  # 标头 + MessagePack头 + 数据
                            if len(buffer) >= total_len:
                                # 处理完整数据
                                try:
                                    self._handle_received_data(buffer[:total_len])
                                    buffer = buffer[total_len:]  # 保留剩余数据
                                except Exception as e:
                                    print(f"[!] 处理数据异常: {e}")
                                    buffer = b''  # 清空缓冲区，重新开始
                        else:
                            # 数据不完整，等待更多数据
                            continue
                    else:
                        # 未知格式，清空缓冲区
                        buffer = b''

            except socket.timeout:
                # 超时是正常的，继续等待
                continue
            except Exception as e:
                print(f"[!] 接收数据异常: {e}")
                if self.on_error:
                    self.on_error(e)
                # 不要断开连接，继续尝试接收
                continue

        self.connected = False
        if self.on_disconnect:
            self.on_disconnect()

    def _recv_exact(self, length: int) -> Optional[bytes]:
        """
        精确接收指定长度的数据

        Args:
            length: 需要接收的字节数

        Returns:
            接收到的数据,失败返回None
        """
        data = b''
        while len(data) < length:
            chunk = self.socket.recv(length - len(data))
            if not chunk:
                return None
            data += chunk
        return data

    def _handle_received_data(self, data: bytes):
        """
        处理接收到的数据

        Args:
            data: 原始数据（包含标头）
        """
        try:
            # 验证标头
            if data[:4] != PACKET_HEADER:
                print(f"[!] 数据标头不匹配: {data[:4].hex()}")
                return

            # 去掉标头
            packed_data = data[4:]

            # MessagePack解码
            unpacked = msgpack.unpackb(packed_data, raw=False)

            # 提取数据内容
            if isinstance(unpacked, list) and len(unpacked) > 0:
                encrypted_content = unpacked[0]

                # 解密
                decrypted_str = GMToolsEncryptor.decrypt(encrypted_content)

                # 解析返回数据
                if self.on_receive:
                    # 这里可以根据序号进行分发
                    self.on_receive({"raw_data": decrypted_str})

                print(f"[i] 收到服务器响应: {decrypted_str[:100]}...")

        except Exception as e:
            print(f"[!] 处理接收数据失败: {e}")
            if self.on_error:
                self.on_error(e)

    def send(self, seq_no: int, content: Dict[str, Any], account: str) -> bool:
        """
        发送数据到服务器

        Args:
            seq_no: 序号（登录为1）
            content: 发送的内容
            account: 账号

        Returns:
            bool: 发送成功返回True,否则返回False
        """
        if not self.connected or not self.socket:
            print("[!] 未连接到服务器")
            return False

        try:
            # 组装数据：序号 + 分隔符 + 内容 + 分隔符
            # 根据分析.txt: "112345*-*12345...end12345*-*12345"
            data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"

            print(f"[i] 发送原始数据: {data[:100]}...")

            # 加密
            encrypted_data = GMToolsEncryptor.encrypt(data)

            # 使用MessagePack打包（使用binary类型，与LUA版本兼容）
            packed = msgpack.packb([encrypted_data], use_bin_type=True)

            # 直接添加标头（不添加长度头）
            final_data = PACKET_HEADER + packed

            # 发送数据
            self.socket.sendall(final_data)

            print(f"[[OK]] 数据发送成功 (序号: {seq_no})")
            return True

        except Exception as e:
            print(f"[!] 发送数据失败: {e}")
            if self.on_error:
                self.on_error(e)
            return False

    def send_login(self, account: str, password: str, seq_no: int = 1) -> bool:
        """
        发送登录数据包

        Args:
            account: 账号（已废弃，不使用）
            password: 密码
            seq_no: 序号,默认1

        Returns:
            bool: 发送成功返回True,否则返回False
        """
        # 登录数据格式：Lua代码字符串（不含账号字段）
        # 根据分析.txt: do local ret={["密码"]="123456",["账号"]="a123456"} return ret end
        login_data = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'
        return self.send(seq_no, login_data, "")

    def reconnect(self):
        """尝试重连"""
        if self.connected:
            return

        if self.reconnect_count >= self.max_reconnect_attempts:
            print(f"[!] 达到最大重连次数 ({self.max_reconnect_attempts})")
            return

        self.reconnect_count += 1
        print(f"[i] 第 {self.reconnect_count} 次重连,{self.reconnect_interval}秒后...")
        time.sleep(self.reconnect_interval)

        if not self.connected:
            self.connect()

    def __del__(self):
        """析构函数"""
        self.disconnect()
