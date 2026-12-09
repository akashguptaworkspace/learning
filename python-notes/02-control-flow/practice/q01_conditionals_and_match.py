"""
Practice 1: Conditionals, Guard Clauses, Ternary & match-case (3.10+)
Run: python3 q01_conditionals_and_match.py
"""


def is_leap_year(year: int) -> bool:
    """Divisible by 4, except centuries unless divisible by 400."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def validate_checkout(cart_items: list[str], is_logged_in: bool, balance: float, total: float) -> str:
    """
    Use flat guard clauses instead of 4-level nested ifs.
    Order checks from cheapest/broadest rejection to final success.
    """
    if not is_logged_in:
        return "login_required"
    if not cart_items:
        return "empty_cart"
    if total <= 0:
        return "invalid_total"
    if balance < total:
        return "insufficient_funds"
    return "order_confirmed"


def route_command(command: list[str]) -> str:
    """
    Demonstrate structural pattern matching with sequence unpacking,
    OR patterns (|), and guard clauses (`if`).
    """
    match command:
        case ["quit" | "exit"]:
            return "Goodbye"
        case ["move", ("north" | "south" | "east" | "west") as direction]:
            return f"Moving {direction}"
        case ["repeat", count_str, word] if count_str.isdigit() and int(count_str) > 0:
            return " ".join([word] * int(count_str))
        case ["tag", first, *rest]:
            return f"Primary={first}, Extra={len(rest)}"
        case _:
            return "Invalid command"


def safe_divide_label(a: float, b: float) -> str:
    """Clean single-level ternary expression."""
    return f"{a / b:.2f}" if b != 0 else "undefined"


if __name__ == "__main__":
    assert is_leap_year(2000) is True
    assert is_leap_year(1900) is False
    assert is_leap_year(2024) is True
    assert is_leap_year(2023) is False

    assert validate_checkout(["book"], False, 100, 20) == "login_required"
    assert validate_checkout([], True, 100, 20) == "empty_cart"
    assert validate_checkout(["book"], True, 10, 20) == "insufficient_funds"
    assert validate_checkout(["book"], True, 50, 20) == "order_confirmed"

    assert route_command(["quit"]) == "Goodbye"
    assert route_command(["exit"]) == "Goodbye"
    assert route_command(["move", "north"]) == "Moving north"
    assert route_command(["repeat", "3", "hi"]) == "hi hi hi"
    assert route_command(["tag", "py", "dsa", "api"]) == "Primary=py, Extra=2"
    assert route_command(["unknown"]) == "Invalid command"

    assert safe_divide_label(10, 4) == "2.50"
    assert safe_divide_label(10, 0) == "undefined"

    print("All q01_conditionals_and_match tests passed!")
