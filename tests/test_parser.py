import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from parser import parser

def test_parse_const():
    data = "max_speed is 120.5"
    ast = parser.parse(data)
    print(f"AST for '{data}': {ast}")
    assert ast == [('const', 'max_speed', 120.5)]
    print(" test_parse_const passed")

def test_parse_array():
    data = "{ 1.5, 2.0, 3.5 }"
    ast = parser.parse(data)
    print(f"AST for '{data}': {ast}")
    assert ast == [('array', [1.5, 2.0, 3.5])]
    print(" test_parse_array passed")

def test_parse_const_expr():
    data = "value is #[max_speed + 10]"
    ast = parser.parse(data)
    print(f"AST for '{data}': {ast}")
    assert ast[0][0] == 'const'
    assert ast[0][2][0] == 'const_expr'
    assert ast[0][2][1] == 'max_speed + 10'
    print(" test_parse_const_expr passed")

def test_parse_multiple():
    data = """width is 1920.0
height is 1080.0
resolution is #[max(width, height)]"""
    ast = parser.parse(data)
    print(f"AST for multiple statements: {ast}")
    assert len(ast) == 3
    print("test_parse_multiple passed")

if __name__ == "__main__":
    print("Running parser tests...")
    test_parse_const()
    test_parse_array()
    test_parse_const_expr()
    test_parse_multiple()
    print("\n All parser tests passed!")