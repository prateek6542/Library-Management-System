import csv
import os
from typing import List, Dict


def read_csv(filepath: str) -> List[Dict[str, str]]:
    """Reads a CSV file and returns a list of dictionaries."""
    if not os.path.exists(filepath):
        return []
    with open(filepath, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath: str, fieldnames: List[str], rows: List[Dict[str, str]]):
    """Writes a list of dictionaries to a CSV file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
