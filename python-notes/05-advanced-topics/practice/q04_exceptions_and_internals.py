"""
Practice 4: Error Handling Order, Custom Exceptions, Chaining & Internals (GC/Refcount)
Run: python3 q04_exceptions_and_internals.py
"""

import gc
import sys


class InsufficientFundsError(Exception):
    """Custom domain exception inheriting from Exception (never BaseException)."""

    def __init__(self, balance: float, amount: float) -> None:
        self.balance = balance
        self.amount = amount
        super().__init__(f"Cannot withdraw {amount}; balance is {balance}")


def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive")
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount


def trace_try_except_else_finally(should_fail: bool) -> list[str]:
    """Prove exact execution order of try -> except/else -> finally."""
    events: list[str] = []
    try:
        events.append("try")
        if should_fail:
            raise ValueError("fail")
    except ValueError:
        events.append("except")
    else:
        events.append("else")      # runs ONLY if try succeeded without exception
    finally:
        events.append("finally")   # ALWAYS runs
    return events


def parse_config_port(raw: str) -> int:
    """Exception chaining (`raise ... from ...`) preserves root cause."""
    try:
        return int(raw)
    except ValueError as err:
        raise RuntimeError(f"Invalid port setting: {raw!r}") from err


def cyclic_gc_demo() -> int:
    """
    Reference counting alone cannot free cyclic references (A -> B -> A).
    Python's cyclic garbage collector detects and cleans them up.
    """
    class Node:
        def __init__(self) -> None:
            self.partner = None

    gc.collect()
    a, b = Node(), Node()
    a.partner = b
    b.partner = a
    del a, b
    return gc.collect()  # returns >= 2 unreachable objects collected


if __name__ == "__main__":
    assert withdraw(100.0, 40.0) == 60.0
    try:
        withdraw(50.0, 120.0)
        assert False, "Expected InsufficientFundsError"
    except InsufficientFundsError as exc:
        assert exc.balance == 50.0 and exc.amount == 120.0

    assert trace_try_except_else_finally(False) == ["try", "else", "finally"]
    assert trace_try_except_else_finally(True) == ["try", "except", "finally"]

    try:
        parse_config_port("abc")
    except RuntimeError as exc:
        assert isinstance(exc.__cause__, ValueError)

    # Check refcount + cyclic collection
    sample = [1, 2]
    assert sys.getrefcount(sample) >= 2
    assert cyclic_gc_demo() >= 2

    print("All q04_exceptions_and_internals tests passed!")
