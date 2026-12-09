"""
Practice 2: Type Casting, Base Conversions, Float Precision & Truthiness
Run: python3 q02_type_casting_and_truthiness.py
"""

from decimal import Decimal
import math


def safe_to_int(raw: str) -> int | None:
    """
    Parse strings like '42', '  -7 ', or '3.9' into an int.
    Return None if not a valid number.
    Handles the common trap where int('3.9') raises ValueError.
    """
    cleaned = raw.strip()
    if not cleaned:
        return None
    try:
        return int(cleaned)
    except ValueError:
        try:
            num = float(cleaned)
            if math.isnan(num) or math.isinf(num):
                return None
            return int(num)
        except ValueError:
            return None


def parse_with_base(text: str, base: int) -> int:
    """Convert binary/octal/hex strings (e.g. '1011', base=2) to decimal int."""
    return int(text, base)


def exact_money_total(prices: list[str]) -> Decimal:
    """Add currency amounts accurately without IEEE-754 float drift."""
    total = Decimal("0.00")
    for p in prices:
        total += Decimal(p)
    return total


def first_truthy(*candidates: object, default: object = "N/A") -> object:
    """Return the first truthy candidate, or default if all are falsy."""
    for item in candidates:
        if item:
            return item
    return default


def count_truthy(values: list[object]) -> int:
    """Count how many elements in values are truthy."""
    return sum(1 for v in values if v)


if __name__ == "__main__":
    assert safe_to_int(" 42 ") == 42
    assert safe_to_int("-7") == -7
    assert safe_to_int("3.9") == 3
    assert safe_to_int("abc") is None
    assert safe_to_int("") is None

    assert parse_with_base("1011", 2) == 11
    assert parse_with_base("ff", 16) == 255
    assert parse_with_base("77", 8) == 63

    # Float trap: 0.1 + 0.2 == 0.30000000000000004, Decimal is exact
    assert exact_money_total(["0.10", "0.20", "0.30"]) == Decimal("0.60")

    assert first_truthy("", None, 0, [], "hello", "world") == "hello"
    assert first_truthy("", 0, False, default="fallback") == "fallback"

    mixed = [0, 1, "", "0", [], [0], None, False, True, {}]
    # Truthy: 1, "0", [0], True  -> 4
    assert count_truthy(mixed) == 4

    print("All q02_type_casting_and_truthiness tests passed!")
