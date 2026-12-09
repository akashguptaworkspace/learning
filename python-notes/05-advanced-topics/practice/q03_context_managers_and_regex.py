"""
Practice 3: Context Managers (Class & @contextmanager) + Regular Expressions
Run: python3 q03_context_managers_and_regex.py
"""

from contextlib import contextmanager
import re


class SuppressAndLog:
    """
    Class-based context manager.
    Returning True from __exit__ suppresses the specified exception;
    returning False/None lets it propagate normally.
    """

    def __init__(self, exc_type: type[BaseException]) -> None:
        self.exc_type = exc_type
        self.suppressed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> bool:
        if exc_type is not None and issubclass(exc_type, self.exc_type):
            self.suppressed = True
            return True
        return False


@contextmanager
def temp_override(mapping: dict[str, object], key: str, value: object):
    """Function-based context manager restoring dict state even on exception."""
    had_key = key in mapping
    old_val = mapping.get(key)
    mapping[key] = value
    try:
        yield mapping
    finally:
        if had_key:
            mapping[key] = old_val
        else:
            mapping.pop(key, None)


def extract_emails(text: str) -> list[str]:
    """Find all email addresses using compiled regex."""
    pattern = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
    return pattern.findall(text)


def extract_tag_contents(html_text: str) -> list[str]:
    """
    Demonstrate non-greedy `.*?` vs greedy `.*`:
    `<p>a</p><p>b</p>` with greedy `<p>(.*)</p>` matches ONE giant string;
    non-greedy `<p>(.*?)</p>` matches ['a', 'b'].
    """
    return re.findall(r"<p>(.*?)</p>", html_text)


def parse_iso_dates(text: str) -> list[tuple[str, str, str]]:
    """Extract (YYYY, MM, DD) tuples using regex capturing groups."""
    return re.findall(r"\b(\d{4})-(\d{2})-(\d{2})\b", text)


if __name__ == "__main__":
    with SuppressAndLog(ZeroDivisionError) as ctx:
        _ = 1 / 0
    assert ctx.suppressed is True

    cfg: dict[str, object] = {"debug": False}
    try:
        with temp_override(cfg, "debug", True):
            assert cfg["debug"] is True
            raise RuntimeError("boom")
    except RuntimeError:
        pass
    assert cfg["debug"] is False  # restored even after exception!

    assert extract_emails("Ping a@x.io or dev.user+1@company.co.in.") == [
        "a@x.io",
        "dev.user+1@company.co.in",
    ]
    assert extract_tag_contents("<p>first</p><p>second</p>") == ["first", "second"]
    assert parse_iso_dates("Created 2026-12-08, due 2027-01-15.") == [
        ("2026", "12", "08"),
        ("2027", "01", "15"),
    ]

    print("All q03_context_managers_and_regex tests passed!")
