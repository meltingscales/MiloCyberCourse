"""9j demo: an inventory that five people typed by hand.

Run it from this folder:  py demo.py   It writes demo_clean.csv.
"""
import csv
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
MESSY = [
    {"device": "  laptop   07", "bought": "2025-03-04", "ram": "16"},
    {"device": "LAPTOP 07 ", "bought": "4.3.2025", "ram": "16 GB"},
    {"device": "printer  2", "bought": "4 Mar 2025", "ram": "-"},
    {"device": "Laptop 9", "bought": "last spring", "ram": "9999"},
]


# One small function per column. Each gives back a clean value, or None.
def clean_device(text: str) -> str:
    words = text.split()
    print("   split:", words)
    return " ".join(word.capitalize() for word in words)


def clean_bought(text: str) -> str | None:
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d %b %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue            # this form doesn't fit: try the next one
    return None                 # none of them fits


def clean_ram(text: str) -> int | None:
    try:
        size = int(text)
    except ValueError:
        return None
    if 1 <= size <= 512:
        return size
    return None


clean, seen = [], set()
for row in MESSY:
    new = {"device": clean_device(row["device"]), "bought": clean_bought(row["bought"]), "ram": clean_ram(row["ram"])}
    print("->", new)
    if new["device"] in seen:
        print("   seen before: left out")
        continue
    seen.add(new["device"])
    clean.append(new)

with open(HERE / "demo_clean.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, ["device", "bought", "ram"])
    writer.writeheader()
    writer.writerows(clean)
print(len(MESSY), "rows in,", len(clean), "rows out")
print((HERE / "demo_clean.csv").read_text(encoding="utf-8"))
