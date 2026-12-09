"""
Practice 3: Dictionaries, Sets, Comprehensions & O(1) Lookup Patterns
Run: python3 q03_dicts_sets_and_comprehensions.py
"""


def two_sum(nums: list[int], target: int) -> tuple[int, int] | None:
    """
    Top-company #1 classic: find indices of two numbers summing to target
    in O(n) time using a dict `{value: index}`.
    """
    seen: dict[int, int] = {}
    for idx, val in enumerate(nums):
        needed = target - val
        if needed in seen:
            return seen[needed], idx
        seen[val] = idx
    return None


def dedup_preserve_order(items: list[int]) -> list[int]:
    """
    Remove duplicates while keeping original insertion order.
    Since Python 3.7+, dict preserves insertion order -> O(n) one-liner!
    """
    return list(dict.fromkeys(items))


def word_frequencies(sentence: str) -> dict[str, int]:
    """Count lowercase word frequencies using dict.get()."""
    counts: dict[str, int] = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert_unique_dict(mapping: dict[str, int]) -> dict[int, str]:
    """Invert a dict with unique values using a dictionary comprehension."""
    return {v: k for k, v in mapping.items()}


def compare_skill_sets(required: set[str], candidate: set[str]) -> dict[str, set[str]]:
    """Use set math for matching, missing, and extra skills."""
    return {
        "matched": required & candidate,
        "missing": required - candidate,
        "extra": candidate - required,
    }


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([1, 2, 3], 99) is None

    assert dedup_preserve_order([3, 1, 2, 3, 2, 4, 1]) == [3, 1, 2, 4]
    assert word_frequencies("To be or not to be") == {"to": 2, "be": 2, "or": 1, "not": 1}
    assert invert_unique_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    res = compare_skill_sets({"python", "sql", "docker"}, {"python", "git", "sql"})
    assert res == {"matched": {"python", "sql"}, "missing": {"docker"}, "extra": {"git"}}

    print("All q03_dicts_sets_and_comprehensions tests passed!")
