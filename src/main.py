#!/usr/bin/env python3
"""
GEI Migration Test - Main Application
用於測試 Git history 是否完整遷移
"""

def hello():
    """簡單的 hello function"""
    return "Hello from GEI Migration Test!"

def calculate(a: int, b: int) -> int:
    """加法計算"""
    return a + b

if __name__ == "__main__":
    print(hello())
    print(f"1 + 2 = {calculate(1, 2)}")
