"""
Practice 3: Lambda Functions, First-Class Functions & Callbacks
Run: python3 q03_lambda_and_first_class.py
"""


def sort_employees(records: list[dict[str, object]]) -> list[dict[str, object]]:
    """
    Sort employees by salary descending, then name ascending on ties,
    using a tuple-returning lambda key.
    """
    return sorted(records, key=lambda r: (-int(r["salary"]), str(r["name"])))


def apply_pipeline(value: float, steps: list) -> float:
    """Functions are first-class objects: store them in a list and apply sequentially."""
    for fn in steps:
        value = fn(value)
    return value


def dispatch_operation(op: str, a: float, b: float) -> float:
    """Dispatch table pattern: replace long if/elif chains with a dict of functions."""
    operations = {
        "add": lambda x, y: x + y,
        "sub": lambda x, y: x - y,
        "mul": lambda x, y: x * y,
        "div": lambda x, y: x / y,
    }
    if op not in operations:
        raise ValueError(f"Unsupported operation: {op}")
    return operations[op](a, b)


if __name__ == "__main__":
    staff = [
        {"name": "Zara", "salary": 90000},
        {"name": "Akash", "salary": 120000},
        {"name": "Bob", "salary": 120000},
    ]
    ranked = sort_employees(staff)
    assert [e["name"] for e in ranked] == ["Akash", "Bob", "Zara"]

    # Pipeline: add 10 -> double -> round
    res = apply_pipeline(5.25, [lambda x: x + 10, lambda x: x * 2, round])
    assert res == 30

    assert dispatch_operation("add", 7, 3) == 10
    assert dispatch_operation("mul", 7, 3) == 21

    print("All q03_lambda_and_first_class tests passed!")
