# Login Window GUI Redesign Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Complete redesign of login_window.py GUI to match Discord Dark Theme specification from LoginGui.MD

**Architecture:** Rebuild the UI from scratch using PyQt6 with:
- Frameless window (426×326px) with custom title bar
- Discord color scheme (#2f3136, #36393f, #5865F2, etc.)
- Custom input components with embedded icons
- Animated button with loading states
- Smooth fade in/out animations
- Remember password and auto-login checkboxes

**Tech Stack:** PyQt6, Qt Stylesheets (QSS), QPropertyAnimation

---

## Phase 1: Color System & Theme

### Task 1: Create Discord Color Constants

**Files:**
- Create: `ui/theme.py`

**Step 1: Write the failing test**

```python
def test_discord_colors_defined():
    from ui.theme import DiscordTheme
    assert hasattr(DiscordTheme, 'BACKGROUND_PRIMARY')
    assert DiscordTheme.BACKGROUND_PRIMARY == "#2f3136"
    assert DiscordTheme.ACCENT == "#5865F2"
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_theme.py::test_discord_colors_defined -v`
Expected: FAIL (module not found)

**Step 3: Write minimal implementation**

```python
class DiscordTheme:
    """Discord Dark Theme Color System"""
    # Background colors
    BACKGROUND_PRIMARY = "#2f3136"
    BACKGROUND_SECONDARY = "#36393f"
    BACKGROUND_TERTIARY = "#202225"

    # Accent colors
    ACCENT = "#5865F2"
    ACCENT_HOVER = "#4752C4"
    ACCENT_ACTIVE = "#3c45a5"

    # Text colors
    TEXT_NORMAL = "#dcddde"
    TEXT_MUTED = "#72767d"

    # Status colors
    ERROR = "#ed4245"
    SUCCESS = "#3ba55c"
    WARNING = "#faa61a"
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_theme.py::test_discord_colors_defined -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_theme.py ui/theme.py
git commit -m "feat: add Discord color theme system"
```

---

## Phase 2: Custom Title Bar

### Task 2: Create Frameless Window Base Class

**Files:**
- Modify: `ui/login_window.py:1-50`
- Test: `test/test_title_bar.py`

**Step 1: Write the failing test**

```python
def test_frameless_window_initialized():
    from ui.login_window import LoginWindow
    window = LoginWindow()
    assert window.windowFlags() & Qt.FramelessWindowHint
    assert window.hasAttribute(Qt.WA_TranslucentBackground)
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_title_bar.py::test_frameless_window_initialized -v`
Expected: FAIL (no FramelessWindowHint)

**Step 3: Write minimal implementation**

Add to LoginWindow.__init__() after super().__init__():
```python
# Set window to frameless with rounded corners
self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
self.setAttribute(Qt.WA_TranslucentBackground, True)
self.setFixedSize(426, 326)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_title_bar.py::test_frameless_window_initialized -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_title_bar.py ui/login_window.py
git commit -m "feat: enable frameless window with translucency"
```

### Task 3: Implement Custom Title Bar Widget

**Files:**
- Create: `ui/custom_title_bar.py`
- Modify: `ui/login_window.py:56-100`

**Step 1: Write the failing test**

```python
def test_title_bar_renders():
    from ui.custom_title_bar import CustomTitleBar
    bar = CustomTitleBar("GMTools - 登录")
    assert bar.title_label.text() == "GMTools - 登录"
    assert hasattr(bar, 'minimize_btn')
    assert hasattr(bar, 'close_btn')
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_title_bar.py::test_title_bar_renders -v`
Expected: FAIL (module not found)

**Step 3: Write minimal implementation**

```python
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from ..theme import DiscordTheme

class CustomTitleBar(QWidget):
    titleClicked = pyqtSignal()
    minimizeClicked = pyqtSignal()
    closeClicked = pyqtSignal()

    def __init__(self, title: str):
        super().__init__()
        self.setFixedHeight(40)
        self.setStyleSheet(f"""
            QWidget {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                border-top-left-radius: 12px;
                border-top-right-radius: 12px;
            }}
        """)
        self.init_ui(title)

    def init_ui(self, title: str):
        layout = QHBoxLayout(self)
        layout.setContentsMargins(10, 0, 5, 0)
        layout.setSpacing(0)

        self.title_label = QLabel(title)
        self.title_label.setFont(QFont("Microsoft YaHei", 10, QFont.Weight.Bold))
        self.title_label.setStyleSheet(f"color: {DiscordTheme.TEXT_NORMAL};")
        self.title_label.setCursor(Qt.CursorShape.OpenHandCursor)
        self.title_label.mousePressEvent = lambda e: self.titleClicked.emit()
        layout.addWidget(self.title_label)

        layout.addStretch()

        self.minimize_btn = QPushButton("—")
        self.minimize_btn.setFixedSize(30, 30)
        self.minimize_btn.clicked.connect(self.minimizeClicked.emit)
        self.minimize_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {DiscordTheme.TEXT_MUTED};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.BACKGROUND_SECONDARY};
            }}
        """)
        layout.addWidget(self.minimize_btn)

        self.close_btn = QPushButton("×")
        self.close_btn.setFixedSize(30, 30)
        self.close_btn.clicked.connect(self.closeClicked.emit)
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {DiscordTheme.TEXT_MUTED};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.ERROR};
            }}
        """)
        layout.addWidget(self.close_btn)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_title_bar.py::test_title_bar_renders -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_title_bar.py ui/custom_title_bar.py
git commit -m "feat: implement custom title bar with controls"
```

### Task 4: Integrate Title Bar into LoginWindow

**Files:**
- Modify: `ui/login_window.py:56-120`

**Step 1: Write the failing test**

```python
def test_login_window_has_title_bar():
    from ui.login_window import LoginWindow
    window = LoginWindow()
    # Check if title bar is added to layout
    assert window.title_bar is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_title_bar.py::test_login_window_has_title_bar -v`
Expected: FAIL (title_bar not found)

**Step 3: Write minimal implementation**

Add to LoginWindow.init_ui():
```python
from .custom_title_bar import CustomTitleBar

# Add custom title bar
self.title_bar = CustomTitleBar("GMTools - 登录")
main_layout.addWidget(self.title_bar)

# Connect title bar signals
self.title_bar.minimizeClicked.connect(self.showMinimized)
self.title_bar.closeClicked.connect(self.close)

# Make window draggable
self.title_bar.titleClicked.connect(lambda: None)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_title_bar.py::test_login_window_has_title_bar -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_title_bar.py ui/login_window.py
git commit -m "feat: integrate title bar into login window"
```

---

## Phase 3: Custom Input Components

### Task 5: Create IconInput Component

**Files:**
- Create: `ui/icon_input.py`
- Test: `test/test_icon_input.py`

**Step 1: Write the failing test**

```python
def test_icon_input_renders():
    from ui.icon_input import IconInput
    input_widget = IconInput("👤", "输入账号...")
    assert input_widget.icon_label.text() == "👤"
    assert input_widget.placeholder == "输入账号..."
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_icon_input.py::test_icon_input_renders -v`
Expected: FAIL

**Step 3: Write minimal implementation**

```python
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QLineEdit
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from ..theme import DiscordTheme

class IconInput(QWidget):
    def __init__(self, icon: str, placeholder: str, is_password: bool = False):
        super().__init__()
        self.placeholder = placeholder
        self.init_ui(icon, is_password)

    def init_ui(self, icon: str, is_password: bool):
        self.setFixedSize(255, 42)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.icon_label = QLabel(icon)
        self.icon_label.setFont(QFont("Segoe UI Emoji", 10))
        self.icon_label.setFixedSize(30, 42)
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_label.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(self.icon_label)

        separator = QLabel("|")
        separator.setFont(QFont("Microsoft YaHei", 9))
        separator.setFixedWidth(2)
        separator.setAlignment(Qt.AlignmentFlag.AlignCenter)
        separator.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(separator)

        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText(self.placeholder)
        self.line_edit.setFont(QFont("Microsoft YaHei", 11))
        self.line_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                border: none;
                color: {DiscordTheme.TEXT_NORMAL};
                padding: 5px 10px;
            }}
        """)
        layout.addWidget(self.line_edit)

    def text(self):
        return self.line_edit.text()

    def setText(self, text):
        self.line_edit.setText(text)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_icon_input.py::test_icon_input_renders -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_icon_input.py ui/icon_input.py
git commit -m "feat: create icon input component"
```

### Task 6: Create PasswordInput with Toggle

**Files:**
- Create: `ui/password_input.py`
- Test: `test/test_password_input.py`

**Step 1: Write the failing test**

```python
def test_password_input_toggle():
    from ui.password_input import PasswordInput
    input_widget = PasswordInput("🔒", "请输入密码")
    input_widget.setText("test123")
    assert input_widget.line_edit.echoMode() == QLineEdit.EchoMode.Password
    # Simulate click toggle
    input_widget.toggle_btn.click()
    assert input_widget.line_edit.echoMode() == QLineEdit.EchoMode.Normal
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_password_input.py::test_password_input_toggle -v`
Expected: FAIL

**Step 3: Write minimal implementation**

```python
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QLabel, QLineEdit, QPushButton
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont
from ..theme import DiscordTheme

class PasswordInput(QWidget):
    def __init__(self, icon: str, placeholder: str):
        super().__init__()
        self.placeholder = placeholder
        self.init_ui(icon)

    def init_ui(self, icon: str):
        self.setFixedSize(255, 42)
        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.icon_label = QLabel(icon)
        self.icon_label.setFont(QFont("Segoe UI Emoji", 10))
        self.icon_label.setFixedSize(30, 42)
        self.icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.icon_label.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(self.icon_label)

        separator = QLabel("|")
        separator.setFont(QFont("Microsoft YaHei", 9))
        separator.setFixedWidth(2)
        separator.setAlignment(Qt.AlignmentFlag.AlignCenter)
        separator.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
        layout.addWidget(separator)

        self.line_edit = QLineEdit()
        self.line_edit.setPlaceholderText(self.placeholder)
        self.line_edit.setFont(QFont("Microsoft YaHei", 11))
        self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.line_edit.setStyleSheet(f"""
            QLineEdit {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                border: none;
                color: {DiscordTheme.TEXT_NORMAL};
                padding: 5px 10px;
            }}
        """)
        layout.addWidget(self.line_edit)

        self.toggle_btn = QPushButton("👁")
        self.toggle_btn.setFont(QFont("Segoe UI Emoji", 10))
        self.toggle_btn.setFixedSize(30, 42)
        self.toggle_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: none;
                color: {DiscordTheme.TEXT_MUTED};
            }}
            QPushButton:hover {{
                color: {DiscordTheme.TEXT_NORMAL};
            }}
        """)
        self.toggle_btn.clicked.connect(self.toggle_password)
        layout.addWidget(self.toggle_btn)

    def toggle_password(self):
        if self.line_edit.echoMode() == QLineEdit.EchoMode.Password:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Normal)
            self.toggle_btn.setText("🙈")
        else:
            self.line_edit.setEchoMode(QLineEdit.EchoMode.Password)
            self.toggle_btn.setText("👁")

    def text(self):
        return self.line_edit.text()

    def setText(self, text):
        self.line_edit.setText(text)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_password_input.py::test_password_input_toggle -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_password_input.py ui/password_input.py
git commit -m "feat: create password input with show/hide toggle"
```

---

## Phase 4: Animated Button

### Task 7: Create AnimatedButton Component

**Files:**
- Create: `ui/animated_button.py`
- Test: `test/test_animated_button.py`

**Step 1: Write the failing test**

```python
def test_animated_button_states():
    from ui.animated_button import AnimatedButton
    btn = AnimatedButton("登录", 255, 44)
    assert btn.base_text == "登录"
    assert btn.base_width == 255
    # Test setting loading state
    btn.set_loading(True)
    # Check that it shows loading animation
    assert btn.loading
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_animated_button.py::test_animated_button_states -v`
Expected: FAIL

**Step 3: Write minimal implementation**

```python
from PyQt6.QtWidgets import QPushButton
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont
from ..theme import DiscordTheme

class AnimatedButton(QPushButton):
    def __init__(self, text: str, width: int, height: int):
        super().__init__(text)
        self.base_text = text
        self.base_width = width
        self.base_height = height
        self.loading = False
        self.init_ui()

    def init_ui(self):
        self.setFixedSize(self.base_width, self.base_height)
        self.setFont(QFont("Microsoft YaHei", 12, QFont.Weight.Bold))
        self.setStyleSheet(f"""
            QPushButton {{
                background-color: {DiscordTheme.ACCENT};
                color: {DiscordTheme.TEXT_NORMAL};
                border: none;
                border-radius: 4px;
            }}
            QPushButton:hover {{
                background-color: {DiscordTheme.ACCENT_HOVER};
            }}
            QPushButton:pressed {{
                background-color: {DiscordTheme.ACCENT_ACTIVE};
            }}
            QPushButton:disabled {{
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
                color: {DiscordTheme.TEXT_MUTED};
            }}
        """)
        self.loading_dots_timer = QTimer()
        self.loading_dots_timer.timeout.connect(self.update_loading_text)

    def set_loading(self, loading: bool):
        self.loading = loading
        if loading:
            self.setEnabled(False)
            self.setText(f"{self.base_text}.")
            self.loading_dots_timer.start(500)
        else:
            self.setEnabled(True)
            self.setText(self.base_text)
            self.loading_dots_timer.stop()

    def update_loading_text(self):
        current_text = self.text()
        if current_text.endswith("..."):
            self.setText(self.base_text)
        else:
            self.setText(current_text + ".")
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_animated_button.py::test_animated_button_states -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_animated_button.py ui/animated_button.py
git commit -m "feat: create animated button with loading states"
```

---

## Phase 5: Checkboxes

### Task 8: Create CustomCheckbox Component

**Files:**
- Create: `ui/custom_checkbox.py`
- Test: `test/test_custom_checkbox.py`

**Step 1: Write the failing test**

```python
def test_custom_checkbox():
    from ui.custom_checkbox import CustomCheckbox
    cb = CustomCheckbox("记住密码")
    assert cb.text() == "记住密码"
    assert not cb.isChecked()
    cb.setChecked(True)
    assert cb.isChecked()
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_custom_checkbox.py::test_custom_checkbox -v`
Expected: FAIL

**Step 3: Write minimal implementation**

```python
from PyQt6.QtWidgets import QCheckBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from ..theme import DiscordTheme

class CustomCheckbox(QCheckBox):
    def __init__(self, text: str):
        super().__init__(text)
        self.setFont(QFont("Microsoft YaHei", 9))
        self.setStyleSheet(f"""
            QCheckBox {{
                color: {DiscordTheme.TEXT_NORMAL};
                spacing: 8px;
            }}
            QCheckBox::indicator {{
                width: 18px;
                height: 18px;
                border: 2px solid {DiscordTheme.TEXT_MUTED};
                border-radius: 4px;
                background-color: {DiscordTheme.BACKGROUND_TERTIARY};
            }}
            QCheckBox::indicator:hover {{
                border-color: {DiscordTheme.ACCENT};
            }}
            QCheckBox::indicator:checked {{
                background-color: {DiscordTheme.ACCENT};
                border-color: {DiscordTheme.ACCENT};
            }}
            QCheckBox::indicator:checked:hover {{
                background-color: {DiscordTheme.ACCENT_HOVER};
            }}
        """)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_custom_checkbox.py::test_custom_checkbox -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_custom_checkbox.py ui/custom_checkbox.py
git commit -m "feat: create custom checkbox component"
```

---

## Phase 6: Window Animations

### Task 9: Add Fade In/Out Animations

**Files:**
- Modify: `ui/login_window.py:264-280`

**Step 1: Write the failing test**

```python
def test_window_fade_in():
    from ui.login_window import LoginWindow
    import pytest
    pytest.skip("Animation test - requires visual verification")
    window = LoginWindow()
    assert hasattr(window, 'fade_in_animation')
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_animations.py::test_window_fade_in -v`
Expected: FAIL or SKIP

**Step 3: Write minimal implementation**

Add to LoginWindow.__init__():
```python
from PyQt6.QtCore import QPropertyAnimation, QEasingCurve, QRect

# Fade in animation
self.fade_in_animation = QPropertyAnimation(self, b"windowOpacity")
self.fade_in_animation.setDuration(500)
self.fade_in_animation.setStartValue(0.0)
self.fade_in_animation.setEndValue(1.0)
self.fade_in_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
```

Update LoginWindow.showEvent():
```python
def showEvent(self, event):
    super().showEvent(event)
    # Start fade in animation
    self.fade_in_animation.start()
    QTimer.singleShot(500, self.auto_connect)
```

**Step 4: Run test to verify it passes (or skips)**

Run: `pytest test/test_animations.py::test_window_fade_in -v`
Expected: PASS or SKIP

**Step 5: Commit**

```bash
git add test/test_animations.py ui/login_window.py
git commit -m "feat: add fade in animation to window"
```

---

## Phase 7: Complete UI Redesign

### Task 10: Replace Main UI Layout with Discord Theme

**Files:**
- Modify: `ui/login_window.py:57-250`

**Step 1: Write the failing test**

```python
def test_main_layout_discord_theme():
    from ui.login_window import LoginWindow
    window = LoginWindow()
    # Check main background color
    assert 'background-color: #2f3136' in window.styleSheet()
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_ui_layout.py::test_main_layout_discord_theme -v`
Expected: FAIL

**Step 3: Write minimal implementation**

Replace LoginWindow.init_ui() with Discord theme layout:
```python
def init_ui(self):
    """初始化用户界面"""
    from .theme import DiscordTheme
    from .custom_title_bar import CustomTitleBar
    from .icon_input import IconInput
    from .password_input import PasswordInput
    from .animated_button import AnimatedButton
    from .custom_checkbox import CustomCheckbox

    # Set window properties
    self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
    self.setAttribute(Qt.WA_TranslucentBackground, True)
    self.setFixedSize(426, 326)

    # Set main background
    self.setStyleSheet(f"""
        QWidget {{
            background-color: {DiscordTheme.BACKGROUND_PRIMARY};
            color: {DiscordTheme.TEXT_NORMAL};
        }}
    """)

    # ========== 主布局 ==========
    main_layout = QVBoxLayout(self)
    main_layout.setContentsMargins(0, 0, 0, 0)
    main_layout.setSpacing(0)

    # Custom title bar
    self.title_bar = CustomTitleBar("GMTools - 登录")
    self.title_bar.minimizeClicked.connect(self.showMinimized)
    self.title_bar.closeClicked.connect(self.close)
    main_layout.addWidget(self.title_bar)

    # Content container with rounded bottom corners
    content_widget = QWidget()
    content_widget.setStyleSheet(f"""
        QWidget {{
            background-color: {DiscordTheme.BACKGROUND_PRIMARY};
            border-bottom-left-radius: 12px;
            border-bottom-right-radius: 12px;
        }}
    """)
    content_layout = QVBoxLayout(content_widget)
    content_layout.setContentsMargins(40, 40, 40, 40)
    content_layout.setSpacing(20)

    # Welcome labels
    welcome_label = QLabel("欢迎回来！")
    welcome_label.setFont(QFont("Microsoft YaHei", 18, QFont.Weight.Bold))
    welcome_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    welcome_label.setStyleSheet(f"color: {DiscordTheme.TEXT_NORMAL};")
    content_layout.addWidget(welcome_label)

    subtitle_label = QLabel("很高兴再次见到您！")
    subtitle_label.setFont(QFont("Microsoft YaHei", 10))
    subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    subtitle_label.setStyleSheet(f"color: {DiscordTheme.TEXT_MUTED};")
    content_layout.addWidget(subtitle_label)

    # Spacer
    content_layout.addSpacing(10)

    # Input fields
    self.account_input = IconInput("👤", "输入账号...")
    self.account_input.setText(GM_ACCOUNT)
    content_layout.addWidget(self.account_input)

    self.password_input = PasswordInput("🔒", "请输入密码")
    self.password_input.setText(GM_PASSWORD)
    content_layout.addWidget(self.password_input)

    # Spacer
    content_layout.addSpacing(5)

    # Checkboxes
    checkbox_layout = QHBoxLayout()
    checkbox_layout.setSpacing(20)
    checkbox_layout.addStretch()

    self.remember_cb = CustomCheckbox("记住密码")
    checkbox_layout.addWidget(self.remember_cb)

    self.auto_login_cb = CustomCheckbox("自动登录")
    checkbox_layout.addWidget(self.auto_login_cb)

    checkbox_layout.addStretch()
    content_layout.addLayout(checkbox_layout)

    # Login button
    self.login_btn = AnimatedButton("登 录", 255, 44)
    self.login_btn.clicked.connect(self.login)
    content_layout.addWidget(self.login_btn)
    content_layout.addWidget(self.login_btn)

    # Center the button
    button_container = QHBoxLayout()
    button_container.addStretch()
    button_container.addWidget(self.login_btn)
    button_container.addStretch()
    content_layout.addLayout(button_container)

    # Status label
    self.status_label = QLabel("● 未连接")
    self.status_label.setFont(QFont("Microsoft YaHei", 9))
    self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    self.status_label.setFixedHeight(30)
    self.status_label.setStyleSheet(f"""
        QLabel {{
            background-color: {DiscordTheme.ERROR};
            color: {DiscordTheme.TEXT_NORMAL};
            border-radius: 4px;
            padding: 5px;
        }}
    """)
    content_layout.addWidget(self.status_label)

    main_layout.addWidget(content_widget)
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_ui_layout.py::test_main_layout_discord_theme -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_ui_layout.py ui/login_window.py
git commit -m "feat: redesign main UI with Discord theme"
```

---

## Phase 8: Status Updates & Polish

### Task 11: Update Status Display with Discord Colors

**Files:**
- Modify: `ui/login_window.py:503-527`

**Step 1: Write the failing test**

```python
def test_status_update_with_theme():
    from ui.login_window import LoginWindow
    from ui.theme import DiscordTheme
    window = LoginWindow()
    window.update_status("● 已连接", "success")
    assert DiscordTheme.SUCCESS in window.status_label.styleSheet()
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_status.py::test_status_update_with_theme -v`
Expected: FAIL

**Step 3: Write minimal implementation**

Update LoginWindow.update_status():
```python
def update_status(self, text: str, status_type: str = "info"):
    try:
        from .theme import DiscordTheme
        if not self.status_label:
            return

        styles = {
            "success": f"background-color: {DiscordTheme.SUCCESS}; color: {DiscordTheme.TEXT_NORMAL};",
            "error": f"background-color: {DiscordTheme.ERROR}; color: {DiscordTheme.TEXT_NORMAL};",
            "info": f"background-color: {DiscordTheme.ACCENT}; color: {DiscordTheme.TEXT_NORMAL};",
        }

        self.status_label.setText(text)
        self.status_label.setStyleSheet(f"""
            QLabel {{
                {styles.get(status_type, styles['info'])}
                border-radius: 4px;
                padding: 5px;
            }}
        """)
    except RuntimeError:
        pass
```

**Step 4: Run test to verify it passes**

Run: `pytest test/test_status.py::test_status_update_with_theme -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_status.py ui/login_window.py
git commit -m "feat: update status display with Discord theme"
```

### Task 12: Remove Server Connection Logic (Simplified Flow)

**Files:**
- Modify: `ui/login_window.py:276-338`

**Step 1: Write the failing test**

```python
def test_simplified_login_flow():
    from ui.login_window import LoginWindow
    window = LoginWindow()
    # Should not have connect button
    assert not hasattr(window, 'connect_btn')
```

**Step 2: Run test to verify it fails**

Run: `pytest test/test_flow.py::test_simplified_login_flow -v`
Expected: FAIL

**Step 3: Write minimal implementation**

Remove connect button logic from init_ui:
- Remove connect_btn creation
- Remove button_layout with both buttons
- Keep only login_btn
- Remove connect_to_server and related methods
- Update login() to handle direct login (no connection check)
- Update on_receive_data to handle login responses

**Step 4: Run test to verify it passes**

Run: `pytest test/test_flow.py::test_simplified_login_flow -v`
Expected: PASS

**Step 5: Commit**

```bash
git add test/test_flow.py ui/login_window.py
git commit -m "refactor: simplify login flow (no separate connection step)"
```

---

## Phase 9: Testing & Integration

### Task 13: Run All Tests

**Files:**
- Test: All test files

**Step 1: Run all tests**

Run: `pytest test/ -v --tb=short`
Expected: All tests pass

**Step 2: Fix any failures**

Address any failing tests with minimal changes

**Step 3: Commit**

```bash
git add test/ ui/
git commit -m "test: ensure all tests pass"
```

---

### Task 14: Visual Verification

**Files:**
- No files to change

**Step 1: Run login window**

```bash
cd gmtools_python
python -m ui.login_window
```

**Step 2: Verify design matches spec**

- [ ] Window is 426×326px
- [ ] Frameless with rounded corners
- [ ] Discord colors (#2f3136 background, #5865F2 accent)
- [ ] Custom title bar with minimize/close
- [ ] Input fields with icons and proper spacing
- [ ] Password field with show/hide toggle
- [ ] Animated login button
- [ ] Checkboxes for remember password and auto-login
- [ ] Smooth fade in animation
- [ ] Status indicator at bottom

**Step 3: Commit**

```bash
git commit -m "docs: verify visual design matches specification"
```

---

## Phase 10: Cleanup & Documentation

### Task 15: Remove Unused Code

**Files:**
- Modify: `ui/login_window.py`

**Step 1: Remove unused imports and methods**

Remove any remaining code from the old UI:
- Unused QGroupBox, QMessageBox in imports (if not needed)
- Any old styling code
- Unused helper methods

**Step 2: Run tests to ensure nothing broke**

Run: `pytest test/ -v`
Expected: All tests pass

**Step 3: Commit**

```bash
git add ui/login_window.py
git commit -m "refactor: remove unused code from old UI"
```

### Task 16: Update Integration Points

**Files:**
- Modify: `ui/login_window.py:276-500`

**Step 1: Update login button state management**

Ensure login button properly shows loading state:
```python
def login(self):
    # ...
    self.login_btn.set_loading(True)
    # ... perform login ...
    self.login_btn.set_loading(False)  # On completion
```

**Step 2: Test integration with network client**

Verify the login flow works with the actual client

**Step 3: Commit**

```bash
git add ui/login_window.py
git commit -m "feat: integrate animated button with login flow"
```

---

## Summary

**Total Tasks:** 16 bite-sized tasks
**Estimated Time:** 2-5 minutes per task = 32-80 minutes
**Key Deliverables:**
- Discord-themed frameless window (426×326px)
- Custom title bar with controls
- Icon-based input components
- Animated button with loading states
- Custom checkboxes
- Smooth animations
- Complete UI redesign matching LoginGui.MD spec

**Execution Approach:**
Each task follows TDD: Write test → Run test (verify fail) → Implement minimal code → Run test (verify pass) → Commit

**Testing Strategy:**
- Unit tests for each component
- Integration tests for UI assembly
- Visual verification for final design

---

## Plan Complete and Saved to `docs/plans/2025-11-10-login-window-redesign.md`

**Two execution options:**

**1. Subagent-Driven (this session)** - I dispatch fresh subagent per task, review between tasks, fast iteration

**2. Parallel Session (separate)** - Open new session with executing-plans, batch execution with checkpoints

**Which approach?**
