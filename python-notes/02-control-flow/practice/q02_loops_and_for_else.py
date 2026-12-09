"""
Practice 2: Loops, for-else, while-else, enumerate, zip & Walrus (:=)
Run: python3 q02_loops_and_for_else.py
"""


def is_prime(n: int) -> bool:
    """
    Classic for-else interview showcase:
    If any divisor is found -> `break` skips `else`.
    If loop finishes without breaking -> `else` returns True.
    """
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True


def is_prime_for_else_demo(n: int) -> bool:
    """Explicit for-else pattern when `break` controls post-loop fallback."""
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            found_prime = False
            break
    else:
        found_prime = True
    return found_prime


def retry_until_success(outcomes: list[bool], max_attempts: int) -> str:
    """
    Demonstrate while-else for retry logic:
    `else` executes only if max_attempts is exhausted without `break`.
    """
    attempt = 0
    while attempt < max_attempts:
        ok = outcomes[attempt] if attempt < len(outcomes) else False
        attempt += 1
        if ok:
            result = f"succeeded_on_attempt_{attempt}"
            break
    else:
        result = "all_attempts_failed"
    return result


def pairwise_strict_increasing(nums: list[int]) -> bool:
    """Check strictly increasing order using zip(nums, nums[1:])."""
    return all(a < b for a, b in zip(nums, nums[1:]))


def read_non_empty_chunks(stream_lines: list[str]) -> list[str]:
    """Use the walrus operator (:=) to clean and filter lines in one pass."""
    cleaned: list[str] = []
    for raw in stream_lines:
        if (line := raw.strip()):
            cleaned.append(line)
    return cleaned


def remove_evens_safely(nums: list[int]) -> list[int]:
    """Never mutate a list while iterating directly over it; return a filtered copy."""
    return [x for x in nums if x % 2 != 0]


if __name__ == "__main__":
    primes = [2, 3, 5, 7, 11, 29, 97]
    non_primes = [-5, 0, 1, 4, 9, 15, 100]
    assert all(is_prime(p) and is_prime_for_else_demo(p) for p in primes)
    assert all(not is_prime(x) and not is_prime_for_else_demo(x) for x in non_primes)

    assert retry_until_success([False, False, True], 3) == "succeeded_on_attempt_3"
    assert retry_until_success([False, False, False], 3) == "all_attempts_failed"

    assert pairwise_strict_increasing([1, 3, 5, 9]) is True
    assert pairwise_strict_increasing([1, 3, 3, 9]) is False
    assert pairwise_strict_increasing([42]) is True

    assert read_non_empty_chunks(["  hi ", "", "   ", "python  "]) == ["hi", "python"]
    assert remove_evens_safely([1, 2, 2, 3, 4, 5, 6]) == [1, 3, 5]

    print("All q02_loops_and_for_else tests passed!")
