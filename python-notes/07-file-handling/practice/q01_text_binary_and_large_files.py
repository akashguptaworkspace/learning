"""
Practice 1: Text Modes (r/w/a/x), Binary Chunked Copy & Streaming Large Files
Run: python3 q01_text_binary_and_large_files.py
"""

from collections.abc import Iterator
from pathlib import Path
import tempfile


def copy_binary_in_chunks(src: Path, dst: Path, chunk_size: int = 4096) -> int:
    """
    Copy any binary file (image, PDF, zip) in O(chunk_size) RAM
    using the walrus operator (:=) and binary mode. Returns bytes copied.
    """
    total_bytes = 0
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while (chunk := fin.read(chunk_size)):
            fout.write(chunk)
            total_bytes += len(chunk)
    return total_bytes


def iter_error_lines(log_path: Path) -> Iterator[str]:
    """
    Stream a huge log file line-by-line in O(1) memory instead of f.read().
    """
    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.rstrip("\n")
            if "ERROR" in stripped:
                yield stripped


def create_exclusive_file(path: Path, content: str) -> bool:
    """
    Mode 'x' creates a brand-new file and raises FileExistsError if it already exists.
    Prevents accidental overwrites!
    """
    try:
        with open(path, "x", encoding="utf-8") as f:
            f.write(content)
        return True
    except FileExistsError:
        return False


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # Test binary chunked copy
        src = root / "data.bin"
        dst = root / "copy.bin"
        payload = bytes(range(256)) * 50  # 12,800 bytes
        src.write_bytes(payload)
        copied = copy_binary_in_chunks(src, dst, chunk_size=1024)
        assert copied == len(payload) and dst.read_bytes() == payload

        # Test streaming log filter
        log = root / "app.log"
        log.write_text("INFO ok\nERROR disk full\nWARN slow\nERROR timeout\n", encoding="utf-8")
        assert list(iter_error_lines(log)) == ["ERROR disk full", "ERROR timeout"]

        # Test exclusive mode 'x'
        lock = root / "job.lock"
        assert create_exclusive_file(lock, "pid=1") is True
        assert create_exclusive_file(lock, "pid=2") is False

    print("All q01_text_binary_and_large_files tests passed!")
