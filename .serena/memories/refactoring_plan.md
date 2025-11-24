# GMTools Python - 代码重构详细计划

## 📋 计划概览

**创建日期**: 2025-11-16  
**基于**: 代码质量检查报告 (CODE_QUALITY_REPORT.md)  
**目标**: 将代码质量从 4/5星 提升到 4.5/5星  
**预计总工作量**: 2-3 周  
**负责人**: 开发团队

---

## 🎯 重构目标

### 量化指标

| 指标 | 当前值 | 目标值 | 提升幅度 |
|------|--------|--------|---------|
| Pylint 评分 | 5.6/10 | 9.0+/10 | +60% |
| Flake8 问题数 | 70+ | < 10 | -85% |
| 安全问题 | 7 个 | 0 个 | -100% |
| D级复杂度函数 | 2 个 | 0 个 | -100% |
| C级复杂度函数 | 7 个 | < 3 个 | -60% |
| 测试覆盖率 | 0% | 60%+ | +60% |

### 质量目标

- ✅ **代码规范**: 完全符合 PEP 8 标准
- ✅ **异常处理**: 所有异常都有明确类型
- ✅ **函数复杂度**: 所有函数圈复杂度 < 10
- ✅ **代码可读性**: 平均函数长度 < 50 行
- ✅ **测试覆盖**: 核心功能测试覆盖率 > 60%
- ✅ **文档完善**: 所有公共 API 有文档字符串

---

## 📅 三阶段实施计划

### 🚀 第一阶段: 快速改进 (1-2 天)

**目标**: 修复所有严重问题，提升基本代码质量  
**预期提升**: Pylint 5.6 → 7.5

#### 任务清单

#### Task 1.1: 修复裸 except 语句 (优先级: 🔴 最高)
**预计时间**: 30 分钟  
**影响文件**: 2 个  
**问题数量**: 6 处

**具体位置**:
1. `network/client.py:95` - socket.close() 错误处理
2. `network/client.py:113` - socket.close() 错误处理
3. `network/client.py:121` - on_disconnect() 回调错误
4. `network/client.py:556` - __del__ 析构函数
5. `ui/login_window.py:810` - signal disconnect 错误
6. `ui/login_window.py:953` - client.disconnect() 错误

**修复模板**:
```python
# Before
try:
    self.socket.close()
except:
    pass

# After
try:
    self.socket.close()
except (OSError, AttributeError) as e:
    logger.debug(f"Socket close error: {e}")
```

**验证方式**:
```bash
flake8 network/client.py ui/login_window.py | grep "E722"
# 应该返回 0 个结果
```

---

#### Task 1.2: 规范导入顺序 (优先级: 🔴 高)
**预计时间**: 20 分钟  
**影响文件**: 3 个  

**需要修改的文件**:
1. `main.py` - 5 个导入语句需要重新排序
2. `network/client.py` - 3 个导入语句移到顶部
3. `ui/login_window.py` - 检查导入顺序

**标准顺序**:
```python
# 1. 标准库 (按字母顺序)
import os
import sys
from typing import Dict, Any, Optional

# 2. 第三方库 (按字母顺序)
import msgpack
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import QApplication

# 3. 本地模块 (按字母顺序)
from network.client import GMToolsClient
from ui.login_window import LoginWindow
```

**验证方式**:
```bash
flake8 main.py network/client.py | grep "E402"
# 应该返回 0 个结果
```

---

#### Task 1.3: 清理未使用的导入 (优先级: 🟡 中)
**预计时间**: 10 分钟  
**影响文件**: 2 个  
**问题数量**: 5 处

**需要删除的导入**:
- `main.py:17` - `from PyQt6.QtCore import Qt`
- `main.py:24` - `from ui.discord_main_window import DiscordMainWindow`
- `ui/login_window.py:31` - `QPalette, QColor`
- `ui/login_window.py:35` - `json`
- `ui/login_window.py:38` - `Optional`

**验证方式**:
```bash
flake8 main.py ui/login_window.py | grep "F401"
# 应该返回 0 个结果
```

---

#### Task 1.4: 修复 f-string 滥用 (优先级: 🟡 中)
**预计时间**: 15 分钟  
**影响文件**: 1 个  
**问题数量**: 10 处

**修复原则**: 如果字符串中没有插值变量，不要使用 f-string

```python
# Before
print(f"[Python] 开始接收数据...")

# After
print("[Python] 开始接收数据...")
```

**受影响位置**: network/client.py 行号: 186, 192, 228, 266, 294, 346, 356, 368, 375, 388

---

#### Task 1.5: 清理代码格式 (优先级: 🟢 低)
**预计时间**: 5 分钟  
**工具**: black 或 autopep8

```bash
# 安装工具
pip install black

# 自动格式化
black main.py network/ ui/ modules/

# 或使用 autopep8
pip install autopep8
autopep8 --in-place --aggressive --aggressive -r .
```

**验证方式**:
```bash
flake8 . --count --select=W291,W293,E303
# 应该显示 0 个问题
```

---

### 🎯 第二阶段: 重构优化 (3-5 天)

**目标**: 降低代码复杂度，提升可维护性  
**预期提升**: 代码复杂度降低 30-40%

#### Task 2.1: 重构 GMToolsClient._receive_loop() (优先级: 🔴 最高)
**预计时间**: 2-3 小时  
**当前复杂度**: 22 (D级)  
**目标复杂度**: < 10 (A级)

**文件**: `network/client.py:183`

**重构策略**: 提取方法 (Extract Method)

**当前问题**:
- 21 个分支判断
- 86 个语句
- 职责过多: 接收、解包、解析、回调都在一个函数

**重构方案**:
```python
# 拆分成 5 个小函数

def _receive_loop(self):
    """主接收循环 - 复杂度 < 5"""
    while not self._stop_event.is_set():
        try:
            chunk = self._receive_chunk()
            if not chunk:
                self._handle_connection_closed()
                break
            self._process_chunk(chunk)
        except Exception as e:
            self._handle_receive_error(e)
            
def _receive_chunk(self) -> bytes:
    """接收数据块 - 复杂度 < 3"""
    with self._socket_lock:
        return self.socket.recv(4096)
        
def _handle_connection_closed(self):
    """处理连接关闭 - 复杂度 < 3"""
    logger.info("Server closed connection")
    self._stop_event.set()
    if self.on_disconnect:
        self.on_disconnect()
        
def _process_chunk(self, chunk: bytes):
    """处理数据块 - 复杂度 < 5"""
    self._unpacker.feed(chunk)
    for unpacked_data in self._unpacker:
        self._handle_unpacked_data(unpacked_data)
        
def _handle_unpacked_data(self, data: Any):
    """处理解包后的数据 - 复杂度 < 5"""
    try:
        decrypted = self._decrypt_data(data)
        parsed = self._parse_response(decrypted)
        if self.on_receive:
            self.on_receive(parsed)
    except Exception as e:
        logger.error(f"Data processing error: {e}")
        
def _handle_receive_error(self, error: Exception):
    """处理接收错误 - 复杂度 < 5"""
    if isinstance(error, socket.timeout):
        logger.debug("Socket timeout, continuing...")
        return
    logger.error(f"Receive error: {error}")
    self._stop_event.set()
```

**验证方式**:
```bash
radon cc network/client.py -s | grep "_receive_loop"
# 应该显示复杂度 < 10
```

---

#### Task 2.2: 重构 PetModule.load_pet_data() (优先级: 🔴 高)
**预计时间**: 2-3 小时  
**当前复杂度**: 23 (D级)  
**目标复杂度**: < 10 (A级)

**文件**: `modules/pet_module.py:871`

**重构策略**: 提取方法 + 数据驱动

**重构方案**:
```python
def load_pet_data(self, data: Dict):
    """加载宠物数据 - 主函数 - 复杂度 < 5"""
    try:
        pet_info = self._parse_pet_info(data)
        self._update_basic_info(pet_info)
        self._update_attributes(pet_info)
        self._update_skills(pet_info)
    except KeyError as e:
        logger.error(f"Missing pet data field: {e}")
        self.show_error("数据格式错误", str(e))
        
def _parse_pet_info(self, data: Dict) -> Dict:
    """解析宠物信息 - 复杂度 < 5"""
    return {
        'id': data.get('id', ''),
        'name': data.get('name', ''),
        'level': data.get('level', 0),
        'attributes': data.get('attributes', {}),
        'skills': data.get('skills', [])
    }
    
def _update_basic_info(self, pet_info: Dict):
    """更新基本信息 - 复杂度 < 3"""
    self.pet_id_input.setText(str(pet_info['id']))
    self.pet_name_input.setText(pet_info['name'])
    self.pet_level_input.setText(str(pet_info['level']))
    
def _update_attributes(self, pet_info: Dict):
    """更新属性信息 - 复杂度 < 5"""
    attributes = pet_info['attributes']
    for field_name, input_widget in self.attribute_inputs.items():
        value = attributes.get(field_name, 0)
        input_widget.setText(str(value))
        
def _update_skills(self, pet_info: Dict):
    """更新技能信息 - 复杂度 < 5"""
    skills = pet_info['skills']
    self.skills_list.clear()
    for skill in skills:
        self.skills_list.addItem(f"{skill['name']} (Lv.{skill['level']})")
```

---

#### Task 2.3: 优化 7 个 C 级复杂度函数 (优先级: 🟡 中)
**预计时间**: 4-6 小时  
**目标**: 将复杂度从 12-20 降至 < 10

**需要优化的函数**:

| 函数 | 当前复杂度 | 文件 | 策略 |
|------|-----------|------|------|
| CharacterModule.modify_character | 20 | character_module.py:432 | 提取验证逻辑 |
| CustomAffixModule.modify_affixes | 20 | custom_affix_module.py:260 | 数据驱动 |
| PetModule.modify_pet | 16 | pet_module.py:936 | 提取方法 |
| EquipmentModule.send_ornament | 14 | equipment_module.py:881 | 简化条件 |
| PetModule.modify_mount | 14 | pet_module.py:1082 | 提取方法 |
| GMToolsClient._parse_response | 12 | client.py:331 | 策略模式 |
| EquipmentModule.send_pet_equipment | 12 | equipment_module.py:934 | 简化逻辑 |

**通用重构模式**:
```python
# Pattern 1: 提取验证逻辑
def modify_character(self):
    if not self._validate_all_inputs():
        return
    data = self._collect_character_data()
    self._send_modification(data)
    
def _validate_all_inputs(self) -> bool:
    """统一的验证逻辑"""
    validators = [
        self._validate_character_id,
        self._validate_cultivation_fields,
        self._validate_life_fields
    ]
    return all(validator() for validator in validators)

# Pattern 2: 数据驱动
FIELD_MAPPING = {
    'hp': ('气血', 'cultivation'),
    'mp': ('真气', 'cultivation'),
    # ... more fields
}

def _collect_character_data(self) -> Dict:
    """数据驱动的收集逻辑"""
    data = {}
    for field_key, (display_name, category) in FIELD_MAPPING.items():
        input_widget = self.inputs[field_key]
        data[field_key] = input_widget.text()
    return data
```

---

#### Task 2.4: 添加单元测试 (优先级: 🟡 中)
**预计时间**: 1-2 天  
**目标覆盖率**: 60%+

**测试框架**: pytest

```bash
# 安装测试工具
pip install pytest pytest-cov pytest-mock

# 创建测试目录结构
mkdir -p tests/{unit,integration}
touch tests/__init__.py
touch tests/unit/__init__.py
touch tests/integration/__init__.py
```

**测试用例优先级**:

**高优先级** (核心功能):
1. `test_gmtools_client.py` - 网络客户端测试
   - 连接/断开测试
   - 发送数据测试
   - 接收数据测试
   - 加密/解密测试
   - 重连机制测试

2. `test_dynamic_header.py` - 包头计算测试
   - 不同长度数据的包头计算
   - 边界条件测试

3. `test_base_module.py` - 基础模块测试
   - send_command 测试
   - dict_to_lua_table 转换测试

**中优先级** (UI 组件):
4. `test_login_window.py` - 登录窗口测试
   - 输入验证测试
   - 登录流程测试
   - 凭证保存/加载测试

5. `test_character_module.py` - 角色模块测试
   - 数据验证测试
   - 修改操作测试

**测试模板**:
```python
# tests/unit/test_gmtools_client.py
import pytest
from unittest.mock import Mock, patch
from network.client import GMToolsClient

class TestGMToolsClient:
    @pytest.fixture
    def client(self):
        return GMToolsClient()
        
    def test_connect_success(self, client):
        """测试连接成功"""
        with patch('socket.socket') as mock_socket:
            result = client.connect('127.0.0.1', 8080)
            assert result is True
            assert client.connected is True
            
    def test_connect_failure(self, client):
        """测试连接失败"""
        with patch('socket.socket', side_effect=OSError):
            result = client.connect('invalid', 9999)
            assert result is False
            assert client.connected is False
            
    def test_send_data(self, client):
        """测试发送数据"""
        client.connected = True
        with patch.object(client, 'socket') as mock_socket:
            result = client.send(1, "test", "account")
            assert result is True
            mock_socket.sendall.assert_called_once()
```

**运行测试**:
```bash
# 运行所有测试
pytest tests/

# 查看覆盖率
pytest --cov=network --cov=modules --cov=ui tests/
pytest --cov-report=html  # 生成 HTML 报告
```

---

### 🌟 第三阶段: 质量提升 (1 周)

**目标**: 完善文档、类型注解、工具配置  
**预期提升**: Pylint 达到 9.0+

#### Task 3.1: 添加类型注解 (优先级: 🟡 中)
**预计时间**: 2-3 天  
**覆盖范围**: 所有公共 API

**类型注解标准**:
```python
from typing import Dict, List, Optional, Tuple, Any, Callable

# 函数参数和返回值
def send(self, 
         seq_no: int, 
         content: Dict[str, Any], 
         account: str) -> bool:
    """发送数据到服务器"""
    pass

# 类属性
class GMToolsClient:
    host: str
    port: int
    socket: Optional[socket.socket]
    connected: bool
    on_connect: Optional[Callable[[], None]]
    on_disconnect: Optional[Callable[[], None]]
    on_receive: Optional[Callable[[Any], None]]
    
# 复杂类型
def parse_data(self, data: bytes) -> Tuple[int, Dict[str, Any]]:
    """解析数据"""
    pass
```

**验证方式**:
```bash
# 安装 mypy
pip install mypy

# 类型检查
mypy network/ modules/ ui/ --ignore-missing-imports
```

---

#### Task 3.2: 补充文档字符串 (优先级: 🟡 中)
**预计时间**: 2-3 天  
**文档标准**: Google Style 或 NumPy Style

**文档模板**:
```python
def send_command(self, seq_no: int, content: str) -> bool:
    """
    发送命令到游戏服务器
    
    Args:
        seq_no: 命令序号，登录为1，其他功能从2开始
        content: 命令内容，应为 Lua 表格式的字符串
        
    Returns:
        bool: 发送成功返回 True，失败返回 False
        
    Raises:
        ConnectionError: 未连接到服务器时抛出
        ValueError: content 格式不正确时抛出
        
    Example:
        >>> client.send_command(2, "{playerId=10001, gold=1000}")
        True
        
    Note:
        序号为1的命令不需要添加账号后缀
    """
    pass
```

**生成 API 文档**:
```bash
# 安装 Sphinx
pip install sphinx sphinx-rtd-theme

# 初始化文档项目
sphinx-quickstart docs

# 生成文档
cd docs
make html
```

---

#### Task 3.3: 配置开发工具 (优先级: 🟡 中)
**预计时间**: 1-2 小时

**1. Pre-commit Hook**

创建 `.pre-commit-config.yaml`:
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
        language_version: python3
        args: [--line-length=120]
        
  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=120, --extend-ignore=E203,W503]
        
  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: [--profile=black, --line-length=120]
        
  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        args: [--ignore-missing-imports]
```

安装:
```bash
pip install pre-commit
pre-commit install
pre-commit run --all-files  # 测试
```

**2. Pylint 配置**

创建 `.pylintrc`:
```ini
[MASTER]
max-line-length=120
good-names=i,j,k,ex,_,e,x,y,id
disable=
    missing-docstring,
    invalid-name,
    too-few-public-methods

[MESSAGES CONTROL]
enable=useless-suppression

[DESIGN]
max-args=5
max-attributes=10
max-branches=12
max-locals=15
max-returns=6
max-statements=50
```

**3. VS Code 配置**

创建 `.vscode/settings.json`:
```json
{
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.linting.flake8Enabled": true,
    "python.linting.mypyEnabled": true,
    "python.formatting.provider": "black",
    "python.formatting.blackArgs": ["--line-length", "120"],
    "editor.formatOnSave": true,
    "editor.rulers": [120],
    "python.testing.pytestEnabled": true,
    "python.testing.unittestEnabled": false,
    "python.linting.pylintArgs": [
        "--max-line-length=120",
        "--disable=C0111,C0103"
    ]
}
```

**4. EditorConfig**

创建 `.editorconfig`:
```ini
root = true

[*]
charset = utf-8
end_of_line = lf
insert_final_newline = true
trim_trailing_whitespace = true

[*.py]
indent_style = space
indent_size = 4
max_line_length = 120

[*.{yml,yaml}]
indent_style = space
indent_size = 2
```

---

#### Task 3.4: 持续集成配置 (优先级: 🟢 低)
**预计时间**: 2-3 小时

**GitHub Actions 配置**

创建 `.github/workflows/quality.yml`:
```yaml
name: Code Quality

on: [push, pull_request]

jobs:
  quality:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
        
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pylint flake8 pytest pytest-cov mypy black
        
    - name: Check code style with black
      run: black --check --line-length=120 .
      
    - name: Lint with flake8
      run: flake8 . --max-line-length=120 --statistics
      
    - name: Lint with pylint
      run: pylint network/ modules/ ui/ --max-line-length=120 --fail-under=8.0
      
    - name: Type check with mypy
      run: mypy network/ modules/ ui/ --ignore-missing-imports
      
    - name: Run tests with coverage
      run: |
        pytest tests/ --cov=network --cov=modules --cov=ui --cov-report=xml
        
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
```

---

## 📊 进度跟踪

### 每日检查清单

**每天提交代码前**:
- [ ] 运行 `black .` 格式化代码
- [ ] 运行 `flake8 .` 检查风格
- [ ] 运行 `pylint` 检查改动的文件
- [ ] 运行 `pytest` 确保测试通过
- [ ] 查看测试覆盖率是否提升

### 每周里程碑

**Week 1 结束**:
- [ ] 第一阶段所有任务完成
- [ ] Pylint 评分达到 7.5+
- [ ] Flake8 严重问题清零

**Week 2 结束**:
- [ ] 第二阶段所有任务完成
- [ ] 代码复杂度降低 30%+
- [ ] 测试覆盖率达到 40%+

**Week 3 结束**:
- [ ] 第三阶段所有任务完成
- [ ] Pylint 评分达到 9.0+
- [ ] 测试覆盖率达到 60%+
- [ ] 文档完善度达到 80%+

---

## 🎯 质量验收标准

### 代码质量指标

**必须达标** (否则不能合并):
- [ ] Pylint 评分 >= 8.5
- [ ] Flake8 错误数 = 0
- [ ] Bandit 安全问题 = 0
- [ ] 所有函数圈复杂度 < 15
- [ ] 核心函数圈复杂度 < 10

**期望达标**:
- [ ] Pylint 评分 >= 9.0
- [ ] 测试覆盖率 >= 60%
- [ ] 公共 API 文档覆盖率 >= 80%
- [ ] 类型注解覆盖率 >= 70%

### 功能验收标准

**回归测试**:
- [ ] 所有原有功能正常工作
- [ ] 登录功能测试通过
- [ ] 各模块操作测试通过
- [ ] 网络通信测试通过
- [ ] UI 交互测试通过

**性能要求**:
- [ ] 启动时间无明显增加
- [ ] 内存占用无明显增加
- [ ] 响应速度无明显下降

---

## 🚨 风险管理

### 潜在风险

1. **重构引入 Bug**
   - **风险等级**: 中
   - **缓解措施**: 完善单元测试，每次重构后运行测试
   - **应急方案**: 使用 Git 回滚到重构前的版本

2. **时间超期**
   - **风险等级**: 中
   - **缓解措施**: 优先完成高优先级任务
   - **应急方案**: 延后低优先级任务到下一个迭代

3. **测试覆盖不足**
   - **风险等级**: 中
   - **缓解措施**: 重点测试核心功能和重构的部分
   - **应急方案**: 手动测试补充

4. **工具兼容性问题**
   - **风险等级**: 低
   - **缓解措施**: 提前测试工具配置
   - **应急方案**: 调整工具版本或配置

### 回滚策略

**每个阶段完成后**:
1. 创建 Git Tag 标记里程碑
2. 运行完整的回归测试
3. 如果测试失败，回滚到上一个稳定版本

```bash
# 创建里程碑标签
git tag -a v1.0-refactor-phase1 -m "完成重构第一阶段"
git push origin v1.0-refactor-phase1

# 回滚到标签
git checkout v1.0-refactor-phase1
```

---

## 📚 参考资源

### 文档
- [PEP 8 - Python 代码风格指南](https://pep8.org/)
- [PEP 484 - 类型提示](https://peps.python.org/pep-0484/)
- [Google Python 风格指南](https://google.github.io/styleguide/pyguide.html)
- [重构: 改善既有代码的设计 - Martin Fowler](https://refactoring.com/)

### 工具文档
- [Pylint 文档](https://pylint.pycqa.org/)
- [Flake8 文档](https://flake8.pycqa.org/)
- [Black 文档](https://black.readthedocs.io/)
- [pytest 文档](https://docs.pytest.org/)
- [mypy 文档](https://mypy.readthedocs.io/)

### 学习资源
- [Real Python - 代码质量](https://realpython.com/python-code-quality/)
- [Clean Code in Python](https://github.com/zedr/clean-code-python)
- [Refactoring Guru - 重构技巧](https://refactoring.guru/)

---

## 🎉 完成标准

当以下所有条件满足时，重构项目视为完成:

### 量化指标
- [x] Pylint 评分 >= 9.0
- [x] Flake8 问题数 < 10
- [x] 安全问题 = 0
- [x] D 级复杂度函数 = 0
- [x] C 级复杂度函数 <= 3
- [x] 测试覆盖率 >= 60%

### 质量指标
- [x] 所有严重问题已修复
- [x] 代码符合 PEP 8 标准
- [x] 核心模块有单元测试
- [x] 公共 API 有文档字符串
- [x] 工具配置已完成
- [x] CI/CD 流程正常运行

### 验收流程
1. 开发团队自测通过
2. 代码审查通过
3. 测试团队验收通过
4. 项目负责人确认

---

**计划最后更新**: 2025-11-16  
**版本**: v1.0
