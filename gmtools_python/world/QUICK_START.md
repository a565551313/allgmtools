# GMTools Python 快速开始指南

## 快速概览

GMTools Python 是《梦江南》游戏的GM管理工具，提供图形化界面来管理游戏账号、角色、装备、宠物等功能。

**核心特点**：
- 🎮 完整的游戏管理功能
- 🔒 自定义加密算法
- 📦 高效的数据传输
- 🖥️ 现代化界面
- 🧩 模块化设计

## 5分钟快速上手

### 步骤 1：环境准备

**检查Python版本**：
```bash
python --version
# 需要 Python 3.8 或更高版本
```

**安装依赖**：
```bash
cd gmtools_python
pip install -r requirements.txt
```

### 步骤 2：配置服务器

编辑 `config/settings.py`：

```python
# 游戏服务器配置
SERVER_HOST = "127.0.0.1"      # 修改为你的游戏服务器地址
SERVER_PORT = 8080             # 修改为你的游戏服务器端口

# GM账号配置
GM_ACCOUNT = "your_account"    # 你的GM账号
GM_PASSWORD = "your_password"  # 你的GM密码
```

### 步骤 3：运行程序

```bash
python main.py
```

程序启动后会显示登录窗口。

### 步骤 4：登录

1. 在登录窗口输入GM账号和密码
2. 点击"登录"按钮
3. 登录成功后进入主界面

### 步骤 5：使用功能模块

在主界面左侧导航栏选择要使用的功能模块：

- **账号操作**：管理账号、封禁/解封、修改密码
- **角色管理**：调整等级、修改属性
- **装备管理**：添加装备、修改属性
- **宠物管理**：管理宠物信息
- **礼品管理**：发放礼品码
- **自定义词缀**：设置装备词缀
- **充值管理**：查询充值记录

## 详细功能使用

### 账号操作模块

**功能**：
- 查询角色信息
- 封禁/解封账号
- 修改账号密码
- 查看账号状态

**使用步骤**：
1. 在"角色ID"输入框中输入要操作的角色ID
2. 如果需要封禁/解封，在"账号"输入框中输入对应账号
3. 如果需要修改密码，在"新密码"输入框中输入新密码
4. 点击相应的操作按钮

**示例**：
```
角色ID: 12345
账号: player123
新密码: (留空表示不修改)
```

### 角色管理模块

**功能**：
- 查看角色信息
- 调整角色等级
- 修改经验值
- 重置角色属性

**使用步骤**：
1. 输入角色ID
2. 点击"查询"按钮获取角色信息
3. 在表单中修改相应属性
4. 点击"保存"按钮

### 装备管理模块

**功能**：
- 查询装备信息
- 添加新装备
- 修改装备属性
- 设置强化等级
- 应用自定义词缀

**使用步骤**：
1. 输入角色ID
2. 点击"查询装备"获取装备列表
3. 选择要操作的装备或点击"添加装备"
4. 修改装备属性
5. 点击"保存"按钮

**装备属性说明**：
```
装备ID: 装备唯一标识
装备名称: 装备显示名称
装备类型: 武器/防具/饰品等
品质等级: 白/绿/蓝/紫/橙
属性加成: 攻击、防御、生命等数值
强化等级: 0-15级
```

### 宠物管理模块

**功能**：
- 查看宠物信息
- 修改宠物属性
- 设置宠物技能
- 管理宠物进化

**使用步骤**：
1. 输入角色ID
2. 点击"查询宠物"获取宠物列表
3. 选择要操作的宠物
4. 修改宠物属性或技能
5. 点击"保存"按钮

### 礼品管理模块

**功能**：
- 发放礼品码
- 批量发送礼品
- 查询发放记录
- 管理礼品库存

**使用步骤**：
1. 选择礼品类型
2. 输入角色ID列表（支持批量，多个ID用逗号分隔）
3. 设置礼品数量
4. 点击"发放"按钮

**礼品类型**：
- 金币
- 钻石
- 经验药水
- 装备
- 宠物蛋

### 自定义词缀模块

**功能**：
- 创建自定义词缀
- 应用词缀到装备
- 批量词缀管理
- 词缀效果预览

**使用步骤**：
1. 选择要添加词缀的装备
2. 从词缀库中选择词缀类型
3. 设置词缀属性值
4. 点击"应用词缀"

**常用词缀类型**：
```
攻击加成: +100 攻击力
防御加成: +50 防御力
生命加成: +500 生命值
暴击率: +10% 暴击率
暴击伤害: +50% 暴击伤害
```

### 充值管理模块

**功能**：
- 查看充值记录
- 手动添加充值
- 统计充值金额
- 导出充值报表

**使用步骤**：
1. 输入角色ID
2. 选择查询时间范围
3. 点击"查询"获取充值记录
4. 可点击"添加充值"手动充值
5. 点击"导出报表"保存数据

## 常见问题解决

### Q1: 连接失败

**症状**：显示"连接服务器失败: Connection refused"

**解决方案**：
1. 确认游戏服务器正在运行
2. 检查 `config/settings.py` 中的服务器地址和端口是否正确
3. 确认防火墙没有阻止连接
4. 尝试使用telnet测试连接：
   ```bash
   telnet 127.0.0.1 8080
   ```

### Q2: 登录失败

**症状**：输入正确账号密码后仍提示登录失败

**解决方案**：
1. 确认GM账号和密码正确
2. 检查账号是否有GM权限
3. 确认服务器端已配置该GM账号
4. 查看服务器日志确认登录请求是否到达

### Q3: 操作无效

**症状**：点击操作按钮后没有反应或提示失败

**解决方案**：
1. 确认已正确输入角色ID
2. 检查角色是否存在
3. 确认操作参数格式正确
4. 查看控制台错误信息
5. 尝试重新连接服务器

### Q4: UI显示异常

**症状**：窗口显示不正常、模块加载失败

**解决方案**：
1. 确认PyQt6已正确安装：`pip install PyQt6`
2. 更新显卡驱动
3. 尝试切换主题：`Fusion`, `Windows`, `WindowsVista`
4. 重启程序

### Q5: 数据包错误

**症状**：提示"数据包格式错误"或"解密失败"

**解决方案**：
1. 确认服务器端协议版本一致
2. 检查加密算法配置
3. 查看数据包内容确认格式
4. 联系技术支持确认协议兼容性

## 性能优化建议

### 1. 网络优化

- 使用有线网络连接
- 调整超时设置：`client.socket.settimeout(10)`
- 启用连接池重用

### 2. 界面优化

- 避免在主线程执行长时间操作
- 使用 `QApplication.processEvents()` 处理事件
- 合理使用UI更新频率

### 3. 内存优化

- 及时关闭不使用的模块
- 清理大型数据结构
- 避免内存泄漏

### 4. 并发处理

```python
# 正确做法：使用线程
import threading

def async_operation():
    result = client.send(...)
    # 在线程中处理，避免阻塞UI

thread = threading.Thread(target=async_operation)
thread.start()
```

## 安全注意事项

### 1. 账号安全

- ❌ 不要在代码中硬编码GM密码
- ✅ 使用配置文件管理敏感信息
- ✅ 定期更换GM密码
- ✅ 不要分享GM账号

### 2. 网络安全

- ❌ 不要在公共网络下使用
- ✅ 使用VPN或专线连接
- ✅ 启用数据包加密
- ✅ 验证服务器证书

### 3. 数据安全

- ✅ 定期备份重要数据
- ✅ 操作前先测试
- ✅ 保留操作日志
- ✅ 确认操作后果

### 4. 访问控制

- ✅ 仅授权人员使用
- ✅ 记录所有操作日志
- ✅ 定期审计操作记录
- ✅ 及时收回离职人员权限

## 进阶使用

### 批量操作

支持批量处理多个角色：

```python
# 批量查询角色信息
角色ID列表: 12345,67890,13579
```

### 自定义脚本

可以通过Python脚本实现自动化操作：

```python
#!/usr/bin/env python3
# 自动执行GM操作的示例脚本

import time
from network.client import GMToolsClient

def batch_level_up():
    client = GMToolsClient()
    client.connect()

    player_ids = ["12345", "67890", "13579"]
    for player_id in player_ids:
        data = {'player_id': player_id, 'level': 100}
        client.send(seq_no=1, command="SET_LEVEL", data=data)
        print(f"已为角色 {player_id} 设置等级")
        time.sleep(1)  # 避免过快操作

    client.disconnect()

if __name__ == "__main__":
    batch_level_up()
```

### 日志记录

启用详细日志：

```python
import logging

# 配置日志
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('gmtools.log'),
        logging.StreamHandler()
    ]
)

# 使用日志
logger = logging.getLogger('GMTools')
logger.info("程序启动")
logger.debug("发送数据包")
```

### 扩展开发

创建自定义模块：

```python
from modules.base_module import BaseModule

class CustomModule(BaseModule):
    def init_ui(self):
        self.setWindowTitle("自定义模块")

        # 在这里添加你的UI组件
        # 实现你的功能逻辑

# 在主窗口中注册
from ui.main_window import MainWindow
MainWindow.available_modules["自定义模块"] = CustomModule
```

## 资源链接

- 📖 [完整项目文档](PROJECT_DOCUMENTATION.md)
- 🔧 [API参考手册](API_REFERENCE.md)
- 🐛 [问题反馈](https://github.com/your-repo/issues)
- 💬 [技术讨论](https://github.com/your-repo/discussions)

## 技术支持

如需帮助，请：

1. 查看本文档的常见问题部分
2. 搜索已有的[Issues](https://github.com/your-repo/issues)
3. 创建新的Issue描述问题
4. 联系维护团队

**提交Issue时请提供**：
- 操作系统信息
- Python版本
- 详细错误信息
- 重现步骤
- 相关日志

---

**快速开始版本**：v1.0
**适用版本**：GMTools Python v1.0
**最后更新**：2025-11-08
