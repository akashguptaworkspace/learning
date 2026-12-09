"""
01. Python Basics — Worked Examples (Lessons 1–8)
Run: python3 01_examples.py
"""

import dis
import math
import sys
from decimal import Decimal


def lesson_1_python_execution() -> None:
    """Lesson 1: Bytecode compilation & CPython VM."""
    print("\n--- Lesson 1: Execution & Bytecode ---")
    print("Python version:", sys.version.split()[0])
    print("Executable    :", sys.executable)

    def add(a: int, b: int) -> int:
        return a + b

    print("Bytecode for add(a, b):")
    dis.dis(add)


def lesson_2_and_3_syntax_and_docstrings() -> None:
    """Lessons 2–3: Syntax, indentation, docstrings, __name__."""
    print("\n--- Lessons 2–3: Syntax & Docstrings ---")
    # Implicit line continuation inside (), [], {} is preferred over '\'
    total = (
        10
        + 20
        + 30
    )
    print("Total:", total)
    print("Docstring:", lesson_2_and_3_syntax_and_docstrings.__doc__)
    print("Module __name__:", __name__)


def lesson_4_variables_and_references() -> None:
    """Lesson 4: Variables are object references (names bound to objects)."""
    print("\n--- Lesson 4: Variables & References ---")
    a = [1, 2]
    b = a  # Both names reference the SAME list object
    b.append(3)
    print("a after b.append(3):", a, "| a is b:", a is b, "| id:", id(a))

    # Swapping without temp variable (tuple packing & unpacking)
    x, y = 10, 20
    x, y = y, x
    print(f"After swap: x={x}, y={y}")


def lesson_5_builtin_data_types() -> None:
    """Lesson 5: Built-in data types & subtle behaviours."""
    print("\n--- Lesson 5: Built-in Data Types ---")
    # Arbitrary-precision integers
    huge = 2 ** 100
    print("2**100 =", huge, "| type:", type(huge).__name__)

    # IEEE-754 float precision trap vs Decimal
    print("0.1 + 0.2 == 0.3 ->", 0.1 + 0.2 == 0.3, f"({0.1 + 0.2:.17f})")
    print("math.isclose     ->", math.isclose(0.1 + 0.2, 0.3))
    print("Decimal exact    ->", Decimal("0.1") + Decimal("0.2") == Decimal("0.3"))

    # bool is a subclass of int
    print("issubclass(bool, int):", issubclass(bool, int))
    print("True + True + False  :", True + True + False)

    # bytes (immutable) vs bytearray (mutable)
    text = "Python 🐍"
    encoded = text.encode("utf-8")
    print("UTF-8 bytes:", encoded, "| decoded:", encoded.decode("utf-8"))


def lesson_6_casting_and_truthiness() -> None:
    """Lesson 6: Type conversion & truthiness."""
    print("\n--- Lesson 6: Casting & Truthiness ---")
    print("int('1010', 2):", int("1010", 2))
    print("int('ff', 16) :", int("ff", 16))
    print("int(float('3.99')):", int(float("3.99")))  # truncates toward 0

    falsy_values = [False, 0, 0.0, 0j, "", [], (), {}, set(), None]
    print("All falsy? ->", all(not v for v in falsy_values))


def lesson_7_operators() -> None:
    """Lesson 7: Arithmetic, precedence, short-circuiting, chained comparisons."""
    print("\n--- Lesson 7: Operators ---")
    # Floor division rounds toward -infinity; modulo matches divisor sign
    print("-7 // 2 =", -7 // 2, "| -7 % 2 =", -7 % 2)
    print("-7 // 3 =", -7 // 3, "| -7 % 3 =", -7 % 3)

    # Precedence & associativity traps
    print("-3 ** 2   =", -3 ** 2)     # -(3**2) = -9
    print("2 ** 3 ** 2 =", 2 ** 3 ** 2)  # 2 ** (3**2) = 512

    # Short-circuiting returns the deciding operand, not necessarily bool
    print("'' or 'guest'  ->", "" or "guest")
    print("0 and 99       ->", 0 and 99)
    print("10 and 20      ->", 10 and 20)

    # Chained comparison
    score = 85
    print("0 <= 85 <= 100 ->", 0 <= score <= 100)


def lesson_8_io_and_formatting() -> None:
    """Lesson 8: print() options & f-strings."""
    print("\n--- Lesson 8: I/O & Formatting ---")
    print("2026", "12", "08", sep="-", end=" | ")
    print("Same line!")

    price = 12345.678
    ratio = 0.875
    user = "Akash"
    print(f"Price: {price:,.2f} | Ratio: {ratio:.1%} | User: {user:>8}")
    print(f"Debug f-string: {price=:.2f}, {ratio=}")


if __name__ == "__main__":
    lesson_1_python_execution()
    lesson_2_and_3_syntax_and_docstrings()
    lesson_4_variables_and_references()
    lesson_5_builtin_data_types()
    lesson_6_casting_and_truthiness()
    lesson_7_operators()
    lesson_8_io_and_formatting()
