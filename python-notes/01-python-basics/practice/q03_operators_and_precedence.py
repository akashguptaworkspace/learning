"""
Practice 3: Operators, Precedence, Short-Circuiting & Bitwise Tricks
Run: python3 q03_operators_and_precedence.py
"""


def split_seconds(total_seconds: int) -> tuple[int, int, int]:
    """Convert total_seconds into (hours, minutes, seconds) using divmod."""
    hours, rem = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    return hours, minutes, seconds


def positive_wrap_index(index: int, length: int) -> int:
    """
    Demonstrate why Python's % operator always returns [0, length - 1]
    for positive length even when index is negative.
    """
    if length <= 0:
        raise ValueError("length must be positive")
    return index % length


def grade_score(score: int) -> str:
    """Use Python chained comparisons cleanly."""
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100")
    if 90 <= score <= 100:
        return "A"
    if 75 <= score < 90:
        return "B"
    if 50 <= score < 75:
        return "C"
    return "F"


def is_even_bitwise(n: int) -> bool:
    """Check parity using bitwise AND (& 1)."""
    return (n & 1) == 0


def is_power_of_two(n: int) -> bool:
    """Classic bit trick: powers of 2 have exactly one set bit."""
    return n > 0 and (n & (n - 1)) == 0


def single_unique_number(nums: list[int]) -> int:
    """
    Given a non-empty list where every element appears twice except one,
    find the unique element in O(n) time and O(1) space using XOR (^).
    """
    result = 0
    for n in nums:
        result ^= n
    return result


if __name__ == "__main__":
    assert split_seconds(3665) == (1, 1, 5)
    assert positive_wrap_index(-1, 5) == 4
    assert positive_wrap_index(-6, 5) == 4

    # Precedence & associativity verification
    assert -3 ** 2 == -9
    assert (-3) ** 2 == 9
    assert 2 ** 3 ** 2 == 512

    # Short-circuit evaluation values
    assert (0 or 42) == 42
    assert (10 and 20) == 20
    assert ("" and "ignored") == ""

    assert grade_score(95) == "A"
    assert grade_score(80) == "B"
    assert grade_score(50) == "C"
    assert grade_score(49) == "F"

    assert is_even_bitwise(14) is True
    assert is_even_bitwise(15) is False
    assert is_power_of_two(1) is True
    assert is_power_of_two(16) is True
    assert is_power_of_two(18) is False
    assert is_power_of_two(0) is False

    assert single_unique_number([4, 1, 2, 1, 2]) == 4

    print("All q03_operators_and_precedence tests passed!")
