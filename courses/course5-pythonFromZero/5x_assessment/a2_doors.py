"""5x, version A, part 2: who was refused at a door?

Each line of a2_doors.txt has four parts with a semicolon between them: the time, the name, the door, and   ok   or   denied

    08:05;ben;server room;denied

Write the four functions. main() is done. The finished program prints:

    entries: 7
    doors: 4
    denied: {'ben': 3, 'zoe': 1}
    to check: ['ben']

Run it in this folder:  py a2_doors.py
"""


def read_events(path: str) -> list[dict[str, str]]:
    """Read the file. Give back a list with a dictionary for each entry:

        {"time": "08:05", "name": "ben", "door": "server room", "result": "denied"}

    Skip every line that doesn't have exactly four parts.
    """
    raise NotImplementedError("FILLMEIN")


def count_doors(events: list[dict[str, str]]) -> int:
    """How many DIFFERENT doors are in the list of events?"""
    raise NotImplementedError("FILLMEIN")


def denied_per_person(events: list[dict[str, str]]) -> dict[str, int]:
    """A dictionary: how often was each person refused? People who were never refused aren't in it."""
    raise NotImplementedError("FILLMEIN")


def to_check(counts: dict[str, int], limit: int) -> list[str]:
    """The names with limit refusals OR MORE, as a list in alphabetical order."""
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    events = read_events("a2_doors.txt")
    denied = denied_per_person(events)
    print("entries:", len(events))
    print("doors:", count_doors(events))
    print("denied:", denied)
    print("to check:", to_check(denied, 2))


if __name__ == "__main__":
    main()
