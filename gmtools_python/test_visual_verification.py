#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Visual Verification Script for Discord-themed Login Window
Run this to verify the login window design matches the specification
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtCore import Qt

def run_visual_verification():
    """Run visual verification of the login window"""
    app = QApplication(sys.argv)

    # Import the login window
    from ui.login_window import LoginWindow

    # Create the window
    window = LoginWindow()

    # Display verification checklist
    print("\n" + "=" * 70)
    print("  LOGIN WINDOW VISUAL VERIFICATION CHECKLIST")
    print("=" * 70)
    print("\nWindow Properties:")
    print(f"  ✓ Window is frameless: {bool(window.windowFlags() & Qt.WindowType.FramelessWindowHint)}")
    print(f"  ✓ Window is translucent: {window.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)}")
    print(f"  ✓ Window size: {window.size().width()}x{window.size().height()} (expected: 426x326)")

    print("\nUI Components:")
    print(f"  ✓ Has custom title bar: {hasattr(window, 'title_bar')}")
    print(f"  ✓ Has icon input (account): {hasattr(window, 'account_input')}")
    print(f"  ✓ Has password input: {hasattr(window, 'password_input')}")
    print(f"  ✓ Has animated login button: {hasattr(window, 'login_btn')}")
    print(f"  ✓ Has 'Remember Password' checkbox: {hasattr(window, 'remember_cb')}")
    print(f"  ✓ Has 'Auto Login' checkbox: {hasattr(window, 'auto_login_cb')}")
    print(f"  ✓ Has status label: {hasattr(window, 'status_label')}")

    print("\nDiscord Theme Colors:")
    from ui.theme import DiscordTheme
    print(f"  ✓ Primary background: {DiscordTheme.BACKGROUND_PRIMARY} (#2f3136)")
    print(f"  ✓ Accent color: {DiscordTheme.ACCENT} (#5865F2)")
    print(f"  ✓ Text normal: {DiscordTheme.TEXT_NORMAL} (#dcddde)")
    print(f"  ✓ Error color: {DiscordTheme.ERROR} (#ed4245)")
    print(f"  ✓ Success color: {DiscordTheme.SUCCESS} (#3ba55c)")

    print("\nAnimations:")
    print(f"  ✓ Has fade-in animation: {hasattr(window, 'fade_in_animation')}")

    print("\n" + "=" * 70)
    print("  VISUAL VERIFICATION ITEMS (Manual Check Required)")
    print("=" * 70)
    print("""
When the window appears, please verify:

Window Appearance:
  □ Window has rounded corners (12px)
  □ Custom title bar at top (40px height)
  □ Title bar has GMTools - 登录 text
  □ Title bar has minimize (—) and close (×) buttons
  □ Window background is dark gray (#2f3136)

Content Area:
  □ Welcome message: "欢迎回来！" (large text, bold)
  □ Subtitle: "很高兴再次见到您！" (smaller muted text)
  □ Account input has user icon (👤) on the left
  □ Password input has lock icon (🔒) on the left
  □ Password input has eye toggle (👁/🙈) on the right
  □ "记住密码" checkbox is present
  □ "自动登录" checkbox is present
  □ Login button is purple (#5865F2), 255x44px
  □ Status indicator at bottom (initially red)

Color Scheme:
  □ All backgrounds use Discord colors
  □ Text is light gray (#dcddde)
  □ Input fields have dark background (#202225)
  □ Button hover effects work (darker purple on hover)
  □ Checkbox hover effects work (purple border on hover)

Interactions:
  □ Clicking minimize button minimizes window
  □ Clicking close button closes window
  □ Clicking eye icon toggles password visibility
  □ Checkboxes can be checked/unchecked
  □ Enter key in password field triggers login
  □ Window shows fade-in animation on startup
  □ Dragging the title bar moves the window

Login Flow (when connected to server):
  □ Clicking login button shows "登录中..." with animation
  □ Status updates to blue (info), green (success), or red (error)
  □ Successful login opens main window

If any item is missing or looks incorrect, please review the implementation.
    """)

    print("\n" + "=" * 70)
    print("  Launching login window...")
    print("=" * 70 + "\n")

    # Show the window
    window.show()

    # Run the application
    sys.exit(app.exec())


if __name__ == "__main__":
    run_visual_verification()
