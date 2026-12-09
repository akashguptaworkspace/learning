"""
Practice 4: Top-Company Interview Problems on Loops & Conditions
Run: python3 q04_company_interview_problems.py
"""


def second_largest_single_pass(nums: list[int]) -> int | None:
    """
    Find the second largest distinct integer in O(n) time and O(1) space.
    Returns None if fewer than 2 distinct values exist.
    """
    first = second = None
    for x in nums:
        if x == first or x == second:
            continue
        if first is None or x > first:
            second = first
            first = x
        elif second is None or x > second:
            second = x
    return second


def fizzbuzz_extensible(n: int, rules: dict[int, str] | None = None) -> list[str]:
    """
    Extensible FizzBuzz using a rule mapping instead of brittle if/elif chains.
    Interviewers love seeing open-closed design!
    """
    if rules is None:
        rules = {3: "Fizz", 5: "Buzz"}
    result: list[str] = []
    for i in range(1, n + 1):
        label = "".join(word for div, word in rules.items() if i % div == 0)
        result.append(label or str(i))
    return result


def run_length_encode(text: str) -> str:
    """Compress consecutive repeated characters: 'aaabbc' -> 'a3b2c1'."""
    if not text:
        return ""
    out: list[str] = []
    prev = text[0]
    count = 1
    for ch in text[1:]:
        if ch == prev:
            count += 1
        else:
            out.append(f"{prev}{count}")
            prev = ch
            count = 1
    out.append(f"{prev}{count}")
    return "".join(out)


def max_subarray_kadane(nums: list[int]) -> int:
    """
    Kadane's Algorithm (O(n) time, O(1) space):
    Find maximum contiguous subarray sum.
    """
    if not nums:
        raise ValueError("nums cannot be empty")
    current = best = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)
    return best


def is_palindrome_two_pointer(s: str) -> bool:
    """Check alphanumeric palindrome ignoring case in O(n) time, O(1) extra space."""
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    assert second_largest_single_pass([10, 5, 20, 20, 8]) == 10
    assert second_largest_single_pass([-10, -2, -5]) == -5
    assert second_largest_single_pass([7, 7, 7]) is None

    assert fizzbuzz_extensible(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizzbuzz_extensible(15)[-1] == "FizzBuzz"

    assert run_length_encode("aaabbc") == "a3b2c1"
    assert run_length_encode("x") == "x1"
    assert run_length_encode("") == ""

    assert max_subarray_kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray_kadane([-5, -2, -8]) == -2

    assert is_palindrome_two_pointer("A man, a plan, a canal: Panama") is True
    assert is_palindrome_two_pointer("race a car") is False

    print("All q04_company_interview_problems tests passed!")
