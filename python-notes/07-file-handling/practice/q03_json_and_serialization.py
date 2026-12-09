"""
Practice 3: JSON Serialization, Custom Encoder, Error Handling & Atomic Writes
Run: python3 q03_json_and_serialization.py
"""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import tempfile


def json_default_serializer(obj: object) -> object:
    """Custom fallback for types JSON doesn't support natively (datetime, set, Path)."""
    if isinstance(obj, datetime):
        return obj.isoformat()
    if isinstance(obj, set):
        return sorted(obj)
    if isinstance(obj, Path):
        return str(obj)
    raise TypeError(f"Object of type {type(obj).__name__} is not JSON serializable")


def atomic_write_json(target: Path, data: dict) -> None:
    """
    Production pattern: write to a temp file in the SAME directory, flush,
    then atomically swap via os.replace() so a crash never leaves a half-written JSON.
    """
    tmp_path = target.with_suffix(".tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=json_default_serializer)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, target)


def safe_load_json(path: Path, fallback: dict) -> dict:
    """Load JSON safely, returning fallback on missing or corrupt JSON."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return fallback


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        cfg_file = root / "config.json"

        payload = {
            "updated_at": datetime(2026, 12, 8, 12, 0, tzinfo=timezone.utc),
            "roles": {"admin", "editor"},
            "home": Path("/srv/app"),
        }
        atomic_write_json(cfg_file, payload)

        loaded = safe_load_json(cfg_file, {})
        assert loaded == {
            "updated_at": "2026-12-08T12:00:00+00:00",
            "roles": ["admin", "editor"],
            "home": "/srv/app",
        }
        assert not (root / "config.tmp").exists()

        # Corrupt JSON check
        bad_file = root / "bad.json"
        bad_file.write_text("{broken json", encoding="utf-8")
        assert safe_load_json(bad_file, {"default": True}) == {"default": True}

    print("All q03_json_and_serialization tests passed!")
