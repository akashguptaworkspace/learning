"""
05. Advanced Topics — Worked Examples (Lessons 1–9)
Run: python3 01_examples.py
"""

from contextlib import contextmanager
from functools import wraps
import re
import sys


def lessons_1_and_2_generators_and_iterators() -> None:
    """Lazy generators (`yield`) vs lists + custom iterator (`__iter__`/`__next__`)."""
    print("\n--- Lessons 1–2: Generators & Iterators ---")
    big_list = [x * 2 for x in range(100_000)]
    big_gen = (x * 2 for x in range(100_000))
    print("List size (bytes):", sys.getsizeof(big_list))
    print("Gen  size (bytes):", sys.getsizeof(big_gen))

    class Countdown:
        def __init__(self, start: int) -> None:
            self.current = start

        def __iter__(self):
            return self

        def __next__(self) -> int:
            if self.current <= 0:
                raise StopIteration
            val = self.current
            self.current -= 1
            return val

    print("Countdown(3):", list(Countdown(3)))


def lessons_3_and_4_decorators() -> None:
    """Decorators with `functools.wraps` and parameterized decorator factory."""
    print("\n--- Lessons 3–4: Decorators ---")

    def repeat(times: int):
        def decorator(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                return [fn(*args, **kwargs) for _ in range(times)]
            return wrapper
        return decorator

    @repeat(3)
    def ping(host: str) -> str:
        """Ping a host."""
        return f"pong:{host}"

    print("Decorated call :", ping("api"))
    print("Preserved name :", ping.__name__, "| doc:", ping.__doc__)


def lesson_5_context_managers() -> None:
    """`with` statement guarantees cleanup even if an error happens."""
    print("\n--- Lesson 5: Context Managers ---")

    @contextmanager
    def managed_tag(name: str):
        print(f"<{name}>", end="")
        try:
            yield
        finally:
            print(f"</{name}>")

    with managed_tag("div"):
        print("hello", end="")
    print()


def lesson_6_regex() -> None:
    """Regular expressions: search, findall, sub, non-greedy."""
    print("\n--- Lesson 6: Regular Expressions ---")
    log = "User akash@example.com logged in from 10.0.0.5 at 15:30"
    email = re.search(r"[\w.-]+@[\w.-]+\.\w+", log)
    print("Found email:", email.group() if email else None)
    masked = re.sub(r"\d+\.\d+\.\d+\.\d+", "[IP_REDACTED]", log)
    print("Masked log :", masked)


def lessons_7_to_9_exceptions_and_internals() -> None:
    """try/except/else/finally + custom exception + refcounting."""
    print("\n--- Lessons 7–9: Exceptions & Internals ---")

    class ValidationError(Exception):
        pass

    for raw in ("42", "abc"):
        try:
            val = int(raw)
            if val < 0:
                raise ValidationError("Must be >= 0")
        except ValueError:
            print(f"  {raw!r}: except ran (not an int)")
        else:
            print(f"  {raw!r}: else ran (parsed {val})")
        finally:
            print(f"  {raw!r}: finally ALWAYS runs")

    obj = [1, 2, 3]
    print("Refcount of obj:", sys.getrefcount(obj))


if __name__ == "__main__":
    lessons_1_and_2_generators_and_iterators()
    lessons_3_and_4_decorators()
    lesson_5_context_managers()
    lesson_6_regex()
    lessons_7_to_9_exceptions_and_internals()
