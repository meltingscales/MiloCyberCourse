"""9k demo: what a bike app knows about you. The data is in the folder demo_data.

Run it from this folder:  py demo.py          or for one bike only:  py demo.py Gale
"""
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent

print("sys.argv has", len(sys.argv), "entries")
wanted = sys.argv[1] if len(sys.argv) > 1 else None

rides = []
for path in sorted((HERE / "demo_data").glob("rides_*.json")):
    with open(path, encoding="utf-8") as f:
        part = json.load(f)
    print(path.name, "is a", type(part).__name__, "with", len(part), "entries")
    rides.extend(part)

print("the first one:", rides[0])
if wanted:
    rides = [ride for ride in rides if ride["bike"] == wanted]
for ride in rides:
    when = datetime.strptime(ride["ts"], "%Y-%m-%dT%H:%M:%SZ")
    print(f"{when:%a %H:%M} UTC  {ride['metres'] / 1000:.1f} km  {ride['bike']}")
