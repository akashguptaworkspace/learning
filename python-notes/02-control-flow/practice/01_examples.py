"""
02. Control Flow — Worked Examples (Lessons 1–7 + Modern Python)
Run: python3 01_examples.py
"""

import sys


def lesson_1_and_2_conditionals_and_ternary() -> None:
    """Guard clauses (flat over nested) + ternary expressions."""
    print("\n--- Lessons 1–2: Conditionals & Ternary ---")

    def access_level(is_active: bool, role: str) -> str:
        # Guard clause: exit early instead of deep nesting
        if not is_active:
            return "denied"
        if role == "admin":
            return "full"
        return "read-only"

    print("Active admin:", access_level(True, "admin"))
    print("Inactive    :", access_level(False, "admin"))

    # Ternary evaluates only the chosen branch (lazy)
    x = 10
    parity = "even" if x % 2 == 0 else "odd"
    print(f"{x} is {parity}")


def lesson_3_for_loops_range_enumerate_zip() -> None:
    """range() O(1) memory, enumerate(), and zip(strict=True)."""
    print("\n--- Lesson 3: for loops, range, enumerate, zip ---")
    big_range = range(0, 10_000_000, 2)
    print("sizeof range(10M):", sys.getsizeof(big_range), "bytes")
    print("5_000_000 in big_range:", 5_000_000 in big_range)  # O(1) check!

    names = ["Alice", "Bob", "Charlie"]
    scores = [92, 85, 97]
    for rank, (name, score) in enumerate(zip(names, scores, strict=True), start=1):
        print(f"  #{rank} {name}: {score}")


def lesson_4_and_5_while_and_loop_control() -> None:
    """break, continue, pass, and the for-else ('no-break') clause."""
    print("\n--- Lessons 4–5: while, break/continue/pass, for-else ---")

    # for-else: else runs ONLY if loop completes without hitting `break`
    for target in (4, 7):
        for n in [1, 3, 5, 7, 9]:
            if n == target:
                print(f"  Found {target}!")
                break
        else:
            print(f"  {target} NOT found (else ran because no break occurred)")

    # Sentinel while loop with walrus operator (Python 3.8+)
    stream = iter(["alpha", "beta", "", "ignored"])
    collected = []
    while (item := next(stream, "")) != "":
        collected.append(item)
    print("Walrus collected before blank sentinel:", collected)


def lesson_6_nested_loops_and_traps() -> None:
    """Matrix traversal & the classic 'modifying list while iterating' trap."""
    print("\n--- Lesson 6: Nested Loops & Traps ---")
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
    ]
    transpose = [[matrix[r][c] for r in range(len(matrix))] for c in range(len(matrix[0]))]
    print("Transpose:", transpose)

    # TRAP: removing items directly while iterating skips adjacent duplicates!
    bad = [1, 2, 2, 3, 4, 4]
    for n in bad:
        if n % 2 == 0:
            bad.remove(n)  # shifts indices left, skipping consecutive evens!
    print("Buggy in-place remove (wanted only odds):", bad)

    # FIX: build a new list (or iterate over a slice copy `nums[:]`)
    good = [n for n in [1, 2, 2, 3, 4, 4] if n % 2 != 0]
    print("Safe filtered list                      :", good)


def modern_match_case_demo() -> None:
    """Structural pattern matching (Python 3.10+)."""
    print("\n--- Bonus: match-case (3.10+) ---")

    def handle_event(event: dict) -> str:
        match event:
            case {"type": "click", "x": int(x), "y": int(y)} if x >= 0 and y >= 0:
                return f"Click at ({x}, {y})"
            case {"type": "key", "code": "ESC" | "Q"}:
                return "Exit requested"
            case _:
                return "Unknown event"

    print(handle_event({"type": "click", "x": 120, "y": 40}))
    print(handle_event({"type": "key", "code": "ESC"}))


if __name__ == "__main__":
    lesson_1_and_2_conditionals_and_ternary()
    lesson_3_for_loops_range_enumerate_zip()
    lesson_4_and_5_while_and_loop_control()
    lesson_6_nested_loops_and_traps()
    modern_match_case_demo()
