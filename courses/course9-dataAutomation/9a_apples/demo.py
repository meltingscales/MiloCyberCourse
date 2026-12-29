"""9a demo: a week at the help desk of Harbor Bikes. On Friday, the mail server was down.

Run it from this folder:  py demo.py
"""
import csv
import statistics
from pathlib import Path

HERE = Path(__file__).parent  # the folder that this program is in

# Part 1: every row of the table becomes a dictionary
with open(HERE / "demo.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
print("rows:", len(rows))
print("first row:", rows[0])
print("adding text:", rows[0]["tickets"] + rows[1]["tickets"])

# Part 2: one number for a whole list
tickets = []
for row in rows:
    tickets.append(int(row["tickets"]))
print("tickets:", tickets)
print("mean:", statistics.mean(tickets))
print("median:", statistics.median(tickets))
print(f"standard deviation: {statistics.stdev(tickets):.1f}")

# Part 3: the same list again, in one line
print("one line:", [int(row["tickets"]) for row in rows])
print("busy days:", [row["day"] for row in rows if int(row["tickets"]) > 5])
