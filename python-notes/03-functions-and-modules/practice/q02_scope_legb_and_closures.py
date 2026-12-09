"""
Practice 2: Scope, LEGB Rule, UnboundLocalError & Closures
Run: python3 q02_scope_legb_and_closures.py
"""

GLOBAL_TAX = 0.10


def calculate_with_global_read(price: float) -> float:
    """Reading a global variable works without `global` keyword (LEGB: L -> E -> G -> B)."""
    return round(price * (1 + GLOBAL_TAX), 2)


def demonstrate_unbound_local_trap() -> str:
    """
    If a function assigns `x = ...` anywhere in its body, Python marks `x`
    as LOCAL for the entire function! Reading `x` before assigning raises UnboundLocalError.
    """
    x = 100

    def broken():
        # Python sees `x = x + 1` below -> treats x as local -> fails on read!
        val = x + 1  # noqa: F823
        x = val
        return x

    try:
        broken()
        return "unexpected"
    except UnboundLocalError:
        return "caught UnboundLocalError"


def make_multiplier(factor: int):
    """Closure factory: returned function remembers `factor` from enclosing scope."""
    def multiply(value: int) -> int:
        return value * factor
    return multiply


def make_rate_limiter(max_calls: int):
    """
    Closure using `nonlocal` to maintain private state across calls
    without needing a class or global variable.
    """
    remaining = max_calls

    def allow_request() -> bool:
        nonlocal remaining
        if remaining <= 0:
            return False
        remaining -= 1
        return True

    return allow_request


def build_clean_multipliers(n: int):
    """Avoid late-binding closure bug in loops via default argument `i=i`."""
    return [lambda x, i=i: x * i for i in range(n)]


if __name__ == "__main__":
    assert calculate_with_global_read(200) == 220.0
    assert demonstrate_unbound_local_trap() == "caught UnboundLocalError"

    times3 = make_multiplier(3)
    times5 = make_multiplier(5)
    assert times3(10) == 30 and times5(10) == 50

    allow = make_rate_limiter(2)
    assert allow() is True
    assert allow() is True
    assert allow() is False

    mults = build_clean_multipliers(4)
    assert [fn(10) for fn in mults] == [0, 10, 20, 30]

    print("All q02_scope_legb_and_closures tests passed!")
