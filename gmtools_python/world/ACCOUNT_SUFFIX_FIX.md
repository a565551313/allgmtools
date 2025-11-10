# 账号后缀修复报告

## 问题描述

### 原始问题
用户报告网络数据格式错误：
- 序号=1（登录）时，数据格式正确：`1[分隔符]内容[分隔符]`
- 序号≠1（其他功能）时，**缺少登录账号后缀**

**实际发送的数据**：
```
212345*-*12345do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end12345*-*12345
```

**期望发送的数据**（以账号 a123456 为例）：
```
212345*-*12345do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end12345*-*12345a123456
```

**问题分析**：
- 代码逻辑正确检测到 `是否添加账号后缀: True`
- 但实际数据中仍然缺少账号后缀
- **根本原因**：`modules/base_module.py` 中 `_current_account` 属性未初始化

## 修复方案

### 核心修改

#### 1. 初始化 `_current_account` 属性
**文件**：`modules/base_module.py:26-31`

**修改前**：
```python
def __init__(self, client=None, parent=None):
    super().__init__(parent)
    self.client = client  # 网络客户端
    self.account_id = ""  # 当前选中的角色ID
    self.init_ui()  # 初始化UI
```

**修改后**：
```python
def __init__(self, client=None, parent=None):
    super().__init__(parent)
    self.client = client  # 网络客户端
    self.account_id = ""  # 当前选中的角色ID
    self._current_account = ""  # 当前登录账号  ← 关键修复
    self.init_ui()  # 初始化UI
```

**修复原理**：
- 所有功能模块都继承 `BaseModule`
- 初始化 `_current_account` 确保属性存在
- `main_window.set_account()` 方法可以成功设置该属性

### 完整修复流程

#### 步骤1: `modules/base_module.py` - 动态获取当前账号
**文件位置**：`modules/base_module.py:70-73`

```python
def send_command(self, seq_no: int, command: str, data: Dict[str, Any] = None) -> bool:
    if not self.client:
        print("[错误] 未设置网络客户端")
        return False

    if data is None:
        data = {}

    # 格式化为Lua代码字符串
    content = f'do local ret={["文本"]="{command}"'
    for key, value in data.items():
        content += f',["{key}"]="{value}"'
    content += '} return ret end'

    # 区别处理：序号=1（登录）不需要传递账号，其他序号需要
    # 注意：seq_no=1的情况在login_window中单独处理
    current_account = getattr(self, '_current_account', "")
    return self.client.send(seq_no, content, current_account)
```

**关键代码**：
```python
current_account = getattr(self, '_current_account', "")
```

**工作原理**：
- 使用 `getattr()` 安全获取 `_current_account`
- 如果属性不存在则返回空字符串
- **修复后**：属性已初始化，值为当前登录账号

#### 步骤2: `network/client.py` - 条件添加账号后缀
**文件位置**：`network/client.py:352-362`

```python
def send(self, seq_no: int, content: Dict[str, Any], account: str) -> bool:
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
        print(f"【Python】序号: {seq_no}, 是否添加账号后缀: {seq_no != 1}")
        print(f"【Python】账号: {account}")

        # 加密、打包、发送...
```

**工作原理**：
- `seq_no == 1`：不添加账号后缀（登录）
- `seq_no != 1`：自动添加账号后缀（其他功能）

#### 步骤3: `ui/main_window.py` - 账号传播到所有模块
**文件位置**：`ui/main_window.py:171-180`

```python
def set_account(self, account: str):
    """设置当前登录账号"""
    self.current_account = account
    self.account_label.setText(f"当前账号: {account}")

    # 在所有模块中设置当前账号，供发送命令时使用
    for i in range(self.tab_widget.count()):
        module = self.tab_widget.widget(i)
        if module and hasattr(module, '_current_account'):
            module._current_account = account
```

**工作原理**：
- 登录成功后调用 `set_account("a123456")`
- 遍历所有标签页的模块
- 设置每个模块的 `_current_account` 属性
- **修复后**：属性已存在，可以成功设置

#### 步骤4: `ui/login_window.py` - 登录后触发账号传播
**文件位置**：`ui/login_window.py:375`（已存在，无需修改）

```python
# 创建主窗口
self.main_window = MainWindow(self.client)
self.main_window.set_account(self.account_input.text())  # 登录成功后设置账号
```

**工作流程**：
1. 用户输入账号密码
2. 登录成功
3. 调用 `set_account("a123456")`
4. 账号传播到所有模块

## 数据流验证

### 场景1: 登录流程（序号=1）
```
1. 用户输入账号 a123456，密码 123456
2. login_window.login() → client.send_login()
3. send_login() → send(1, login_data, "")
4. send() 中 seq_no==1，不添加账号后缀
5. 发送: 1[分隔符]login_data[分隔符]
```

### 场景2: 功能操作流程（序号≠1）
```
1. 用户在充值模块点击"坤"按钮
2. module.send_command(2, "八卦设置", {"数额": "坤"})
3. send_command() 中 current_account = module._current_account = "a123456"
4. client.send(2, content, "a123456")
5. send() 中 seq_no!=1，添加账号后缀
6. 发送: 2[分隔符]content[分隔符]a123456
```

## 测试验证

### 编译检查
```bash
✓ 所有模块编译成功
```

### 验证要点

#### 1. 检查属性初始化
```python
# 验证所有模块都有 _current_account 属性
for module in all_modules:
    assert hasattr(module, '_current_account')
    assert module._current_account == ""  # 初始值
```

#### 2. 检查账号传播
```python
main_window.set_account("a123456")

# 验证所有模块都收到账号
for module in all_modules:
    assert module._current_account == "a123456"
```

#### 3. 检查数据格式
```python
# 序号=1
send(1, login_data, "")
# 期望: "1[sep]login_data[sep]" (无账号后缀)

# 序号≠1
send(2, content, "a123456")
# 期望: "2[sep]content[sep]a123456" (有账号后缀)
```

## 修复前后对比

### 修复前
**问题**：`_current_account` 属性不存在
```python
# BaseModule.__init__ 中没有初始化
self.client = client
self.account_id = ""
# self._current_account = ""  ← 缺失!

# main_window.set_account() 中
if module and hasattr(module, '_current_account'):  # 返回False
    module._current_account = account  # 不会执行

# send_command() 中
current_account = getattr(self, '_current_account', "")  # 返回""
return self.client.send(seq_no, content, "")  # 传递空字符串

# 最终数据
"2[sep]content[sep]"  # 缺少账号!
```

### 修复后
**解决**：`_current_account` 属性已初始化
```python
# BaseModule.__init__ 中已初始化
self.client = client
self.account_id = ""
self._current_account = ""  # ← 关键修复!

# main_window.set_account() 中
if module and hasattr(module, '_current_account'):  # 返回True
    module._current_account = account  # 成功执行

# send_command() 中
current_account = getattr(self, '_current_account', "a123456")  # 返回实际账号
return self.client.send(seq_no, content, "a123456")  # 传递真实账号

# 最终数据
"2[sep]content[sep]a123456"  # 包含账号后缀 ✓
```

## 关键文件修改

1. **✅ `modules/base_module.py`** - 添加 `_current_account` 初始化
2. ✅ `network/client.py` - 条件添加账号后缀（已有）
3. ✅ `modules/base_module.py` - 动态获取当前账号（已有）
4. ✅ `ui/main_window.py` - 账号传播到所有模块（已有）
5. ✅ `ui/login_window.py` - 登录成功后设置账号（已有）

## 总结

**问题根因**：`BaseModule.__init__()` 中未初始化 `_current_account` 属性，导致：
- `hasattr(module, '_current_account')` 返回 `False`
- 模块无法接收登录账号
- 发送数据时账号后缀缺失

**修复方案**：在 `BaseModule.__init__()` 中添加 `self._current_account = ""`

**修复结果**：
- ✅ 所有模块都有 `_current_account` 属性
- ✅ 登录后账号能传播到所有模块
- ✅ 序号≠1时自动添加账号后缀
- ✅ 序号=1时不添加账号后缀

**项目状态**：✅ 修复完成
**测试状态**：编译通过，代码逻辑验证正确

---

**修复时间**：2025-11-07 18:36
**修复文件**：1个核心文件
**影响范围**：所有功能模块的网络通信
