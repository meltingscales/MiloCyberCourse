"""9h demo: two charts about the help desk. It writes demo_bar.png and demo_line.png next to this file.

Run it from this folder:  py demo.py   Then click the .png files in VS Code.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # draw into a file, without opening a window
import matplotlib.pyplot as plt

HERE = Path(__file__).parent

# Chart 1: amounts of separate things -> bars
kinds = ["password", "printer", "email", "other"]
tickets = [31, 18, 12, 9]
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(kinds, tickets, color="#257de0")
ax.set_title("Most tickets are about passwords")
ax.set_xlabel("what the ticket was about")
ax.set_ylabel("tickets in November")
fig.savefig(HERE / "demo_bar.png", dpi=120, bbox_inches="tight")
print("wrote demo_bar.png:", len(ax.patches), "bars, the highest is", max(tickets))

# Chart 2: a change over time -> lines
weeks = ["week 1", "week 2", "week 3", "week 4"]
series = {"shop": [9, 11, 10, 12], "office": [6, 5, 14, 3]}
fig, ax = plt.subplots(figsize=(7, 4))
for name, values in series.items():
    ax.plot(weeks, values, label=name, marker="o")
ax.set_title("Tickets per week")
ax.set_xlabel("week")
ax.set_ylabel("tickets")
ax.set_ylim(bottom=0)
ax.legend()
fig.savefig(HERE / "demo_line.png", dpi=120, bbox_inches="tight")
print("wrote demo_line.png:", len(ax.get_lines()), "lines")

# Counting per hour: a list with 24 places, one for each hour
per_hour = [0] * 24
for hour in ["08", "09", "09", "14", "09"]:
    per_hour[int(hour)] += 1
print("per hour:", per_hour)
print("busiest hour:", per_hour.index(max(per_hour)))
