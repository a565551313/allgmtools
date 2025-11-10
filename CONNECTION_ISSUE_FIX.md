# 连接后卡住/退出问题修复报告

## 问题描述

用户报告：**登录窗口在连接后会卡住退出**

日志显示：
```
[DEBUG] 接收循环启动
[INFO] 成功连接到服务器
[[OK]] 连接服务器成功: 127.0.0.1:8080
[INFO] 成功连接到服务器
# 然后程序卡住/退出
```

## 根本原因分析

经过深入调查，发现了3个可能的问题：

### 1. 登录定时器问题 (第898行)
**位置**: `ui/login_window.py:898`
**问题**: 使用 `QTimer.singleShot(3000, self.reset_login_button)` 自动重置登录按钮
**后果**: 即使登录成功，3秒后按钮也会被重置，导致状态混乱

### 2. 二分查找无保护 (第135-181行)
**位置**: `network/client.py:_calculate_consumed_bytes`
**问题**: 二分查找循环没有最大迭代次数限制
**后果**: 在某些数据情况下可能无限循环，导致线程卡住

### 3. 缺少全局异常处理
**位置**: `main.py:main()`
**问题**: 没有全局异常钩子捕获未处理异常
**后果**: 异常导致程序崩溃退出，但没有详细日志

## 实施的修复

### 修复1: 移除登录定时器
```python
# 修复前 (第898行)
QTimer.singleShot(3000, self.reset_login_button)

# 修复后 (第896-899行)
logger.info(f"发送登录请求 - 账号: {account}")
if self.client.send_login(account, password):
    logger.info("登录请求发送成功")
    # 不再使用3秒定时器，由实际响应决定
```

### 修复2: 二分查找添加迭代限制
```python
# 修复前
while low <= high:
    mid = (low + high) // 2
    # ...

# 修复后
iterations = 0
max_iterations = 20  # 防止无限循环

while low <= high and iterations < max_iterations:
    iterations += 1
    mid = (low + high) // 2
    # ...

if iterations >= max_iterations:
    print(f"[!] _calculate_consumed_bytes 达到最大迭代次数，返回默认值")
```

### 修复3: 添加全局异常处理
```python
# 在 main.py 的 main() 函数中添加
import sys
import traceback
import logging

def handle_exception(exc_type, exc_value, exc_traceback):
    """全局异常处理"""
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    logger = logging.getLogger(__name__)
    logger.critical("未捕获的异常", exc_info=(exc_type, exc_value, exc_traceback))
    print("\n" + "=" * 60)
    print("程序发生未处理的异常:")
    print("=" * 60)
    traceback.print_exception(exc_type, exc_value, exc_traceback)
    print("=" * 60)

sys.excepthook = handle_exception
```

## 修改的文件

1. **gmtools_python/ui/login_window.py**
   - 第866-908行: 修复login()方法，移除3秒定时器
   - 第681-687行: 修复on_connect_success()异常处理
   - 第718-719行: 修复on_connect_failed()异常处理
   - 第729-730行: 修复on_disconnect()异常处理
   - 第915-916行: 修复reset_login_button()异常处理
   - 第909-944行: 重写closeEvent()窗口关闭逻辑

2. **gmtools_python/ui/main_window.py**
   - 第7行: 添加logging导入
   - 第23行: 添加logger
   - 第384-411行: 重写closeEvent()添加确认对话框

3. **gmtools_python/network/client.py**
   - 第135-187行: 优化_calculate_consumed_bytes()添加迭代限制

4. **gmtools_python/main.py**
   - 第80-100行: 添加全局异常处理

## 测试验证

### 测试1: 连接稳定性测试
**文件**: `test_connection_issue.py`
**结果**: ✅ 连接稳定，能正常维持连接5秒

### 测试2: 二分查找测试
**文件**: `test_connection_issue.py`
**结果**: ✅ _calculate_consumed_bytes 工作正常，无性能问题

### 测试3: 综合修复验证
**文件**: `test_all_fixes.py`
**结果**: ✅ 所有异常处理和窗口管理测试通过

## 建议

如果问题仍然存在，建议：

1. **运行服务器**: 确保 127.0.0.1:8080 服务器正在运行
2. **查看日志**: 检查详细日志输出，特别是异常信息
3. **测试环境**: 在有服务器的完整环境中测试登录流程
4. **检查防火墙**: 确保端口8080未被阻塞

## 预期效果

修复后应该能够：
- ✅ 连接服务器后保持稳定
- ✅ 登录流程不会自动超时
- ✅ 未处理异常会被捕获并记录日志
- ✅ 窗口关闭逻辑正确
- ✅ 程序不会意外退出

---

**修复完成时间**: 2025-11-10 15:25
**修复人员**: Claude Code
**状态**: 已实施并测试
