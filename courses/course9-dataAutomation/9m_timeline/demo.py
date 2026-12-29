"""9m demo: a parcel is gone. A camera and a scanner, with two different clocks.

Run it from this folder:  py demo.py
"""
from datetime import datetime, timedelta, timezone

# Part 1: a time with a zone, and one without
with_zone = datetime.strptime("2026-12-05T16:20:00+0100", "%Y-%m-%dT%H:%M:%S%z")
without = datetime.strptime("5.12.2026 16:31", "%d.%m.%Y %H:%M")
print("with a zone:   ", with_zone, "| tzinfo:", with_zone.tzinfo)
print("without a zone:", without, "| tzinfo:", without.tzinfo)
try:
    print(with_zone < without)
except TypeError as error:
    print("comparing them: TypeError:", error)

# Part 2: give it a zone, then bring both to UTC
local = timezone(timedelta(hours=1))
print("in UTC:", with_zone.astimezone(timezone.utc), "and", without.replace(tzinfo=local).astimezone(timezone.utc))

# Part 3: two sources, one shape
CAMERA = ["15:18:40 person at the back door", "15:21:05 person with a box"]          # UTC, but the clock is 2 minutes slow
SCANNER = ["16:19 parcel 88 arrives", "16:26 parcel 88 is missing"]                  # local time, UTC + 1 hour


def load_camera(lines: list[str]) -> list[dict]:
    events = []
    for line in lines:
        when = datetime.strptime("2026-12-05 " + line[:8], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        events.append({"time": when + timedelta(minutes=2), "source": "camera", "what": line[9:]})
    return events


def load_scanner(lines: list[str]) -> list[dict]:
    events = []
    for line in lines:
        when = datetime.strptime("2026-12-05 " + line[:5], "%Y-%m-%d %H:%M").replace(tzinfo=local)
        events.append({"time": when.astimezone(timezone.utc), "source": "scanner", "what": line[6:]})
    return events


events = load_camera(CAMERA) + load_scanner(SCANNER)
events.sort(key=lambda e: e["time"])
print("the timeline, in UTC:")
for e in events:
    print(f"  {e['time']:%H:%M:%S}  {e['source']:8} {e['what']}")
