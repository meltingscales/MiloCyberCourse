"""9m: one timeline out of three logs. Harbor Bikes, 3 December 2026.

Ruth, the director: "Our supplier called. The bank details in our file are different since this morning,
and Mia says that she didn't change them. What happened?"

Three sources, three ways to write a time:
  vpn.log         2026-12-03T05:09:12Z LOGIN FAIL account=omar from=203.0.113.77     UTC. This clock is right
  fileserver.log  [03/Dec/2026:06:20:31 +0100] mia READ price_list.pdf               its clock is 6 minutes fast
  door.csv        03.12.2026 07:42:10,Omar,side door,in                              local time (UTC + 1 hour). This clock is right
Each file has a few broken lines. Skip them.

Every loader gives back a list of events, and every event has the same four keys:
  {"time": a datetime in UTC, "source": "vpn" or "files" or "door", "who": "mia" (small letters), "what": a short text}

Expected output of `py timeline.py`:
    events: 12 + 63 + 10 = 85
    the account mia until 08:00 UTC:
      05:10:03  vpn    LOGIN FAIL from 203.0.113.77
      05:12:44  vpn    LOGIN ok from 203.0.113.77
      05:14:31  files  READ price_list.pdf
      05:16:02  files  READ customers.xlsx
      05:17:40  files  READ suppliers.xlsx
      05:19:05  files  READ bank_details.xlsx
      05:31:26  files  WRITE bank_details.xlsx
      05:33:48  files  DELETE bank_details_old.xlsx
      05:41:10  vpn    LOGOUT ok from 203.0.113.77
      06:58:30  door   in, front door
      07:29:58  files  READ newsletter.docx
      07:50:45  files  READ orders_december.xlsx
    everybody, 15 minutes around Mia's badge: 4 events
"""
import csv
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).parent
FILESERVER_FAST = 6  # minutes

VPN = re.compile(r"(?P<time>\S+Z) (?P<what>LOGIN|LOGOUT) (?P<result>ok|FAIL) account=(?P<who>\w+) from=(?P<ip>\S+)")
FILES = re.compile(r"\[(?P<time>[^\]]+)\] (?P<who>\w+) (?P<what>READ|WRITE|DELETE) (?P<file>\S+)")


def to_utc(text: str, fmt: str, offset_hours: int = 0, minutes_fast: int = 0) -> datetime:
    """Turn a written time into a datetime in UTC.

    1. Read it with strptime and fmt.
    2. If it has no time zone (its .tzinfo is None), give it one: UTC + offset_hours.
    3. Bring it to UTC with .astimezone(timezone.utc).
    4. A clock that is fast shows a time that's too late: take minutes_fast away.
    """
    raise NotImplementedError("FILLMEIN")


def load_vpn(path: Path) -> list[dict]:
    """Events of the VPN. "what" is like "LOGIN ok from 203.0.113.77". The format of the time: "%Y-%m-%dT%H:%M:%S%z" """
    raise NotImplementedError("FILLMEIN")


def load_files(path: Path) -> list[dict]:
    """Events of the file server. "what" is like "READ price_list.pdf". Its clock is FILESERVER_FAST minutes fast."""
    raise NotImplementedError("FILLMEIN")


def load_door(path: Path) -> list[dict]:
    """Events of the door: a CSV with the columns time, person, door, direction. "what" is like "in, front door".

    The times have no zone in them: they are UTC + 1 hour. A broken row has a time that doesn't fit: catch the ValueError.
    """
    raise NotImplementedError("FILLMEIN")


def merge(lists: list[list[dict]]) -> list[dict]:
    """One list with all events of these lists, sorted by time. The same time: by source, from A to Z."""
    raise NotImplementedError("FILLMEIN")


def around(events: list[dict], when: datetime, minutes: int) -> list[dict]:
    """The events from `minutes` before `when` to `minutes` after it, both ends included. The order stays."""
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    sources = [load_vpn(HERE / "vpn.log"), load_files(HERE / "fileserver.log"), load_door(HERE / "door.csv")]
    events = merge(sources)
    print("events:", " + ".join(str(len(part)) for part in sources), "=", len(events))
    mia = [e for e in events if e["who"] == "mia"]
    print("the account mia until 08:00 UTC:")
    for e in mia:
        if e["time"].hour < 8:
            print(f"  {e['time']:%H:%M:%S}  {e['source']:5}  {e['what']}")
    first_door = [e for e in mia if e["source"] == "door"][0]["time"]
    print("everybody, 15 minutes around Mia's badge:", len(around(events, first_door, 15)), "events")


if __name__ == "__main__":
    main()
