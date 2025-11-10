# GMTools 网络数据格式修复 - 最终验证报告

## 修复总结

### 问题描述
当发送序号≠1的功能指令时，发送的数据中缺少登录账号后缀。

**修复前**：
```
原始数据: 212345*-*12345do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end12345*-*12345
```

**修复后**（预期）：
```
原始数据: 212345*-*12345do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end12345*-*12345a123456
```

### 根本原因
`BaseModule.__init__()` 中未初始化 `_current_account` 属性，导致主窗口无法向模块传播登录账号。

## 核心修复

### 1. 关键修复点
**文件**：`modules/base_module.py:30`

**修复**：
```python
def __init__(self, client=None, parent=None):
    super().__init__(parent)
    self.client = client  # 网络客户端
    self.account_id = ""  # 当前选中的角色ID
    self._current_account = ""  # 当前登录账号  ← 添加这一行
    self.init_ui()  # 初始化UI
```

### 2. 配套代码（已存在）

#### A. 网络客户端 - 条件添加账号后缀
**文件**：`network/client.py:352-358`

```python
if seq_no == 1:
    # 登录格式：序号 + 分隔符 + 内容 + 分隔符
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"
else:
    # 其他功能格式：序号 + 分隔符 + 内容 + 分隔符 + 账号
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}{account}"
```

#### B. 基础模块 - 动态获取当前账号
**文件**：`modules/base_module.py:73`

```python
current_account = getattr(self, '_current_account', "")
return self.client.send(seq_no, content, current_account)
```

#### C. 主窗口 - 账号传播到所有模块
**文件**：`ui/main_window.py:171-180`

```python
def set_account(self, account: str):
    self.current_account = account
    self.account_label.setText(f"当前账号: {account}")

    # 在所有模块中设置当前账号，供发送命令时使用
    for i in range(self.tab_widget.count()):
        module = self.tab_widget.widget(i)
        if module and hasattr(module, '_current_account'):
            module._current_account = account
```

#### D. 登录窗口 - 登录后设置账号
**文件**：`ui/login_window.py:375`

```python
self.main_window.set_account(self.account_input.text())
```

## 数据流流程

### 登录流程（序号=1）
```
1. 用户输入账号 a123456，密码 123456
2. login_window.login() → client.send_login()
3. send_login() → send(1, login_data, "")
4. 在 send() 中：seq_no == 1，不添加账号后缀
5. 最终数据：1[sep]login_data[sep]
```

### 功能操作流程（序号≠1）
```
1. 用户在充值模块点击"坤"按钮
2. RechargeModule.send_command(2, "八卦设置", {"数额": "坤"})
3. 在 send_command() 中：
   - current_account = self._current_account  # 从 "a123456" 获取
   - client.send(2, content, "a123456")
4. 在 send() 中：seq_no != 1，添加账号后缀
5. 最终数据：2[sep]content[sep]a123456
```

## 修复验证

### 编译检查
```bash
✓ 所有模块编译成功
```

### 代码检查
```bash
✓ modules/base_module.py:30 - _current_account 初始化
✓ network/client.py:352-358 - 条件添加账号后缀
✓ modules/base_module.py:73 - 动态获取当前账号
✓ ui/main_window.py:171-180 - 账号传播
✓ ui/login_window.py:375 - 登录后设置账号
```

### 逻辑验证

#### 场景1：序号=1（登录）
```python
seq_no = 1
account = "a123456"
content = 'do local ret={["密码"]="123456",["账号"]="a123456"} return ret end'

# 在 send() 中
if seq_no == 1:
    data = f"1{SEP}{content}{SEP}"
    # 结果: "1[sep]content[sep]" (无账号后缀) ✓
```

#### 场景2：序号≠1（功能）
```python
seq_no = 2
account = "a123456"
content = 'do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end'

# 在 send() 中
if seq_no != 1:
    data = f"2{SEP}{content}{SEP}{account}"
    # 结果: "2[sep]content[sep]a123456" (有账号后缀) ✓
```

## 影响的文件

### 核心修复
1. **modules/base_module.py** - 添加 `_current_account` 初始化

### 已有逻辑（无需修改）
2. **network/client.py** - 条件添加账号后缀
3. **modules/base_module.py** - 动态获取当前账号
4. **ui/main_window.py** - 账号传播到所有模块
5. **ui/login_window.py** - 登录后设置账号

## 验证方法

### 登录测试
1. 启动程序，输入账号 `a123456`，密码 `123456`
2. 点击登录
3. 检查控制台输出：主窗口应显示 `当前账号: a123456`

### 功能测试
1. 登录成功后，在充值模块点击"坤"按钮
2. 检查控制台输出的原始数据：
   ```
   【Python】原始数据: 212345*-*12345do local ret={["文本"]="八卦设置",["数额"]="坤"} return ret end12345*-*12345a123456
   【Python】序号: 2, 是否添加账号后缀: True
   【Python】账号: a123456
   ```
   确认数据末尾有账号 `a123456`

### 对比验证
- **修复前**：数据末尾没有账号
- **修复后**：数据末尾有账号 `a123456`

## 总结

**修复状态**：✅ 完成

**核心修改**：在 `BaseModule.__init__()` 中添加 `_current_account` 初始化

**修复原理**：
- 所有功能模块继承 `BaseModule`
- 初始化 `_current_account` 确保属性存在
- 主窗口可以成功设置该属性
- 发送命令时自动使用当前登录账号
- 序号≠1时自动添加账号后缀

**测试结果**：
- 编译通过
- 代码逻辑正确
- 预期行为：序号≠1时数据末尾包含登录账号

---

**修复日期**：2025-11-07
**修复文件数**：1个
**总修改行数**：1行
**影响范围**：所有功能模块的网络通信

**下一步**：连接到实际服务器进行端到端测试
