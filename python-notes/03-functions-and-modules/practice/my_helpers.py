"""
Custom module used by q04_custom_module_and_stdlib.py (Lesson 7).
Demonstrates __all__, helper functions, and `if __name__ == "__main__":`.
"""

__all__ = ["slugify", "clamp"]


def slugify(text: str) -> str:
    """Convert 'Hello Python World' -> 'hello-python-world'."""
    return "-".join(text.strip().lower().split())


def clamp(value: float, low: float, high: float) -> float:
    """Restrict value to [low, high]."""
    return max(low, min(value, high))


def _internal_helper() -> str:
    """Leading underscore signals private internal helper (excluded from `import *`)."""
    return "internal"


if __name__ == "__main__":
    # Runs ONLY if you execute `python3 my_helpers.py` directly, NOT when imported!
    assert slugify("  Python Basics ") == "python-basics"
    assert clamp(150, 0, 100) == 100
    print("my_helpers self-test passed! __name__ =", __name__)
