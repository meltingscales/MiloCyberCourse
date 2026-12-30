"""9p demo: a weather station on a roof. A pattern pulls the pieces out, and a time becomes a real moment.

Run it from this folder:  py demo.py
"""
import re
from datetime import datetime

LOG = """\
2026 Jul 01 09:00 station=roof temp=19
2026 Jul 01 09:30 station=roof temp=21
2026 Jul 01 1
2026 Jul 01 10:15 station=roof temp=24
2026 Jul 01 10:45 station=roof temp=23
"""

# Part 1: a pattern for one line, with a name for each piece
PATTERN = re.compile(r"(?P<time>\d{4} \w{3} \d{2} \d{2}:\d{2}) station=(?P<station>\S+) temp=(?P<temp>\d+)")
TIME_FORMAT = "%Y %b %d %H:%M"

readings = []
for line in LOG.splitlines():
    m = PATTERN.match(line)
    if m is None:
        print("skipped:", line)
        continue
    # Part 2: the text of the time becomes a real moment; temp is text, so int() it
    when = datetime.strptime(m["time"], TIME_FORMAT)
    readings.append({"time": when, "temp": int(m["temp"])})

print("readings:", len(readings))
first = readings[0]["time"]
print("month:", first.strftime("%b"), "hour:", first.hour)
print("written short:", first.strftime("%H:00"))

# Part 3: formatting to a coarser string groups by it. 09:00 and 09:30 both become "09:00".
highest = {}
for r in readings:
    hour = r["time"].strftime("%H:00")
    if hour not in highest or r["temp"] > highest[hour]:
        highest[hour] = r["temp"]
print("highest per hour:", highest)
