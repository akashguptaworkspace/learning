"""
Practice 4: pathlib Navigation, Directory Scanning & File Exception Handling
Run: python3 q04_pathlib_and_exceptions.py
"""

from pathlib import Path
import tempfile


def count_lines_by_extension(root: Path, ext: str = ".py") -> dict[str, int]:
    """
    Recursively find files matching `ext` using Path.rglob()
    and return {relative_path: line_count}.
    """
    counts: dict[str, int] = {}
    for file_path in sorted(root.rglob(f"*{ext}")):
        if file_path.is_file():
            with open(file_path, "r", encoding="utf-8") as f:
                counts[str(file_path.relative_to(root))] = sum(1 for _ in f)
    return counts


def safe_read_text(path: Path) -> tuple[str | None, str | None]:
    """
    Demonstrate EAFP (try/except) handling specific file exceptions:
    FileNotFoundError, IsADirectoryError, PermissionError, UnicodeDecodeError.
    Returns (content, error_type_name).
    """
    try:
        return path.read_text(encoding="utf-8"), None
    except FileNotFoundError:
        return None, "FileNotFoundError"
    except IsADirectoryError:
        return None, "IsADirectoryError"
    except PermissionError:
        return None, "PermissionError"
    except UnicodeDecodeError:
        return None, "UnicodeDecodeError"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sub = root / "pkg" / "sub"
        sub.mkdir(parents=True, exist_ok=True)

        (root / "main.py").write_text("print('hi')\nprint('bye')\n", encoding="utf-8")
        (sub / "helper.py").write_text("def f(): pass\n", encoding="utf-8")
        (sub / "readme.txt").write_text("ignore me\n", encoding="utf-8")

        counts = count_lines_by_extension(root, ".py")
        assert counts == {"main.py": 2, "pkg/sub/helper.py": 1}

        content, err = safe_read_text(root / "main.py")
        assert err is None and content == "print('hi')\nprint('bye')\n"

        assert safe_read_text(root / "ghost.txt") == (None, "FileNotFoundError")
        assert safe_read_text(sub) == (None, "IsADirectoryError")

        bad_utf8 = root / "bad_utf8.txt"
        bad_utf8.write_bytes(b"\xff\xfe\xfd")
        assert safe_read_text(bad_utf8) == (None, "UnicodeDecodeError")

    print("All q04_pathlib_and_exceptions tests passed!")
