#!/usr/bin/env python3
"""
分析真实的数据包格式
"""

import sys
import os

# 添加路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.encryptor import GMToolsEncryptor
from config.settings import SEPARATOR

def analyze():
    """分析数据包格式"""
    seq_no = 1
    account = "a123456"
    password = "123456"
    content = f'do local ret={{["密码"]="{password}",["账号"]="{account}"}} return ret end'

    # 组装数据
    data = f"{seq_no}{SEPARATOR}{content}{SEPARATOR}{account}"
    print(f"原始数据长度: {len(data)}")
    print(f"原始数据: {data[:150]}...")

    # 加密
    encrypted = GMToolsEncryptor.encrypt(data)
    print(f"\n加密后长度: {len(encrypted)}")
    print(f"加密后前50字符: {encrypted[:50]}")

    # 查看分析.txt中的LUA版本数据
    lua_encrypted = "qL,de,cj,xi,qL,CO,vd,VP,XC,hY,q6,0W,qL,de,Au,CO,23,2W,es,Yx,vt,xi,Cb,j1,vt,Zu,23,Uc,vt,cK,Cb,xi,Pf,NR,vd,Wa,ET,VP,j1,hY,Cx,Wa,CO,cK,wd,xi,DT,mP,is,3C,Au,S9,qL,ab,qL,q6,23,de,Qi,hY,PW,pF,j1,hY,VP,dc,Aa,wd,S9,3C,DT,mP,is,3C,DT,Uc,qL,de,Au,CO,23,2W,u2,Zu,Au,Hu,q6,JA,dc,DG,es,q6,mP,NR,DT,Aa,Au,D2,DT,P8,mP,cK,Cb,P8,vt,DG,vd,S9,qL,ab,qL,q6,23,3C,m9,nB,XC,ab,cj,xi,qL,CO,vd,VP,"
    print(f"\nLUA加密后长度: {len(lua_encrypted)}")
    print(f"LUA加密后前50字符: {lua_encrypted[:50]}")

    print(f"\n加密数据匹配: {encrypted == lua_encrypted[:len(encrypted)]}")

    # 解密验证
    decrypted = GMToolsEncryptor.decrypt(lua_encrypted)
    print(f"\n解密后: {decrypted[:150]}...")
    print(f"解密匹配: {data == decrypted}")

if __name__ == "__main__":
    print("=" * 60)
    print("数据包格式分析")
    print("=" * 60)
    analyze()
