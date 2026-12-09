"""
Practice 2: Tuples, Packing/Unpacking, Immutability & Hashability
Run: python3 q02_tuples_and_unpacking.py
"""


def unpack_head_middle_tail(seq: tuple[int, ...]) -> tuple[int, list[int], int]:
    """Use star unpacking (`*middle`) cleanly."""
    if len(seq) < 2:
        raise ValueError("Need at least 2 elements")
    head, *middle, tail = seq
    return head, middle, tail


def is_hashable(obj: object) -> bool:
    """Return True if obj can be used as a dict key or set element."""
    try:
        hash(obj)
        return True
    except TypeError:
        return False


def group_anagrams(words: list[str]) -> list[list[str]]:
    """
    Classic interview problem using sorted tuple keys:
    tuple(sorted(word)) is immutable & hashable, unlike list!
    """
    groups: dict[tuple[str, ...], list[str]] = {}
    for w in words:
        key = tuple(sorted(w))
        groups.setdefault(key, []).append(w)
    return list(groups.values())


def tuple_with_mutable_element_trap() -> tuple[int, ...]:
    """
    A tuple's slots cannot be rebound, but a mutable object *inside* it
    (like a list) can still be mutated!
    """
    record = ("Akash", [80, 90])
    record[1].append(95)  # valid: mutating the list, NOT reassigning record[1]
    return tuple(record[1])


if __name__ == "__main__":
    assert unpack_head_middle_tail((1, 2, 3, 4, 5)) == (1, [2, 3, 4], 5)
    assert unpack_head_middle_tail((10, 20)) == (10, [], 20)

    assert is_hashable((1, "a", (2, 3))) is True
    assert is_hashable((1, [2, 3])) is False  # tuple containing a list is NOT hashable!
    assert is_hashable(frozenset([1, 2])) is True
    assert is_hashable({1, 2}) is False

    anagrams = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert sorted(sorted(g) for g in anagrams) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]

    assert tuple_with_mutable_element_trap() == (80, 90, 95)

    print("All q02_tuples_and_unpacking tests passed!")
