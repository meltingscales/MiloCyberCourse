"""9c demo: which device has problems? A log of the network printers and scanners.

Run it from this folder:  py demo.py
"""
import re
from collections import Counter
from datetime import datetime

LOG = """\
[03-11-2026 08:14:55] scanner-2 ERROR code=17
[03-11-2026 08:15:10] printer-1 OK code=0
[03-11-2026 08:15:41] scanner-2 ERROR code=17
[03-11-2026 08:1
[03-11-2026 08:16:20] printer-3 ERROR code=4
[03-11-2026 08:16:48] scanner-2 ERROR code=17
"""

# Part 1: a pattern for one line, with names for the pieces
PATTERN = re.compile(r"\[(?P<time>[^\]]+)\] (?P<device>\S+) (?P<state>[A-Z]+) code=(?P<code>\d+)")

entries = []
for line in LOG.splitlines():
    m = PATTERN.match(line)
    if m is None:
        print("skipped:", line)
        continue
    # Part 2: the text of the time becomes a real moment
    when = datetime.strptime(m["time"], "%d-%m-%Y %H:%M:%S")
    entries.append({"time": when, "device": m["device"], "state": m["state"], "code": int(m["code"])})

print("entries:", len(entries))
first = entries[0]["time"]
print("day:", first.day, "month:", first.month, "hour:", first.hour)
print("written again:", first.strftime("%Y-%m-%d %H:%M"))

# Part 3: counting
errors = Counter(e["device"] for e in entries if e["state"] == "ERROR")
print("errors:", errors)
print("scanner-2 has", errors["scanner-2"], "and printer-1 has", errors["printer-1"])
print("the most:", errors.most_common(1))

# Part 4: counting pairs
per_minute = Counter((e["device"], e["time"].strftime("%H:%M")) for e in entries)
print("scanner-2 at 08:15:", per_minute[("scanner-2", "08:15")])
