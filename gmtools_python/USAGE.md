# GMTools Python版 - 使用指南

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行测试

```bash
python test_login.py
```

### 3. 运行程序

```bash
python main.py
```

## 测试结果

所有测试已通过：

```
测试1: 加密解密功能          [PASS] 通过
测试2: 与Lua等价性测试      [PASS] 通过
测试3: 客户端连接测试        [PASS] 通过
测试4: 登录数据包发送测试    [PASS] 通过

总计: 4/4 测试通过
All tests passed!
```

## 功能验证

1. ✅ **加密算法**: 完全匹配原始GMTools的加密流程
2. ✅ **数据包格式**: Lua代码字符串格式完全正确
3. ✅ **网络连接**: TCP连接正常工作
4. ✅ **登录发送**: 数据包成功发送到127.0.0.1:8080

## 技术特性

- Python 3.8+ 兼容
- PyQt6 现代化界面
- MessagePack 高效序列化
- 多线程网络通信
- PEP8 代码规范
- 完整错误处理

## 登录流程

```
用户输入账号密码
      ↓
UI触发登录
      ↓
封装Lua代码字符串
      ↓
自定义加密 (Base64 + 字符替换)
      ↓
MessagePack打包
      ↓
添加标头 (\x78\x01\x80\xcb)
      ↓
TCP发送到127.0.0.1:8080
```

## 下一步计划

根据需求，可以继续移植：
1. 充值操作模块 (17个功能)
2. 账号操作模块 (9个功能)
3. 角色管理模块
4. 宝宝管理模块
5. 装备定制模块
6. 游戏管理模块 (49个功能)
7. 定制宝宝/坐骑模块
8. 赠送道具模块

## 项目结构

```
gmtools_python/
├── main.py              # 主程序入口
├── test_login.py        # 测试脚本
├── requirements.txt     # 依赖列表
├── README.md           # 项目说明
├── USAGE.md            # 使用指南
├── config/             # 配置模块
├── network/            # 网络模块
├── ui/                 # UI模块
└── utils/              # 工具模块
```
