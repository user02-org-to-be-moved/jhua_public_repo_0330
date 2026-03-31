"""測試主模組"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.main import hello, calculate

def test_hello():
    assert hello() == "Hello from GEI Migration Test!"

def test_calculate():
    assert calculate(1, 2) == 3
    assert calculate(-1, 1) == 0

if __name__ == "__main__":
    test_hello()
    test_calculate()
    print("All tests passed!")
