"""
Practice 4: Custom Modules + Standard Libraries (math, random, datetime, os, sys)
Run: python3 q04_custom_module_and_stdlib.py
"""

from datetime import date, timedelta
import math
import os
import random
import secrets
import sys

# Import our custom module sitting in the same folder
import my_helpers


def circle_area(radius: float) -> float:
    """Use math.pi cleanly."""
    if radius < 0:
        raise ValueError("Radius cannot be negative")
    return round(math.pi * radius * radius, 4)


def days_until(target: date, today: date) -> int:
    """Compute signed day difference using datetime.date."""
    return (target - today).days


def add_business_days(start: date, count: int) -> date:
    """Advance `start` by `count` weekdays (Mon–Fri) using timedelta."""
    current = start
    added = 0
    while added < count:
        current += timedelta(days=1)
        if current.weekday() < 5:  # 0=Mon .. 4=Fri
            added += 1
    return current


def roll_seeded_dice(seed: int, rolls: int) -> list[int]:
    """Use an isolated random.Random instance so global RNG state isn't polluted."""
    rng = random.Random(seed)
    return [rng.randint(1, 6) for _ in range(rolls)]


def generate_secure_token(nbytes: int = 16) -> str:
    """Use `secrets` (NOT `random`) for security tokens/passwords."""
    return secrets.token_hex(nbytes)


if __name__ == "__main__":
    # Custom module check
    assert my_helpers.__name__ == "my_helpers"
    assert my_helpers.slugify("  Functions & Modules ") == "functions-&-modules"
    assert my_helpers.clamp(-5, 0, 10) == 0

    # Standard library checks
    assert circle_area(2) == 12.5664
    assert days_until(date(2026, 12, 25), date(2026, 12, 8)) == 17
    assert add_business_days(date(2026, 12, 11), 1) == date(2026, 12, 14)  # Fri -> Mon

    assert roll_seeded_dice(42, 4) == roll_seeded_dice(42, 4)
    assert len(generate_secure_token(16)) == 32

    assert os.path.basename(__file__) == "q04_custom_module_and_stdlib.py"
    assert "my_helpers" in sys.modules  # Python caches imported modules in sys.modules!

    print("All q04_custom_module_and_stdlib tests passed!")
