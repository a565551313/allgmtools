"""
GMTools Python移植版 - 配置文件
"""

# 服务器配置
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8080

# GM账号配置
GM_ACCOUNT = "a123456"
GM_PASSWORD = "123456"

# 协议配置
SEPARATOR = "12345*-*12345"
PACKET_HEADER = b"\x78\x01\x80\xcb"  # 服务端需要这个标头

# 默认序号（登录序号为1）
LOGIN_SEQ_NO = 1
