"""9d demo: the code lock of the storage room. Somebody guessed the code. Who, and how long did it take?

Run it from this folder:  py demo.py
"""
import re
from collections import Counter
from datetime import datetime

LOG = """\
Nov 03 22:10:05 lock[88]: wrong code at keypad south
Nov 03 22:10:09 lock[88]: wrong code at keypad south
Nov 03 22:10:12 lock[88]: battery at 80 percent
Nov 03 22:10:30 lock[88]: door opened at keypad north
Nov 03 22:11:02 lock[88]: wrong code at keypad south
Nov 03 22:11:35 lock[88]: door opened at keypad south
Nov 03 22:14:00 lock[88]: wrong code at keypad north
Nov 03 22:14:04 lock[88]: wrong code at keypad north
Nov 03 22:14:09 lock[88]: wrong code at keypad north
"""

# Part 1: match looks at the start of the line, search looks everywhere
WRONG = re.compile(r"wrong code at keypad (?P<keypad>\S+)")
OPENED = re.compile(r"door opened at keypad (?P<keypad>\S+)")
line = LOG.splitlines()[0]
print("match: ", WRONG.match(line))
print("search:", WRONG.search(line)["keypad"])

# Part 2: walk through the events in order, and remember what happened so far
wrong_so_far = Counter()
wrong_times = []
for line in LOG.splitlines():
    when = datetime.strptime(f"2026 {line[:15]}", "%Y %b %d %H:%M:%S")
    wrong, opened = WRONG.search(line), OPENED.search(line)
    if wrong:
        wrong_so_far[wrong["keypad"]] += 1
        wrong_times.append((wrong["keypad"], when))
    elif opened:
        keypad = opened["keypad"]
        count = wrong_so_far[keypad]
        print(f"{when:%H:%M:%S} opened at {keypad}, after {count} wrong codes:", "ALARM" if count >= 3 else "fine")

print("wrong codes at the end:", dict(wrong_so_far))

# Part 3: how much time is between two moments?
south = [when for keypad, when in wrong_times if keypad == "south"]
gap = south[-1] - south[0]
print("from", south[0].strftime("%H:%M:%S"), "to", south[-1].strftime("%H:%M:%S"), "=", gap)
print("in seconds:", gap.total_seconds(), " in minutes:", round(gap.total_seconds() / 60, 1))
