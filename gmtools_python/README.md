# GMTools Python移植版

## 项目简介

这是GMTools（梦江南超级GM工具）的Python移植版本，实现了原Lua版本的登录功能。使用PyQt6构建现代化界面，遵循PEP8标准。

## 项目结构

```
gmtools_python/
├── main.py              # 主程序入口
├── test_login.py        # 登录功能测试脚本
├── requirements.txt     # 项目依赖
├── README.md           # 项目说明
├── config/             # 配置模块
│   ├── __init__.py
│   └── settings.py     # 配置文件
├── network/            # 网络模块
│   ├── __init__.py
│   └── client.py       # TCP客户端
├── ui/                 # UI模块
│   ├── __init__.py
│   └── login_window.py # 登录界面
├── utils/              # 工具模块
│   ├── __init__.py
│   └── encryptor.py    # 加密解密工具
└── src/                # 核心模块
    └── __init__.py
```

## 功能特性

- ✅ 登录功能
- ✅ 自定义加密算法（Base64 + 字符替换）
- ✅ MessagePack数据格式
- ✅ TCP网络通信
- ✅ 现代化UI界面（PyQt6）
- ✅ 遵循PEP8标准

## 技术栈

- **Python 3.8+**
- **PyQt6** - GUI框架
- **msgpack** - 数据序列化
- **socket** - 网络通信

## 快速开始

### 1. 安装依赖

```bash
cd gmtools_python
pip install -r requirements.txt
```

### 2. 运行测试

测试加密和网络功能：

```bash
python test_login.py
```

### 3. 运行程序

启动登录界面：

```bash
python main.py
```

## 服务器配置

在`config/settings.py`中配置：

```python
SERVER_HOST = "127.0.0.1"
SERVER_PORT = 8080
GM_ACCOUNT = "a123456gm"
GM_PASSWORD = "123456"
```

## 协议说明

### 数据包格式

```
[4字节长度] + [标头: \x78\x01\x80\xcb] + [MessagePack数据]
```

### 登录数据包格式

```
序号 + "12345*-*12345" + 内容 + "12345*-*12345" + 账号
```

例如：
```
1fgf{"账号":"a123456gm","密码":"123456"}fgfa123456gm
```

### 加密流程

1. **标准Base64编码**
2. **自定义字符替换**（使用预定义映射表）

### 标头

所有数据包必须包含标头：`\x78\x01\x80\xcb`

## 加密算法

原始GMTools使用两层加密：

1. **Base64编码**：使用标准Base64字符集
2. **字符替换**：使用自定义映射表替换字符

映射表示例：
```python
{
    "B": "Cb,", "S": "3C,", "5": "6D,", ...
}
```

## API文档

### GMToolsClient

#### 方法

- `connect(host, port)` - 连接服务器
- `disconnect()` - 断开连接
- `send(seq_no, content, account)` - 发送数据
- `send_login(account, password, seq_no=1)` - 发送登录数据包

#### 回调

- `on_connect` - 连接成功回调
- `on_disconnect` - 断开连接回调
- `on_receive(data)` - 接收数据回调
- `on_error(error)` - 错误回调

### GMToolsEncryptor

#### 方法

- `encrypt(data)` - 加密数据
- `decrypt(data)` - 解密数据
- `encode_base64(data)` - Base64编码
- `decode_base64(data)` - Base64解码

## 测试

项目包含完整的测试套件：

```bash
python test_login.py
```

测试项目：
- 加密解密功能
- 与Lua等价性
- 客户端连接
- 登录数据包发送

## 许可证

本项目仅用于学习和研究目的。

## 作者

GMTools Python移植版开发团队

## 更新日志

### v1.0.0
- 实现登录功能
- 支持加密通信
- 现代化UI界面
- 完整测试套件
