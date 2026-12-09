"""
03. Functions & Modules — Worked Examples (Lessons 1–8)
Run: python3 01_examples.py
"""

from datetime import datetime, timezone
import math
import os
import random
import sys


def lesson_1_defining_and_calling() -> None:
    """Lesson 1: Defining functions, parameters vs arguments, implicit None."""
    print("\n--- Lesson 1: Defining & Calling Functions ---")

    def greet(name: str) -> str:
        """Return a personalized greeting."""
        return f"Hello, {name}!"

    def log_only(msg: str) -> None:
        print("Log:", msg)  # No return statement -> returns None

    print(greet("Akash"))
    result = log_only("started")
    print("Return value when no `return`:", result)


def lesson_2_function_arguments() -> None:
    """Lesson 2: Positional, keyword, default, *args, **kwargs, and unpacking."""
    print("\n--- Lesson 2: Function Arguments ---")

    def describe_order(item: str, qty: int = 1, *extras: str, **meta: object) -> str:
        return f"{qty}x {item} | extras={extras} | meta={meta}"

    print(describe_order("Laptop"))
    print(describe_order("Pizza", 2, "extra cheese", "olives", city="Pune", express=True))

    # Call-site unpacking with * and **
    args = ("Coffee", 3)
    kwargs = {"table": 5}
    print(describe_order(*args, **kwargs))


def lesson_3_return_values() -> None:
    """Lesson 3: Single return, multiple returns (tuple packing), early return."""
    print("\n--- Lesson 3: Return Values ---")

    def min_max(nums: list[int]) -> tuple[int, int]:
        return min(nums), max(nums)  # packs into a tuple automatically

    low, high = min_max([4, 9, 1, 7])
    print(f"low={low}, high={high}")


def lesson_4_scope_legb_and_closures() -> None:
    """Lesson 4: LEGB lookup order, global, nonlocal, and closures."""
    print("\n--- Lesson 4: Scope (LEGB) & Closures ---")
    x = "enclosing"

    def inner() -> str:
        # Finds x in Enclosing scope (L -> E -> G -> B)
        return x

    print("LEGB lookup found:", inner())

    def make_counter(start: int = 0):
        count = start

        def increment(step: int = 1) -> int:
            nonlocal count  # required to REBIND an enclosing variable
            count += step
            return count

        return increment

    counter = make_counter(10)
    print("Counter calls:", counter(), counter(5))


def lesson_5_lambda_functions() -> None:
    """Lesson 5: Anonymous single-expression lambdas (best as key= callbacks)."""
    print("\n--- Lesson 5: Lambda Functions ---")
    users = [("Bob", 29), ("Alice", 22), ("Charlie", 25)]
    by_age = sorted(users, key=lambda pair: pair[1])
    print("Sorted by age:", by_age)


def lesson_6_to_8_modules_and_stdlib() -> None:
    """Lessons 6–8: Standard libraries (math, random, datetime, os, sys)."""
    print("\n--- Lessons 6–8: Modules & Standard Libraries ---")
    print("math.sqrt(81):", math.sqrt(81), "| pi:", round(math.pi, 4))
    rng = random.Random(42)  # seeded RNG for reproducible results
    print("Random choice:", rng.choice(["red", "green", "blue"]))
    now_utc = datetime.now(timezone.utc)
    print("UTC timestamp:", now_utc.strftime("%Y-%m-%d %H:%M UTC"))
    print("Current dir  :", os.getcwd())
    print("sys.platform :", sys.platform)


if __name__ == "__main__":
    lesson_1_defining_and_calling()
    lesson_2_function_arguments()
    lesson_3_return_values()
    lesson_4_scope_legb_and_closures()
    lesson_5_lambda_functions()
    lesson_6_to_8_modules_and_stdlib()
