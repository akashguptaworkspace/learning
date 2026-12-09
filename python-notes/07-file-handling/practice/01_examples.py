"""
07. File Handling — Worked Examples (Lessons 1–8)
Run: python3 01_examples.py
"""

import csv
import json
from pathlib import Path
import tempfile


def run_all_examples() -> None:
    """Demonstrate Lessons 1–8 inside a clean temporary directory."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)

        # Lessons 1 & 2: Text files, `with open`, encoding="utf-8", modes (w, a, r)
        print("\n--- Lessons 1–2: Text Files & Modes ---")
        notes = root / "notes.txt"
        with open(notes, mode="w", encoding="utf-8") as f:
            f.write("Line 1: Python File I/O\n")
        with open(notes, mode="a", encoding="utf-8") as f:
            f.write("Line 2: Appended safely\n")
        print(notes.read_text(encoding="utf-8").strip())

        # Lesson 3: Binary files (`rb` / `wb`)
        print("\n--- Lesson 3: Binary Files ---")
        bin_file = root / "sample.bin"
        raw_bytes = bytes([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A])  # PNG magic header
        with open(bin_file, mode="wb") as f:
            f.write(raw_bytes)
        with open(bin_file, mode="rb") as f:
            print("Read binary bytes:", f.read())

        # Lesson 4: Streaming large files line-by-line (O(1) RAM) & seek/tell
        print("\n--- Lesson 4: Streaming & Cursor ---")
        with open(notes, mode="r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                print(f"  [{line_no}] {line.rstrip()}")
            print("Cursor position at EOF:", f.tell())
            f.seek(0)
            print("First line after seek(0):", f.readline().rstrip())

        # Lesson 5: CSV files with newline=""
        print("\n--- Lesson 5: CSV DictWriter & DictReader ---")
        csv_path = root / "users.csv"
        with open(csv_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "city"])
            writer.writeheader()
            writer.writerow({"name": "Akash", "city": "Pune, IN"})  # comma inside value!
        with open(csv_path, mode="r", newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        print("CSV rows:", rows)

        # Lesson 6: JSON dump/load vs dumps/loads
        print("\n--- Lesson 6: JSON ---")
        cfg_path = root / "config.json"
        payload = {"app": "api", "debug": False, "ports": [8000, 8443], "owner": None}
        with open(cfg_path, mode="w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        with open(cfg_path, mode="r", encoding="utf-8") as f:
            loaded = json.load(f)
        print("JSON loaded:", loaded)

        # Lessons 7 & 8: Exception handling & pathlib navigation
        print("\n--- Lessons 7–8: Exceptions & pathlib ---")
        try:
            (root / "missing.txt").read_text(encoding="utf-8")
        except FileNotFoundError as exc:
            print("Caught expected FileNotFoundError:", exc.filename)

        py_like = sorted(p.name for p in root.iterdir())
        print("Files created in temp dir:", py_like)


if __name__ == "__main__":
    run_all_examples()
