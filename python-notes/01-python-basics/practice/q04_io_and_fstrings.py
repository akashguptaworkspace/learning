"""
Practice 4: Input/Output, String Formatting & f-strings
Run: python3 q04_io_and_fstrings.py
"""

import io


def format_receipt_line(item: str, qty: int, unit_price: float) -> str:
    """
    Format an aligned receipt line:
      Item left-aligned (12 chars), qty right-aligned (3 chars),
      total right-aligned with comma + 2 decimals (10 chars).
    """
    total = qty * unit_price
    return f"{item:<12} x{qty:>3}  ${total:>10,.2f}"


def format_number_bases(n: int) -> str:
    """Return binary, octal, decimal, and uppercase hex representations."""
    return f"bin={n:b} oct={n:o} dec={n:d} hex={n:X}"


def capture_print_output(words: list[str], sep: str = " | ", end: str = "!") -> str:
    """Demonstrate print(..., file=buffer) for testing or redirecting output."""
    buf = io.StringIO()
    print(*words, sep=sep, end=end, file=buf)
    return buf.getvalue()


def parse_csv_user_line(raw_input_line: str) -> tuple[str, int, float]:
    """
    Safely parse a simulated `input()` line like: '  Akash , 24 , 91.5 '
    into (name, age, score).
    """
    parts = [p.strip() for p in raw_input_line.split(",")]
    if len(parts) != 3:
        raise ValueError("Expected 3 comma-separated fields: name, age, score")
    name, age_str, score_str = parts
    return name, int(age_str), float(score_str)


if __name__ == "__main__":
    line = format_receipt_line("Keyboard", 2, 1499.5)
    assert line == "Keyboard     x  2  $  2,999.00"

    assert format_number_bases(255) == "bin=11111111 oct=377 dec=255 hex=FF"

    assert capture_print_output(["a", "b", "c"]) == "a | b | c!"

    assert parse_csv_user_line("  Akash , 24 , 91.5 ") == ("Akash", 24, 91.5)

    print("All q04_io_and_fstrings tests passed!")
