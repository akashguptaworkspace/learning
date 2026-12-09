"""
Practice 2: Decorators, functools.wraps, Decorator Arguments & Stacking Order
Run: python3 q02_decorators_and_wraps.py
"""

from functools import wraps


def memoize(fn):
    """Simple caching decorator preserving function metadata with @wraps."""
    cache: dict[tuple, object] = {}

    @wraps(fn)
    def wrapper(*args):
        if args not in cache:
            cache[args] = fn(*args)
        return cache[args]

    wrapper.cache = cache  # expose for inspection/testing
    return wrapper


def retry(max_attempts: int = 3):
    """Parameterized decorator (3 levels): retries on ValueError up to max_attempts."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            last_err: Exception | None = None
            for _ in range(max_attempts):
                try:
                    return fn(*args, **kwargs)
                except ValueError as exc:
                    last_err = exc
            assert last_err is not None
            raise last_err
        return wrapper
    return decorator


def make_bold(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        return f"<b>{fn(*args, **kwargs)}</b>"
    return wrapper


def make_italic(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        return f"<i>{fn(*args, **kwargs)}</i>"
    return wrapper


# Stacking order: @make_bold over @make_italic == make_bold(make_italic(say_hi))
@make_bold
@make_italic
def say_hi(name: str) -> str:
    """Greet someone."""
    return f"Hi {name}"


if __name__ == "__main__":
    calls = 0

    @memoize
    def square(n: int) -> int:
        """Compute square."""
        nonlocal_calls = globals()  # unused; just tracking via outer var below
        return n * n

    # Test memoize with closure counter
    call_count = 0

    @memoize
    def slow_double(n: int) -> int:
        """Double n."""
        nonlocal_holder[0] += 1
        return n * 2

    nonlocal_holder = [0]
    assert slow_double(5) == 10
    assert slow_double(5) == 10
    assert nonlocal_holder[0] == 1  # computed only once!
    assert slow_double.__name__ == "slow_double"
    assert slow_double.__doc__ == "Double n."

    attempts = 0

    @retry(max_attempts=3)
    def flaky() -> str:
        nonlocal_attempts[0] += 1
        if nonlocal_attempts[0] < 3:
            raise ValueError("temporary failure")
        return "ok"

    nonlocal_attempts = [0]
    assert flaky() == "ok" and nonlocal_attempts[0] == 3

    assert say_hi("Akash") == "<b><i>Hi Akash</i></b>"
    assert say_hi.__name__ == "say_hi"

    print("All q02_decorators_and_wraps tests passed!")
