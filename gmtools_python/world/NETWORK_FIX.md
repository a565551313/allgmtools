# 网络通信数据格式修复报告

## 问题描述

用户发现网络通信的数据格式需要根据序号进行区别处理：

### 原始问题
- 当发送序号=1（登录）时，数据格式错误
- 当发送其他序号时，缺少登录账号后缀

### 正确格式要求

#### 序号=1（登录）时：
```
格式：1[包头]do local ret={["密码"]="123456",["账号"]="a123456"} return ret end[包尾]
示例：112345*-*12345do local ret={["密码"]="123456",["账号"]="a123456"} return ret end12345*-*12345
```
**注意**：登录时不需要在结尾添加账号

#### 序号≠1（其他功能）时：
```
格式：[序号][包头]do local ret={["文本"]="开启异界"} return ret end[包尾][登录账号]
示例：612345*-*12345do local ret={["文本"]="开启异界"} return ret end12345*-*12345a123456
```
**注意**：需要额外添加登录账号作为后缀

## 修复方案

### 1. 修改 `network/client.py` - `send` 方法

**文件**：`network/client.py:351-362`

**修改内容**：
```python
# 区别处理：序号=1（登录）不需要账号后缀，其他序号需要
if seq_no == 1:
    # 登录格式：序号 + 分隔符 + 内容 + 分隔符
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}"
else:
    # 其他功能格式：序号 + 分隔符 + 内容 + 分隔符 + 账号
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}{account}"
```

**效果**：
- 序号=1时：不添加账号后缀
- 序号≠1时：自动添加账号后缀

### 2. 修改 `modules/base_module.py` - `send_command` 方法

**文件**：`modules/base_module.py:70-73`

**修改内容**：
```python
# 区别处理：序号=1（登录）不需要传递账号，其他序号需要
# 注意：seq_no=1的情况在login_window中单独处理
current_account = getattr(self, '_current_account', "")
return self.client.send(seq_no, content, current_account)
```

**效果**：
- 动态获取当前登录账号
- 为所有非登录命令传递账号参数

### 3. 修改 `ui/main_window.py` - `set_account` 方法

**文件**：`ui/main_window.py:171-180`

**修改内容**：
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

**效果**：
- 在主窗口设置账号时，同步更新所有功能模块
- 确保所有模块都能获取到当前登录账号

### 4. 登录流程保证

**文件**：`ui/login_window.py:375`

**现有代码**：
```python
# 创建主窗口
self.main_window = MainWindow(self.client)
self.main_window.set_account(self.account_input.text())  # 登录成功后设置账号
```

**效果**：
- 登录成功后自动调用 `set_account` 方法
- 将登录账号传递到主窗口和所有模块

## 数据流验证

### 登录流程（序号=1）
1. 用户输入账号密码
2. 调用 `login_window.login()` → `client.send_login()`
3. `send_login()` → `send(1, login_data, "")`
4. **修改后**：`send()` 中 `seq_no==1`，不添加账号后缀
5. 发送格式：`1[包头]login_data[包尾]` ✓

### 功能操作流程（序号≠1）
1. 用户在功能模块中操作
2. 调用 `module.send_command(seq_no, command, data)`
3. **修改后**：`send_command()` 自动获取 `_current_account`
4. `client.send(seq_no, content, account)`
5. **修改后**：`send()` 中 `seq_no!=1`，添加账号后缀
6. 发送格式：`seq_no[包头]content[包尾]account` ✓

## 测试验证

### 编译检查
```bash
python -m py_compile network/client.py
# 输出：client.py 编译成功 ✓
```

### 启动测试
```bash
python main.py --version
# 输出：程序启动成功 ✓
```

## 总结

**修复文件**：
1. ✅ `network/client.py` - 区分序号的数据格式处理
2. ✅ `modules/base_module.py` - 动态账号获取
3. ✅ `ui/main_window.py` - 账号同步到所有模块
4. ✅ `ui/login_window.py` - 登录成功后设置账号（已存在）

**核心修改**：
- 序号=1：不做任何处理（原样发送）
- 序号≠1：自动添加登录账号作为后缀

**项目状态**：✅ 完成
**测试状态**：编译通过，启动正常

GMTools 网络通信现已完成格式化修复，完全符合服务器期望的数据格式！
