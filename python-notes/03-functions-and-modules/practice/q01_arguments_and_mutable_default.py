"""
Practice 1: Function Arguments, Mutable Default Bug, *args/**kwargs, / and *
Run: python3 q01_arguments_and_mutable_default.py
"""


def append_tag_buggy(tag: str, tags: list[str] = []) -> list[str]:
    """
    ANTI-PATTERN: Default list [] is created ONCE at `def` time
    and shared across all calls that omit `tags`!
    """
    tags.append(tag)
    return tags


def append_tag_safe(tag: str, tags: list[str] | None = None) -> list[str]:
    """
    PRO PATTERN: Use `None` sentinel as default and create a fresh list inside.
    """
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


def sum_and_format(*nums: int | float, prefix: str = "Total", precision: int = 2) -> str:
    """
    *nums collects variable positional arguments as a tuple.
    `prefix` and `precision` after *nums are keyword-only parameters!
    """
    total = sum(nums)
    return f"{prefix}: {total:.{precision}f}"


def divide_strict(a: float, b: float, /, *, round_digits: int = 2) -> float:
    """
    Demonstrate `/` (positional-only before /) and `*` (keyword-only after *):
    divide_strict(10, 3, round_digits=3) -> valid
    divide_strict(a=10, b=3)             -> TypeError
    divide_strict(10, 3, 3)              -> TypeError
    """
    return round(a / b, round_digits)


def merge_configs(defaults: dict[str, object], **overrides: object) -> dict[str, object]:
    """Combine a base config dict with arbitrary keyword overrides."""
    return {**defaults, **overrides}


if __name__ == "__main__":
    # Prove the mutable default bug
    first = append_tag_buggy("py")
    second = append_tag_buggy("api")
    assert first is second and second == ["py", "api"]

    # Prove the safe None pattern isolates calls
    s1 = append_tag_safe("py")
    s2 = append_tag_safe("api")
    assert s1 == ["py"] and s2 == ["api"] and s1 is not s2

    assert sum_and_format(10, 20.5, 5, prefix="Bill") == "Bill: 35.50"
    assert divide_strict(10, 3, round_digits=3) == 3.333

    base = {"host": "localhost", "port": 8000, "debug": False}
    prod = merge_configs(base, port=443, env="prod")
    assert prod == {"host": "localhost", "port": 443, "debug": False, "env": "prod"}
    assert base["port"] == 8000  # original dict unchanged

    print("All q01_arguments_and_mutable_default tests passed!")
