import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from parser import parser
from converter import Converter


def test_converter_with_function():
    print("\n" + "=" * 60)
    print("Testing converter with max() function")
    print("=" * 60)

    data = """a is 10
b is -20
max_val is #[max(a, abs(b))]"""

    print(f"Input data:\n{data}")

    ast = parser.parse(data)
    print(f"\nAST:\n{ast}")

    converter = Converter()
    result = converter.convert(ast)

    print(f"\nConverted result: {result}")

    # max(10, abs(-20)) = max(10, 20) = 20
    expected = 20
    actual = result.get('max_val', 0)

    print(f"\nExpected max_val: {expected}")
    print(f"Actual max_val: {actual}")

    if actual == expected:
        print("✓ test_converter_with_function passed")
    else:
        print("✗ test_converter_with_function FAILED")

        print("\nManual calculation:")
        print("a = 10")
        print("b = -20")
        print("abs(b) = 20")
        print("max(a, abs(b)) = max(10, 20) = 20")

    return result


def test_converter_with_nested_functions():
    print("\n" + "=" * 60)
    print("Testing converter with nested functions")
    print("=" * 60)

    data = """x is 5
y is -15
z is #[max(x, abs(y)) + 10]"""

    print(f"Input data:\n{data}")

    ast = parser.parse(data)
    converter = Converter()
    result = converter.convert(ast)

    print(f"\nResult: {result}")

    # max(5, abs(-15)) + 10 = max(5, 15) + 10 = 15 + 10 = 25
    expected = 25
    actual = result.get('z', 0)

    print(f"\nExpected z: {expected}")
    print(f"Actual z: {actual}")

    if actual == expected:
        print("✓ test_converter_with_nested_functions passed")
    else:
        print("✗ test_converter_with_nested_functions FAILED")

    return result


if __name__ == "__main__":
    print("Running converter tests...")

    # Простой тест
    print("\n1. Simple test:")
    test_data = "max_speed is 120.5"
    ast = parser.parse(test_data)
    converter = Converter()
    result = converter.convert(ast)
    print(f"Result: {result}")

    # Тест с выражением
    print("\n2. Expression test:")
    test_data = """width is 100
height is 50
total is #[width + height]"""
    ast = parser.parse(test_data)
    converter = Converter()
    result = converter.convert(ast)
    print(f"Result: {result}")

    # Тест с функциями
    test_converter_with_function()

    # Тест с вложенными функциями
    test_converter_with_nested_functions()

    print("\n" + "=" * 60)
    print("All converter tests completed!")
    print("=" * 60)