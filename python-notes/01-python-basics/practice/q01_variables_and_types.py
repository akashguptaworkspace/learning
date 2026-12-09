"""
Practice 1: Variables, References, Built-in Types & Identity
Run: python3 q01_variables_and_types.py
"""


def swap_without_temp(a: int, b: int) -> tuple[int, int]:
    """Swap two values using Python tuple unpacking."""
    a, b = b, a
    return a, b


def is_strictly_int(value: object) -> bool:
    """
    Return True ONLY if value is an int and NOT a bool.
    Interview trap: isinstance(True, int) is True because bool subclasses int!
    """
    return isinstance(value, int) and not isinstance(value, bool)


def classify_value(value: object) -> str:
    """
    Classify value cleanly using `is None` and `isinstance`.
    Order matters: check bool BEFORE int!
    """
    if value is None:
        return "none"
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "str"
    return "other"


def digit_sum_big_int(n: int) -> int:
    """Sum digits of an arbitrarily large integer (no 64-bit overflow in Python)."""
    return sum(int(ch) for ch in str(abs(n)))


def mutability_identity_check() -> tuple[bool, bool]:
    """
    Demonstrate rebinding (immutable) vs in-place mutation (mutable).
    Returns:
      (same_int_id_after_rebind, same_list_id_after_append)
    """
    x = 1000
    x_id_before = id(x)
    x += 1  # creates a new int object
    same_int = id(x) == x_id_before

    items = [1, 2]
    items_id_before = id(items)
    items += [3]  # mutates list in-place (__iadd__)
    same_list = id(items) == items_id_before

    return same_int, same_list


if __name__ == "__main__":
    assert swap_without_temp(3, 7) == (7, 3)

    assert is_strictly_int(42) is True
    assert is_strictly_int(True) is False
    assert is_strictly_int(False) is False
    assert is_strictly_int(42.0) is False

    assert classify_value(None) == "none"
    assert classify_value(True) == "bool"
    assert classify_value(1) == "int"
    assert classify_value(3.14) == "float"
    assert classify_value("hi") == "str"

    big = 10**50 + 123
    assert digit_sum_big_int(big) == 7

    same_int, same_list = mutability_identity_check()
    assert same_int is False
    assert same_list is True

    print("All q01_variables_and_types tests passed!")
