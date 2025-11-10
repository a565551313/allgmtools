# GMTools Python API 参考手册

## 核心类

### GMToolsApp

应用程序主类，负责管理整个PyQt6应用的生命周期。

**位置**：`main.py`

**方法**：

| 方法 | 参数 | 返回值 | 说明 |
|------|------|--------|------|
| `__init__()` | 无 | None | 初始化应用程序 |
| `run()` | 无 | int | 运行应用，进入事件循环 |
| `setup_style()` | 无 | None | 设置应用程序样式 |

**使用示例**：
```python
from main import GMToolsApp

app = GMToolsApp()
exit_code = app.run()
```

---

## 网络模块 (network)

### GMToolsClient

网络客户端类，处理TCP连接、数据包发送和接收。

**位置**：`network/client.py`

**属性**：

| 属性 | 类型 | 说明 |
|------|------|------|
| `host` | str | 服务器地址 |
| `port` | int | 服务器端口 |
| `connected` | bool | 连接状态 |
| `socket` | socket.socket | TCP套接字对象 |

**方法**：

#### `connect(host=None, port=None) -> bool`

连接到游戏服务器。

**参数**：
- `host` (str, optional): 服务器地址，默认使用配置文件中的SERVER_HOST
- `port` (int, optional): 服务器端口，默认使用配置文件中的SERVER_PORT

**返回值**：
- `bool`: 连接成功返回True，失败返回False

**使用示例**：
```python
client = GMToolsClient()
success = client.connect("127.0.0.1", 8080)
if success:
    print("连接成功")
```

#### `disconnect() -> None`

断开与服务器的连接。

**使用示例**：
```python
client.disconnect()
```

#### `send(seq_no, command, data=None) -> bool`

发送数据包到服务器。

**参数**：
- `seq_no` (int): 序列号
- `command` (str): 命令类型
- `data` (dict, optional): 数据内容

**返回值**：
- `bool`: 发送成功返回True，失败返回False

**使用示例**：
```python
data = {
    'player_id': '12345',
    'level': 100
}
client.send(seq_no=1, command="SET_LEVEL", data=data)
```

#### `is_connected() -> bool`

检查连接状态。

**返回值**：
- `bool`: 已连接返回True，否则返回False

**使用示例**：
```python
if client.is_connected():
    print("已连接")
```

### 回调函数

客户端支持以下回调函数：

| 回调函数 | 参数 | 触发时机 |
|----------|------|----------|
| `on_connect` | None | 成功连接到服务器时 |
| `on_disconnect` | None | 断开连接时 |
| `on_receive` | data (dict) | 接收到数据时 |
| `on_error` | exception | 发生错误时 |

**使用示例**：
```python
client.on_connect = lambda: print("连接成功")
client.on_disconnect = lambda: print("连接断开")
client.on_receive = lambda data: print(f"收到数据: {data}")
client.on_error = lambda err: print(f"错误: {err}")
```

---

## 加密模块 (utils)

### GMToolsEncryptor

加密解密工具类，实现了与Lua版本兼容的加密算法。

**位置**：`utils/encryptor.py`

**方法**：

#### `encrypt(data: str) -> str`

加密数据。

**参数**：
- `data` (str): 要加密的字符串

**返回值**：
- `str`: 加密后的字符串

**使用示例**：
```python
from utils.encryptor import GMToolsEncryptor

original = "Hello, World!"
encrypted = GMToolsEncryptor.encrypt(original)
print(f"加密后: {encrypted}")
```

#### `decrypt(data: str) -> str`

解密数据。

**参数**：
- `data` (str): 要解密的字符串

**返回值**：
- `str`: 解密后的原始字符串

**使用示例**：
```python
decrypted = GMToolsEncryptor.decrypt(encrypted)
print(f"解密后: {decrypted}")
```

#### `encode_base64(data: str) -> str`

标准Base64编码（使用GBK编码）。

**参数**：
- `data` (str): 要编码的字符串

**返回值**：
- `str`: Base64编码后的字符串

#### `decode_base64(data: str) -> str`

标准Base64解码（使用GBK解码）。

**参数**：
- `data` (str): Base64编码的字符串

**返回值**：
- `str`: 解码后的字符串

---

## 基础模块 (modules)

### BaseModule

所有功能模块的基类。

**位置**：`modules/base_module.py`

**属性**：

| 属性 | 类型 | 说明 |
|------|------|------|
| `client` | GMToolsClient | 网络客户端实例 |
| `account_id` | str | 当前选中的角色ID |
| `_current_account` | str | 当前登录账号 |

**方法**：

#### `__init__(client=None, parent=None)`

初始化模块。

**参数**：
- `client` (GMToolsClient, optional): 网络客户端
- `parent` (QWidget, optional): 父窗口

#### `set_client(client) -> None`

设置网络客户端。

**参数**：
- `client` (GMToolsClient): 客户端实例

**使用示例**：
```python
from modules.base_module import BaseModule
from network.client import GMToolsClient

client = GMToolsClient()
module = CustomModule()
module.set_client(client)
```

#### `set_account_id(account_id: str) -> None`

设置当前角色ID。

**参数**：
- `account_id` (str): 角色ID

**使用示例**：
```python
module.set_account_id("12345")
```

#### `send_command(seq_no, command, data=None) -> bool`

发送命令到服务器。

**参数**：
- `seq_no` (int): 序列号
- `command` (str): 命令类型
- `data` (dict, optional): 数据内容

**返回值**：
- `bool`: 发送成功返回True

#### `show_message(message, title="提示") -> None`

显示消息对话框。

**参数**：
- `message` (str): 消息内容
- `title` (str, optional): 对话框标题

**使用示例**：
```python
module.show_message("操作成功", "成功")
```

#### `show_error(message) -> None`

显示错误对话框。

**参数**：
- `message` (str): 错误消息

---

## 功能模块 (modules)

### AccountModule

**位置**：`modules/account_module.py`

**主要功能**：
- 账号封禁/解封
- 密码修改
- 角色信息查询

**UI元素**：

| 元素 | 类型 | 说明 |
|------|------|------|
| `account_input` | QLineEdit | 角色ID输入框 |
| `account_name_input` | QLineEdit | 账号输入框 |
| `pwd_input` | QLineEdit | 新密码输入框 |

### CharacterModule

**位置**：`modules/character_module.py`

**主要功能**：
- 角色等级调整
- 经验值管理
- 角色属性修改

### EquipmentModule

**位置**：`modules/equipment_module.py`

**主要功能**：
- 装备查询与管理
- 装备属性修改
- 自定义词缀应用

**核心方法**：
- `add_equipment()`: 添加装备
- `modify_equipment()`: 修改装备属性
- `delete_equipment()`: 删除装备

### PetModule

**位置**：`modules/pet_module.py`

**主要功能**：
- 宠物信息管理
- 宠物属性修改
- 宠物技能设置

### GiftModule

**位置**：`modules/gift_module.py`

**主要功能**：
- 礼品码管理
- 礼品发放
- 礼品记录查询

### CustomAffixModule

**位置**：`modules/custom_affix_module.py`

**主要功能**：
- 自定义词缀管理
- 词缀效果配置
- 批量应用词缀

### RechargeModule & AccountRechargeModule

**位置**：
- `modules/recharge_module.py`
- `modules/account_recharge_module.py`

**主要功能**：
- 充值记录查询
- 充值金额管理
- 充值统计

### GameModule

**位置**：`modules/game_module.py`

**主要功能**：
- 游戏服务器状态
- 全局配置管理

---

## 界面模块 (ui)

### LoginWindow

登录窗口类。

**位置**：`ui/login_window.py`

**方法**：

| 方法 | 参数 | 返回值 | 说明 |
|------|------|--------|------|
| `set_client(client)` | GMToolsClient | None | 设置客户端 |
| `show()` | None | None | 显示窗口 |
| `close()` | None | None | 关闭窗口 |

**使用示例**：
```python
from ui.login_window import LoginWindow
from network.client import GMToolsClient

client = GMToolsClient()
login_win = LoginWindow()
login_win.set_client(client)
login_win.show()
```

### MainWindow

主窗口类，负责模块管理和导航。

**位置**：`ui/main_window.py`

**方法**：

#### `set_client(client) -> None`

设置网络客户端。

**参数**：
- `client` (GMToolsClient): 客户端实例

#### `load_module(module_name: str) -> None`

加载指定模块。

**参数**：
- `module_name` (str): 模块名称（"账号操作", "角色管理", "装备管理", "宠物管理", "礼品管理", "自定义词缀", "游戏管理", "充值管理", "账号充值"）

**使用示例**：
```python
from ui.main_window import MainWindow

main_win = MainWindow()
main_win.set_client(client)
main_win.load_module("角色管理")
```

---

## 配置常量 (config)

### settings.py

**位置**：`config/settings.py`

**配置项**：

| 常量名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `SERVER_HOST` | str | "127.0.0.1" | 游戏服务器地址 |
| `SERVER_PORT` | int | 8080 | 游戏服务器端口 |
| `GM_ACCOUNT` | str | "a123456" | GM账号 |
| `GM_PASSWORD` | str | "123456" | GM密码 |
| `SEPARATOR` | str | "12345*-*12345" | 数据包分隔符 |
| `LOGIN_SEQ_NO` | int | 1 | 登录序号 |

---

## 数据包格式

### 发送包结构

```python
{
    'seq_no': int,      # 序列号，用于标识请求
    'command': str,     # 命令类型
    'data': dict        # 数据内容
}
```

**示例**：
```python
{
    'seq_no': 1,
    'command': 'LOGIN',
    'data': {
        'account': 'a123456',
        'password': '123456'
    }
}
```

### 常见命令

| 命令 | 用途 | seq_no示例 |
|------|------|------------|
| `LOGIN` | GM登录 | 1 |
| `QUERY_PLAYER` | 查询玩家 | 2 |
| `SET_LEVEL` | 设置等级 | 3 |
| `BAN_ACCOUNT` | 封禁账号 | 4 |
| `ADD_ITEM` | 添加物品 | 5 |

---

## 消息类型

### 接收数据格式

服务器返回的数据格式与发送格式类似：

```python
{
    'seq_no': int,      # 对应的请求序列号
    'command': str,     # 命令类型
    'result': int,      # 结果码 (0=成功, 1=失败)
    'message': str,     # 结果消息
    'data': dict        # 返回数据
}
```

**结果码对照**：

| 代码 | 说明 |
|------|------|
| 0 | 成功 |
| 1 | 失败 |
| 2 | 权限不足 |
| 3 | 参数错误 |
| 4 | 网络错误 |

---

## 错误处理

### 常见异常

#### ConnectionError

网络连接错误。

**触发条件**：
- 无法连接到游戏服务器
- 连接超时
- 网络中断

**处理方法**：
```python
try:
    client.connect()
except ConnectionError as e:
    print(f"连接失败: {e}")
```

#### TimeoutError

操作超时错误。

**处理方法**：
```python
try:
    result = client.send(seq_no=1, command="QUERY", data={})
    if not result:
        print("操作超时")
except TimeoutError as e:
    print(f"超时: {e}")
```

#### Exception

通用异常类。

**使用示例**：
```python
try:
    module.send_command(1, "OP", data)
except Exception as e:
    module.show_error(f"操作失败: {e}")
```

---

## 工具函数

### calculate_packet_header

计算动态包头（来自Lua移植）。

**位置**：`network/dynamic_header.py`

**参数**：
- 动态参数（根据Lua原版实现）

**返回值**：
- str: 计算出的包头

**使用示例**：
```python
from network.dynamic_header import calculate_packet_header

header = calculate_packet_header(params)
```

---

## 最佳实践

### 1. 初始化顺序

```python
# 正确顺序
client = GMToolsClient()
client.connect()

# 然后创建窗口
main_win = MainWindow()
main_win.set_client(client)

# 最后加载模块
main_win.load_module("角色管理")
```

### 2. 错误处理

```python
# 推荐做法
try:
    success = module.send_command(1, "OP", data)
    if not success:
        module.show_error("发送失败")
except Exception as e:
    module.show_error(f"操作异常: {e}")
```

### 3. 资源释放

```python
# 程序退出时
client.disconnect()
main_win.close()
```

### 4. 线程安全

网络操作应在独立线程中执行：

```python
import threading

def async_operation():
    """异步操作"""
    client.send(seq_no=1, command="OP", data={})

thread = threading.Thread(target=async_operation)
thread.start()
```

---

**文档版本**：v1.0
**最后更新**：2025-11-08
