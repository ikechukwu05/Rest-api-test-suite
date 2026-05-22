"""
file_utils.py — File Utility Helpers
Centralised file reading and writing operations.
"""
import json
from pathlib import Path


def read_json(filepath: str) -> dict:
    """Read and return JSON file contents as dictionary."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Test data file not found: {filepath}")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath: str, data: dict):
    """Write dictionary to JSON file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def read_schema(filepath: str) -> dict:
    """Read and return JSON schema file."""
    return read_json(filepath)
