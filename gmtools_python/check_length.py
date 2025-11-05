#!/usr/bin/env python3
import sys
sys.path.insert(0, '.')

from utils.encryptor import GMToolsEncryptor
from config.settings import SEPARATOR

# LUA版本（来自分析.txt第25行）
lua_data = '112345*-*12345do local ret={["密码"]="123456",["账号"]="a123456"} return ret end12345*-*12345'

# Python版本
python_data = f'1{SEPARATOR}do local ret={{["密码"]="123456",["账号"]="a123456"}} return ret end{SEPARATOR}'

print('=== 数据对比 ===')
print(f'LUA长度: {len(lua_data)}')
print(f'Python长度: {len(python_data)}')
print(f'差异: {len(python_data) - len(lua_data)}')

if lua_data == python_data:
    print('数据完全匹配')
else:
    print('数据不匹配')
    print(f'LUA: {lua_data}')
    print(f'Python: {python_data}')
    print()
    # 找出差异位置
    min_len = min(len(lua_data), len(python_data))
    for i in range(min_len):
        if lua_data[i] != python_data[i]:
            print(f'第一个差异在位置 {i}: LUA={repr(lua_data[i])}, Python={repr(python_data[i])}')
            break

# 加密后长度
lua_enc = GMToolsEncryptor.encrypt(lua_data)
python_enc = GMToolsEncryptor.encrypt(python_data)

print()
print('=== 加密后长度 ===')
print(f'LUA加密后: {len(lua_enc)}')
print(f'Python加密后: {len(python_enc)}')
print(f'差异: {len(python_enc) - len(lua_enc)}')
