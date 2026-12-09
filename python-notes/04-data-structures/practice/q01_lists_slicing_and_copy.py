"""
Practice 1: Lists, Slicing, Copy Semantics & List Traps
Run: python3 q01_lists_slicing_and_copy.py
"""

import copy


def rotate_right(nums: list[int], k: int) -> list[int]:
    """Rotate a list right by k steps using slicing (returns a new list)."""
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]


def grid_independence_proof() -> tuple[list[list[int]], list[list[int]]]:
    """
    Demonstrate the classic `[[]] * 3` trap vs comprehension `[[0] * 3 for _ in range(3)]`.
    """
    buggy = [[0] * 3] * 3
    buggy[0][0] = 99  # modifies ALL 3 rows because they reference the same list!

    clean = [[0] * 3 for _ in range(3)]
    clean[0][0] = 99  # modifies ONLY row 0
    return buggy, clean


def clone_config_safely(config: dict[str, list[int]]) -> tuple[dict[str, list[int]], dict[str, list[int]]]:
    """Show shallow copy shares nested lists while deepcopy isolates completely."""
    shallow = config.copy()
    deep = copy.deepcopy(config)
    config["ports"].append(9000)
    return shallow, deep


def merge_sorted_lists(a: list[int], b: list[int]) -> list[int]:
    """Merge two sorted lists in O(n + m) time using two pointers."""
    i = j = 0
    out: list[int] = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out


if __name__ == "__main__":
    assert rotate_right([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]
    assert rotate_right([1, 2, 3], 3) == [1, 2, 3]

    buggy_grid, clean_grid = grid_independence_proof()
    assert buggy_grid == [[99, 0, 0], [99, 0, 0], [99, 0, 0]]
    assert clean_grid == [[99, 0, 0], [0, 0, 0], [0, 0, 0]]

    orig = {"ports": [80, 443]}
    sh, dp = clone_config_safely(orig)
    assert sh["ports"] == [80, 443, 9000]  # shallow saw mutation
    assert dp["ports"] == [80, 443]        # deep stayed isolated

    assert merge_sorted_lists([1, 4, 7], [2, 3, 8, 9]) == [1, 2, 3, 4, 7, 8, 9]

    print("All q01_lists_slicing_and_copy tests passed!")
