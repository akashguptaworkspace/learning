"""
Practice 1: Custom Iterators (__iter__ / __next__), Generators & Lazy Pipelines
Run: python3 q01_iterators_and_generators.py
"""

from collections.abc import Iterator


class FibonacciIterator:
    """Custom iterator yielding the first `limit` Fibonacci numbers."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self.count = 0
        self.a, self.b = 0, 1

    def __iter__(self) -> Iterator[int]:
        return self

    def __next__(self) -> int:
        if self.count >= self.limit:
            raise StopIteration
        val = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return val


def chunked(seq: list[int], size: int) -> Iterator[list[int]]:
    """Generator yielding fixed-size chunks lazily."""
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    for i in range(0, len(seq), size):
        yield seq[i : i + size]


def flatten_nested(items: list) -> Iterator[object]:
    """Recursive generator using `yield from` to delegate to sub-generators."""
    for item in items:
        if isinstance(item, list):
            yield from flatten_nested(item)
        else:
            yield item


def error_messages_pipeline(lines: list[str]) -> Iterator[str]:
    """Lazy multi-stage generator pipeline (zero intermediate lists)."""
    stripped = (line.strip() for line in lines)
    errors = (line for line in stripped if line.startswith("ERROR:"))
    messages = (line.removeprefix("ERROR:").strip() for line in errors)
    return messages


if __name__ == "__main__":
    assert list(FibonacciIterator(6)) == [0, 1, 1, 2, 3, 5]

    # Single-use exhaustion proof:
    fib = FibonacciIterator(3)
    assert list(fib) == [0, 1, 1]
    assert list(fib) == []  # exhausted!

    assert list(chunked([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(flatten_nested([1, [2, [3, 4]], 5])) == [1, 2, 3, 4, 5]

    logs = ["INFO: boot", "  ERROR: disk full ", "DEBUG: ok", "ERROR: timeout"]
    assert list(error_messages_pipeline(logs)) == ["disk full", "timeout"]

    print("All q01_iterators_and_generators tests passed!")
