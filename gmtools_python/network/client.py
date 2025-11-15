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
    SEPARATOR,
)
from .dynamic_header import calculate_packet_header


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
        self._is_closing = False  # 添加关闭标志
        self._socket_lock = threading.Lock()  # 保护socket访问的锁
        self._unpacker = msgpack.Unpacker(raw=False)  # 持久化unpacker，处理流式数据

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
            # 使用锁保护socket创建和初始化
            with self._socket_lock:
                # 创建socket
                self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                self.socket.settimeout(10)  # 设置超时

                # 连接服务器
                self.socket.connect((self.host, self.port))
                self.connected = True
                self.reconnect_count = 0

            # 启动接收线程（在锁外启动，避免死锁）
            self._start_receive_thread()

            if self.on_connect:
                self.on_connect()

            print(f"[[OK]] 连接服务器成功: {self.host}:{self.port}")
            return True

        except Exception as e:
            self.connected = False
            # 确保socket被清理
            with self._socket_lock:
                if self.socket:
                    try:
                        self.socket.close()
                    except:
                        pass
                    self.socket = None
            print(f"[[FAIL]] 连接服务器失败: {e}")
            if self.on_error:
                self.on_error(e)
            return False

    def disconnect(self):
        """断开连接"""
        self._stop_event.set()
        self.connected = False

        # 使用锁保护socket关闭操作
        with self._socket_lock:
            if self.socket:
                try:
                    self.socket.close()
                except:
                    pass
                self.socket = None

        # 如果正在关闭程序，不调用回调以避免访问已销毁的对象
        if not self._is_closing and self.on_disconnect:
            try:
                self.on_disconnect()
            except:
                # 忽略回调中的异常，特别是RuntimeError
                pass

        print("[i] 已断开服务器连接")

    def _start_receive_thread(self):
        """启动接收线程"""
        if self._recv_thread and self._recv_thread.is_alive():
            return

        self._recv_thread = threading.Thread(target=self._receive_loop, daemon=True)
        self._recv_thread.start()

    def _calculate_consumed_bytes(self, data: bytes) -> int:
        """
        计算MessagePack数据实际消耗的字节数

        使用二分查找的方法找到能成功解包的最小字节数

        Args:
            data: MessagePack编码的字节数据

        Returns:
            int: 实际消耗的字节数
        """
        if not data:
            return 0

        # 如果只有1个字节，直接尝试
        if len(data) == 1:
            try:
                temp_unpacker = msgpack.Unpacker(raw=False)
                temp_unpacker.feed(data)
                next(iter(temp_unpacker))
                return 1
            except:
                return 1

        # 使用二分查找找到最小可解包的长度
        low = 1
        high = len(data)
        result = len(data)  # 默认值

        while low <= high:
            mid = (low + high) // 2
            try:
                temp_unpacker = msgpack.Unpacker(raw=False)
                temp_unpacker.feed(data[:mid])
                next(iter(temp_unpacker))
                # 能成功解包，尝试更小的长度
                result = mid
                high = mid - 1
            except (msgpack.OutOfData, StopIteration):
                # 不能解包，需要更多字节
                low = mid + 1
            except:
                # 其他错误，说明这个长度不能解包
                low = mid + 1

        return result

    def _receive_loop(self):
        """接收数据循环"""
        buffer = b''
        print(f"[DEBUG] 接收循环启动")
        while not self._stop_event.is_set() and self.connected:
            try:
                # 使用锁保护socket访问
                with self._socket_lock:
                    if not self.socket:
                        print(f"[DEBUG] Socket无效，退出接收循环")
                        break
                    sock = self.socket

                # 在锁外进行接收操作
                chunk = sock.recv(4096)
                if not chunk:
                    print("[!] 服务器断开连接")
                    break

                buffer += chunk
                print(f"[DEBUG] 收到数据 {len(chunk)} 字节，Buffer总长度: {len(buffer)} 字节")
                processed_bytes = 0  # 跟踪已处理的字节数

                # 循环处理缓冲区中的所有数据包
                iteration = 0
                while len(buffer) - processed_bytes >= 4:
                    iteration += 1
                    # 找到下一个包头
                    packet_start = processed_bytes
                    packet_header = buffer[packet_start:packet_start + 4]
                    print(f"[DEBUG] 第{iteration}个数据包 - 位置: {packet_start}, Buffer剩余: {len(buffer) - processed_bytes}")

                    # 记录数据包数据部分的起始位置
                    data_start = packet_start + 4
                    # 记录当前buffer中剩余的所有数据（从包头后开始）
                    remaining_data = buffer[data_start:]
                    print(f"[DEBUG] 数据部分长度: {len(remaining_data)} 字节")

                    # 创建一个临时的unpacker来只处理当前数据包
                    temp_unpacker = msgpack.Unpacker(raw=False)
                    temp_unpacker.feed(remaining_data)

                    try:
                        # 尝试解包一个对象
                        unpacked = next(iter(temp_unpacker))
                        print(f"[DEBUG] 成功解包MessagePack数据")

                        # 如果解包成功，提取并解密数据
                        if isinstance(unpacked, list) and len(unpacked) > 0:
                            encrypted_content = unpacked[0]

                            # 解密字符串
                            decrypted_str = GMToolsEncryptor.decrypt(encrypted_content)
                            print(f"[+] 收到并解密的数据: {decrypted_str}")

                            # 解析序号和内容 (格式: do local ret={序号=7,内容="#Y/登录成功"} return ret end)
                            seq_no, content = self._parse_response(decrypted_str)
                            if seq_no is not None:
                                print(f"[+] 序号: {seq_no}, 内容: {content}")

                                # 传递给UI处理
                                if self.on_receive:
                                    self.on_receive({
                                        "seq_no": seq_no,
                                        "content": content,
                                        "raw_data": decrypted_str
                                    })

                        # 计算这个数据包消耗的实际字节数
                        # 关键修复：使用temp_unpacker来计算实际消耗的字节数
                        # 我们通过创建一个新unpacker并尝试解包来验证
                        consumed_bytes = self._calculate_consumed_bytes(remaining_data)
                        packet_length = 4 + consumed_bytes
                        processed_bytes += packet_length
                        print(f"[DEBUG] 数据包长度: {packet_length} (包头:4, 数据:{consumed_bytes})")
                        print(f"[DEBUG] 已处理总字节数: {processed_bytes}, Buffer剩余: {len(buffer) - processed_bytes}")

                    except msgpack.OutOfData:
                        # 数据不完整，退出内层循环等待更多数据
                        print(f"[DEBUG] 数据不完整，buffer剩余: {len(buffer) - processed_bytes} 字节，退出处理循环")
                        break
                    except StopIteration:
                        # 没有更多对象可解包
                        print(f"[DEBUG] 没有更多对象可解包，退出处理循环")
                        break
                    except Exception as e:
                        # 解析或解密错误，跳过1字节再试
                        print(f"[!] MessagePack解析错误: {e}")
                        processed_bytes += 1
                        # 不要重置unpacker，因为它是临时的
                        continue

                # 移除已处理的数据
                if processed_bytes > 0:
                    old_len = len(buffer)
                    buffer = buffer[processed_bytes:]
                    print(f"[DEBUG] 清理Buffer: {old_len} -> {len(buffer)} 字节，移除了 {processed_bytes} 字节")
                else:
                    print(f"[DEBUG] 未处理任何数据，Buffer长度: {len(buffer)}")

            except socket.timeout:
                # 超时是正常的，继续等待
                continue
            except (ConnectionAbortedError, ConnectionResetError) as e:
                # 连接被对方重置或中止
                print(f"[!] 连接异常断开: {e}")
                break
            except OSError as e:
                # 检查是否是socket相关的错误
                if e.winerror == 10038:
                    # "在一个非套接字上尝试了一个操作"
                    print(f"[!] Socket已无效，退出接收循环")
                    break
                else:
                    print(f"[!] 网络错误: {e}")
                    if self.on_error:
                        self.on_error(e)
                    break
            except Exception as e:
                print(f"[!] 接收数据异常: {e}")
                if self.on_error:
                    self.on_error(e)
                # 不要断开连接，继续尝试接收
                continue

        # 确保在退出时设置连接状态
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

    def _parse_response(self, response: str) -> tuple[Optional[int], Optional[str]]:
        """
        解析服务器返回的数据

        Args:
            response: 格式如: do local ret={序号=7,内容="#Y/登录成功"} return ret end

        Returns:
            tuple: (序号, 内容)，解析失败返回(None, None)
        """
        import re
        try:
            # 查找 "序号=数字,"
            seq_match = re.search(r'序号\s*=\s*(\d+)', response)
            if not seq_match:
                print(f"[!] 未找到序号字段")
                return None, None

            seq_no = int(seq_match.group(1))
            print(f"[DEBUG] 找到序号: {seq_no}")

            # 从序号后面开始查找 "内容="
            content_key_start = seq_match.end()
            content_key_match = re.search(r'内容\s*=\s*', response[content_key_start:])
            if not content_key_match:
                print(f"[!] 未找到内容字段")
                return None, None

            # 计算内容值的起始位置
            value_start = content_key_start + content_key_match.end()

            # 获取内容值
            value_char = response[value_start]
            if value_char == '"':
                # 字符串格式，查找结束的引号
                quote_end = response.find('"', value_start + 1)
                if quote_end == -1:
                    print(f"[!] 未找到字符串结束引号")
                    return None, None
                content = response[value_start + 1:quote_end]
                print(f"[DEBUG] 找到字符串内容，长度: {len(content)}")
                return seq_no, content
            elif value_char == '{':
                # 字典格式，使用栈追踪大括号
                print(f"[DEBUG] 开始解析字典格式...")
                brace_count = 0
                content_end = value_start
                for i in range(value_start, len(response)):
                    if response[i] == '{':
                        brace_count += 1
                    elif response[i] == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            content_end = i + 1
                            break

                if brace_count > 0:
                    print(f"[!] 未找到字典结束大括号")
                    return None, None

                content = response[value_start:content_end]
                print(f"[DEBUG] 找到字典内容，长度: {len(content)}")
                return seq_no, content
            else:
                print(f"[!] 内容字段格式未知: {value_char}")
                return None, None

        except Exception as e:
            print(f"[!] 解析响应异常: {e}")
            import traceback
            traceback.print_exc()
            return None, None

    def _handle_received_data(self, data: bytes):
        """
        处理接收到的数据

        Args:
            data: 原始数据（包含标头）
        """
        try:
            # 验证标头（只验证固定的后两个字节，因为前两个字节是动态的）
            # 包头格式: 0x?? 0x?? 0x80 0xCB
            # 当长度 ≤ 512 时：0x?? 0x01 0x80 0xCB
            # 当长度 > 512 时：0x?? 0x02 0x80 0xCB
            if len(data) >= 4 and data[2:4] != b"\x80\xcb":
                print(f"[!] 数据标头不匹配1: {data.hex()}")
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
                seq_no, content = self._parse_response(decrypted_str)
                if seq_no is not None:
                    if self.on_receive:
                        self.on_receive({
                            "seq_no": seq_no,
                            "content": content,
                            "raw_data": decrypted_str
                        })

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
        if not self.connected:
            print("[!] 未连接到服务器")
            return False

        try:
            # 区别处理：序号=1（登录）不需要账号后缀，其他序号需要
            if seq_no == 1:
                # 登录格式：序号 + 分隔符 + 内容 + 分隔符
                data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"
            else:
                # 其他功能格式：序号 + 分隔符 + 内容 + 分隔符 + 账号
                data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}{account}"

            print(f"【Python】原始数据: {data}")
            print(f"【Python】原始数据长度: {len(data)} 字节")
            print(f"【Python】序号: {seq_no}, 是否添加账号后缀: {seq_no != 1}")

            # 加密
            encrypted_data = GMToolsEncryptor.encrypt(data)
            print(f"【Python】加密后数据: {encrypted_data}")
            print(f"【Python】加密后数据长度: {len(encrypted_data)} 字节")

            # 使用MessagePack打包（使用binary类型，与LUA版本兼容）
            packed = msgpack.packb([encrypted_data], use_bin_type=True)
            print(f"[Python] MessagePack打包后数据: {packed}")
            print(f"[Python] MessagePack打包后数据长度: {len(packed)} 字节")
            hex_str = ' '.join([f'{b:02x}' for b in packed])
            print(f"[Python] MessagePack打包后数据(十六进制): {hex_str}")
            print(f"[Python] MessagePack打包后数据(十六进制)长度: {len(packed)} 字节")

            # 动态计算包头（根据MessagePack数据长度）
            packet_header = calculate_packet_header(len(packed))
            print(f"[Python] 动态计算的包头: {packet_header.hex()}")

            # 添加标头
            final_data = packet_header + packed
            print(f"[Python] 添加标头后数据: {final_data}")
            print(f"[Python] 最终发送数据长度: {len(final_data)} 字节")

            # 使用锁保护socket发送操作
            with self._socket_lock:
                if not self.socket:
                    print("[!] 未连接到服务器")
                    return False
                self.socket.sendall(final_data)

            print(f"[Python] 数据发送成功 (序号: {seq_no})")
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
            account: 账号
            password: 密码
            seq_no: 序号,默认1

        Returns:
            bool: 发送成功返回True,否则返回False
        """
        # 登录数据格式：Lua代码字符串（不含账号字段）
        # 根据分析.txt: do local ret={["密码"]="123456",["账号"]="a123456"} return ret end
        login_data = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'
        return self.send(seq_no, login_data, account)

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
        # 标记为正在关闭，避免调用回调函数访问已销毁的对象
        self._is_closing = True
        try:
            self.disconnect()
        except:
            # 忽略析构过程中的所有异常
            pass
