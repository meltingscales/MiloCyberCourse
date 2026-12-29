"""10b demo: are these files still the ones on the list? Run it:  py demo_check.py

It reads list.csv in the folder demo, calculates the hash of every file on it, and compares.
It does NOT look for files that are missing, or that aren't on the list. Try it: delete a line of list.csv, and see what happens.
"""
import csv
import hashlib
from pathlib import Path

FOLDER = Path(__file__).parent / "demo"


def file_hash(path: Path) -> str:
    """The SHA-256 hash of a file. read_bytes takes the file exactly as it is, without changing anything."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    with open(FOLDER / "list.csv", encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            now = file_hash(FOLDER / row["file"])
            result = "ok" if now == row["sha256"] else "CHANGED"
            print(f"{row['file']:<12} list {row['sha256'][:8]}   now {now[:8]}   {result}")


if __name__ == "__main__":
    main()
