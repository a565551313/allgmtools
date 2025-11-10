# GMTools Python 项目文档

## 项目概述

GMTools Python 是《梦江南》游戏的超级GM工具的Python移植版。该工具提供了完整的游戏管理功能，包括账号管理、角色管理、装备管理、宠物管理等多个模块。

### 核心特性

- ✅ **网络通信**：基于TCP协议连接游戏服务器 (127.0.0.1:8080)
- ✅ **自定义加密**：实现与Lua版本兼容的加密算法
- ✅ **数据格式**：使用MessagePack进行高效数据传输
- ✅ **现代UI**：基于PyQt6的图形化界面
- ✅ **模块化设计**：各功能模块独立，易于维护和扩展

## 项目结构

```
gmtools_python/
├── main.py                      # 主程序入口
├── simple_test.py               # 简单测试脚本
├── requirements.txt             # Python依赖
│
├── config/                      # 配置模块
│   ├── settings.py             # 主配置文件
│   └── __init__.py
│
├── network/                     # 网络模块
│   ├── client.py               # TCP客户端
│   ├── dynamic_header.py       # 动态包头计算
│   └── __init__.py
│
├── modules/                     # 功能模块
│   ├── base_module.py          # 基础模块类
│   ├── account_module.py       # 账号操作
│   ├── account_recharge_module.py  # 账号充值
│   ├── character_module.py     # 角色管理
│   ├── equipment_module.py     # 装备管理
│   ├── custom_affix_module.py  # 自定义词缀
│   ├── game_module.py          # 游戏管理
│   ├── gift_module.py          # 礼品管理
│   ├── pet_module.py           # 宠物管理
│   ├── recharge_module.py      # 充值管理
│   └── __init__.py
│
├── ui/                          # 用户界面
│   ├── login_window.py         # 登录窗口
│   ├── main_window.py          # 主窗口
│   └── __init__.py
│
├── utils/                       # 工具模块
│   └── encryptor.py            # 加密解密工具
│
└── test/                        # 测试模块
    ├── test_custom_affix.py
    ├── test_equipment_module.py
    └── test_new_modules.py
```

## 安装与配置

### 系统要求

- **Python版本**：3.8+
- **操作系统**：Windows/macOS/Linux

### 安装依赖

```bash
pip install -r requirements.txt
```

### 依赖包说明

| 包名 | 版本 | 说明 |
|------|------|------|
| PyQt6 | >=6.5.0 | 图形用户界面框架 |
| msgpack | >=1.0.0 | 高效的二进制序列化格式 |

### 配置文件

编辑 `config/settings.py` 来配置服务器连接参数：

```python
# 服务器配置
SERVER_HOST = "127.0.0.1"      # 游戏服务器地址
SERVER_PORT = 8080             # 游戏服务器端口

# GM账号配置
GM_ACCOUNT = "a123456"         # GM账号
GM_PASSWORD = "123456"         # GM密码

# 协议配置
SEPARATOR = "12345*-*12345"    # 数据包分隔符
LOGIN_SEQ_NO = 1               # 登录序号
```

### 运行程序

```bash
# 启动主程序
python main.py

# 运行简单测试
python simple_test.py
```

## 功能模块详解

### 1. 账号管理模块 (AccountModule)

**文件**：`modules/account_module.py`

**主要功能**：
- 角色信息查询
- 账号封禁/解封
- 密码修改
- 账号状态管理

**关键方法**：
- `init_ui()`: 初始化账号操作界面
- `send_command()`: 发送账号操作指令

**使用示例**：
```python
from modules.account_module import AccountModule

# 创建模块实例
account_mod = AccountModule(client)
account_mod.set_account_id("12345")  # 设置角色ID

# 界面会自动显示角色操作选项
```

### 2. 角色管理模块 (CharacterModule)

**文件**：`modules/character_module.py`

**主要功能**：
- 角色信息查询
- 等级调整
- 经验值管理
- 角色属性修改

**特性**：
- 支持批量操作
- 提供详细的角色数据展示
- 安全的等级调整机制

### 3. 装备管理模块 (EquipmentModule)

**文件**：`modules/equipment_module.py`

**主要功能**：
- 装备查询与管理
- 装备添加/删除
- 装备属性修改
- 自定义装备词缀
- 装备强化等级设置

**支持的操作**：
- 按ID查询装备
- 装备类型筛选
- 装备属性批量修改
- 词缀系统集成

### 4. 宠物管理模块 (PetModule)

**文件**：`modules/pet_module.py`

**主要功能**：
- 宠物信息管理
- 宠物属性修改
- 宠物技能设置
- 宠物进化管理

**功能特性**：
- 支持多种宠物类型
- 可配置宠物属性
- 灵活的技能管理

### 5. 礼品管理模块 (GiftModule)

**文件**：`modules/gift_module.py`

**主要功能**：
- 礼品码管理
- 礼品发放
- 批量礼品操作
- 礼品日志记录

### 6. 自定义词缀模块 (CustomAffixModule)

**文件**：`modules/custom_affix_module.py`

**主要功能**：
- 自定义装备词缀
- 词缀库管理
- 词缀效果配置
- 批量应用词缀

### 7. 充值管理模块 (RechargeModule & AccountRechargeModule)

**文件**：
- `modules/recharge_module.py`
- `modules/account_recharge_module.py`

**主要功能**：
- 充值记录查询
- 充值金额管理
- 账号充值历史
- 充值统计报表

### 8. 游戏管理模块 (GameModule)

**文件**：`modules/game_module.py`

**主要功能**：
- 游戏服务器状态
- 全局配置管理
- 系统参数调整
- 服务器维护操作

## 网络通信

### 客户端连接

**类**：`network.client.GMToolsClient`

**主要方法**：

```python
class GMToolsClient:
    def connect(self, host=None, port=None) -> bool
    """连接到游戏服务器"""

    def send(self, seq_no, command, data=None) -> bool
    """发送数据包"""

    def disconnect(self) -> None
    """断开连接"""

    def is_connected(self) -> bool
    """检查连接状态"""
```

### 数据包结构

**发送格式**：
```python
{
    'seq_no': int,      # 序列号
    'command': str,     # 命令类型
    'data': dict        # 数据内容
}
```

**通信流程**：
1. 建立TCP连接到游戏服务器 (127.0.0.1:8080)
2. 进行GM账号认证
3. 通过MessagePack格式发送指令
4. 接收并处理服务器响应

### 回调函数

```python
# 设置连接回调
client.on_connect = lambda: print("连接成功")
client.on_disconnect = lambda: print("连接断开")
client.on_receive = lambda data: print(f"收到数据: {data}")
client.on_error = lambda err: print(f"错误: {err}")
```

## 加密系统

### 加密算法

**类**：`utils.encryptor.GMToolsEncryptor`

**加密流程**：
1. 使用GBK编码将字符串转换为字节
2. 进行标准Base64编码
3. 应用自定义字符映射替换

**核心方法**：

```python
@classmethod
def encrypt(cls, data: str) -> str:
    """加密数据"""
    # 1. Base64编码
    b64_data = cls.encode_base64(data)
    # 2. 字符替换
    encrypted = ""
    for char in b64_data:
        encrypted += cls._ENCRYPT_MAP.get(char, char)
    return encrypted

@classmethod
def decrypt(cls, data: str) -> str:
    """解密数据"""
    # 1. 字符替换还原
    decrypted = ""
    for char in data:
        if char in cls._DECRYPT_MAP:
            decrypted += cls._DECRYPT_MAP[char]
        else:
            decrypted += char
    # 2. Base64解码
    return cls.decode_base64(decrypted)
```

**映射表**：
- 预定义的字符映射表用于替换标准Base64字符
- 包含大小写字母、数字和特殊字符
- 完全兼容Lua版本的加密算法

## 用户界面

### 主程序流程

```python
def main():
    """程序主入口"""
    gm_app = GMToolsApp()
    exit_code = gm_app.run()
    return exit_code
```

### 登录窗口

**类**：`ui.login_window.LoginWindow`

**功能**：
- GM账号登录
- 服务器连接状态显示
- 登录历史记录

**界面元素**：
- 账号输入框
- 密码输入框
- 登录按钮
- 状态指示器

### 主窗口

**类**：`ui.main_window.MainWindow`

**功能**：
- 功能模块导航
- 模块切换
- 状态栏显示

**布局**：
- 顶部菜单栏
- 左侧模块导航
- 中央工作区
- 底部状态栏

## 测试

### 简单测试

运行 `simple_test.py` 进行基础功能测试：

```bash
python simple_test.py
```

**测试内容**：
- 模块导入测试
- 模块创建测试
- UI方法检查
- 基础功能验证

### 单元测试

项目包含多个测试文件：

- `test/test_custom_affix.py` - 自定义词缀测试
- `test/test_equipment_module.py` - 装备模块测试
- `test/test_new_modules.py` - 新模块测试

**运行测试**：
```bash
pytest test/ -v
```

## 错误处理

### 常见错误及解决方案

#### 1. 连接失败

**症状**：
```
[[FAIL]] 连接服务器失败: Connection refused
```

**解决方案**：
- 确认游戏服务器正在运行
- 检查 `SERVER_HOST` 和 `SERVER_PORT` 配置
- 验证网络连接和防火墙设置

#### 2. 加密错误

**症状**：
```
Base64解码失败
```

**解决方案**：
- 检查输入数据格式
- 确认字符编码为GBK
- 验证加密映射表完整性

#### 3. UI显示问题

**症状**：
- 窗口无法显示
- 模块加载失败

**解决方案**：
```python
# 确保设置客户端
module.set_client(client)

# 确保设置角色ID
module.set_account_id("12345")
```

### 调试模式

启用详细日志输出：

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 扩展开发

### 创建新模块

1. **继承BaseModule**：
```python
from modules.base_module import BaseModule

class NewModule(BaseModule):
    def init_ui(self):
        """初始化界面"""
        self.setWindowTitle("新模块")

        # 创建UI组件
        layout = QVBoxLayout()
        self.setLayout(layout)

        # ... 添加UI元素
```

2. **实现命令发送**：
```python
def send_operation(self):
    """发送操作指令"""
    data = {
        'param1': 'value1',
        'param2': 'value2'
    }
    self.send_command(seq_no=1, command="NEW_OP", data=data)
```

3. **注册到主窗口**：
```python
# 在main_window.py中
from modules.new_module import NewModule

def load_module(self, module_name):
    if module_name == "新模块":
        self.current_module = NewModule(self.client)
        self.current_module.setup_ui()
        # ... 设置布局
```

### 添加新的加密方法

```python
class CustomEncryptor(GMToolsEncryptor):
    @classmethod
    def custom_encrypt(cls, data: str) -> str:
        # 实现自定义加密逻辑
        return encrypted_data
```

## 最佳实践

### 1. 错误处理

- 始终使用try-except包装网络操作
- 提供用户友好的错误提示
- 记录详细错误日志

### 2. 性能优化

- 避免在UI线程中执行长时间操作
- 使用线程处理网络请求
- 及时释放资源

### 3. 安全性

- 不要在代码中硬编码敏感信息
- 使用配置文件管理参数
- 定期更新依赖包

### 4. 代码风格

- 遵循PEP 8规范
- 使用类型提示
- 编写完整的docstring

## 版本历史

### v1.0 (当前版本)
- ✅ 完整移植Lua版本的GM工具
- ✅ 实现所有核心功能模块
- ✅ 现代化PyQt6界面
- ✅ 自定义加密算法
- ✅ MessagePack通信协议
- ✅ 完整的测试套件

## 许可证

本项目仅供学习和研究使用。请遵守相关法律法规，仅在授权范围内使用。

## 贡献指南

欢迎提交Issue和Pull Request来改进项目！

### 提交规范

1. Fork本仓库
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 联系方式

- 项目主页：[GitHub Repository]
- 问题反馈：[GitHub Issues]
- 技术支持：查看项目文档或提交Issue

## 致谢

感谢原始Lua版本的开发者，本项目基于原有功能进行Python移植和改进。

---

**文档版本**：v1.0
**最后更新**：2025-11-08
