"""10c demo: two logs, two clocks, one timeline. Run it:  py demo.py

A made-up building: the door writes UTC, and the camera writes local time (2 hours ahead of UTC) with a clock that is 5 minutes slow.
"""
from datetime import datetime, timedelta

DOOR = """2026-05-04 07:58:10 card 17 opens the door
2026-05-04 08:03:40 card 17 opens the door
2026-05-04 08:20:05 card 22 opens the door"""

CAMERA = """2026-05-04 09:54:00 a person in a red coat walks in
2026-05-04 09:59:15 nobody in sight
2026-05-04 10:16:00 two people walk in"""

# What to add to each clock to get UTC. The camera: 2 hours back, and 5 minutes forward because it's slow.
TO_UTC = {"door": timedelta(0), "camera": timedelta(hours=-2, minutes=5)}


def read(name: str, text: str) -> list[tuple[datetime, str, str]]:
    """Every line as (time in UTC, source, what happened)."""
    lines = []
    for line in text.splitlines():
        time = datetime.strptime(line[:19], "%Y-%m-%d %H:%M:%S")
        lines.append((time + TO_UTC[name], name, line[20:]))
    return lines


def main() -> None:
    timeline = read("door", DOOR) + read("camera", CAMERA)
    timeline.sort()                              # the time comes first in every line, so this sorts by time
    for time, source, what in timeline:
        print(time, f"{source:<7}", what)

    cards = [what.split()[1] for _, source, what in timeline if source == "door"]
    print()
    print("times the door opened:", len(cards))
    print("different cards:      ", len(set(cards)))   # a set keeps every value once


if __name__ == "__main__":
    main()
