"""9b demo: which department prints the most? First put the rows into groups, then sort the groups.

Run it from this folder:  py demo.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent

with open(HERE / "demo.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

# Part 1: one list per department
groups = {}
for row in rows:
    name = row["department"]
    if name not in groups:
        groups[name] = []
    groups[name].append(int(row["pages"]))
print("groups:", groups)

# Part 2: one number per department
totals = {name: sum(pages) for name, pages in groups.items()}
print("totals:", totals)

# Part 3: sort the pairs
pairs = list(totals.items())
print("pairs:", pairs)
print("sorted:", sorted(pairs))


def by_pages(pair: tuple[str, int]) -> int:
    return pair[1]


print("by pages:", sorted(pairs, key=by_pages))
print("the same:", sorted(pairs, key=lambda pair: pair[1]))

# Part 4: most first, and equal numbers from A to Z
ranking = sorted(pairs, key=lambda pair: (-pair[1], pair[0]))
for place, (name, pages) in enumerate(ranking, start=1):
    print(f"{place}. {name} {pages}")
