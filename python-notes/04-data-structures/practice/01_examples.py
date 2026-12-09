"""
04. Data Structures — Worked Examples (Lessons 1–10)
Run: python3 01_examples.py
"""

import copy


def lessons_1_and_2_lists() -> None:
    """Lists: indexing, slicing, methods, sort vs sorted, and copy traps."""
    print("\n--- Lessons 1–2: Lists ---")
    nums = [10, 20, 30, 40, 50]
    print("First & Last:", nums[0], nums[-1])
    print("Slice [1:4] :", nums[1:4], "| Reverse:", nums[::-1])

    a = [1, 2]
    a.append([3, 4])   # adds ONE nested list element
    b = [1, 2]
    b.extend([3, 4])   # adds EACH item individually
    print("append([3,4]):", a, "| extend([3,4]):", b)

    # sort() mutates in-place & returns None; sorted() returns a new list
    raw = [3, 1, 2]
    new_sorted = sorted(raw)
    ret = raw.sort()
    print("sorted():", new_sorted, "| raw.sort() returned:", ret, "| raw:", raw)

    # Shallow vs Deep copy
    nested = [[1, 2], [3, 4]]
    shallow = nested.copy()
    deep = copy.deepcopy(nested)
    nested[0].append(99)
    print("After mutating original[0]: shallow=", shallow, "| deep=", deep)


def lessons_3_and_4_tuples() -> None:
    """Tuples: single-item syntax, packing/unpacking, immutability, hashable keys."""
    print("\n--- Lessons 3–4: Tuples ---")
    not_a_tuple = (5)
    real_tuple = (5,)
    print("type((5)):", type(not_a_tuple).__name__, "| type((5,)):", type(real_tuple).__name__)

    first, *middle, last = (10, 20, 30, 40, 50)
    print(f"Unpacked -> first={first}, middle={middle}, last={last}")

    # Tuples of immutables are hashable -> valid dict keys!
    locations = {(18.52, 73.85): "Pune", (19.07, 72.87): "Mumbai"}
    print("Tuple dict key lookup:", locations[(18.52, 73.85)])


def lessons_5_and_6_dicts() -> None:
    """Dictionaries: CRUD, safe .get(), merge |, and dict comprehensions."""
    print("\n--- Lessons 5–6: Dictionaries ---")
    user = {"name": "Akash", "role": "dev"}
    print("Safe .get():", user.get("email", "not_provided"))
    updated = user | {"role": "senior dev", "active": True}  # Python 3.9+
    print("Merged dict:", updated)

    squares = {n: n * n for n in range(1, 6) if n % 2 == 1}
    print("Odd squares dict comp:", squares)


def lessons_7_and_8_sets() -> None:
    """Sets & frozensets: {} trap, set math, discard vs remove."""
    print("\n--- Lessons 7–8: Sets & Frozensets ---")
    empty_dict = {}
    empty_set = set()
    print("type({}):", type(empty_dict).__name__, "| type(set()):", type(empty_set).__name__)

    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print("Union |     :", a | b)
    print("Intersect & :", a & b)
    print("Diff -      :", a - b)
    print("SymDiff ^   :", a ^ b)

    fs = frozenset([1, 2, 3])
    set_of_sets = {fs, frozenset([4, 5])}
    print("Set of frozensets:", set_of_sets)


def lessons_9_and_10_comprehensions_and_nested() -> None:
    """List comprehensions vs generator expressions + nested real-world records."""
    print("\n--- Lessons 9–10: Comprehensions & Nested Data ---")
    evens_sq = [x * x for x in range(10) if x % 2 == 0]
    gen_sum = sum(x * x for x in range(10) if x % 2 == 0)  # O(1) memory!
    print("List comp:", evens_sq, "| Generator sum:", gen_sum)

    orders = [
        {"id": 1, "customer": "Akash", "items": ["book", "pen"], "total": 450},
        {"id": 2, "customer": "Riya", "items": ["laptop"], "total": 65000},
    ]
    high_value = [o["customer"] for o in orders if o["total"] > 1000]
    print("High-value customers:", high_value)


if __name__ == "__main__":
    lessons_1_and_2_lists()
    lessons_3_and_4_tuples()
    lessons_5_and_6_dicts()
    lessons_7_and_8_sets()
    lessons_9_and_10_comprehensions_and_nested()
