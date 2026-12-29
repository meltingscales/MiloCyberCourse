"""5s: a report about the tickets of a week, in five small functions.

Each line of tickets.txt has four parts, with a semicolon between them: the id, the priority, the subject, and the minutes it took.

    T-102;high;nobody can log in;95

Some lines are empty or broken: skip them. The finished program prints:

    tickets: 5
    high: 2
    low: 2
    medium: 1
    slowest: T-103

Write one function, run the file, and compare. Only then write the next one.
Run it in this folder:  py exercise.py
"""


def parse_ticket(line: str) -> dict | None:
    """Take one line apart, and give back a dictionary with four keys:

        {"id": "T-102", "priority": "high", "subject": "nobody can log in", "minutes": 95}

    minutes is a number. If the line doesn't have exactly four parts, or the minutes are no whole number, give back None.
    """
    # FILLMEIN hint: line.strip().split(";")   Then check how many parts there are.
    raise NotImplementedError("FILLMEIN")


def read_tickets(path: str) -> list[dict]:
    """Give back a list with the dictionary of each good line of the file. Leave out the lines that parse_ticket can't read."""
    raise NotImplementedError("FILLMEIN")


def count_priorities(tickets: list[dict]) -> dict[str, int]:
    """tickets is a list of dictionaries. Give back a dictionary: how many tickets are there for each priority?"""
    raise NotImplementedError("FILLMEIN")


def slowest(tickets: list[dict]) -> str | None:
    """Give back the id of the ticket with the most minutes, or None for an empty list. If two are equal, take the first one."""
    raise NotImplementedError("FILLMEIN")


def make_report(tickets: list[dict]) -> list[str]:
    """Give back the report as a list of texts, one for each line. The priorities are in alphabetical order.

    For an empty list, that's ["tickets: 0", "slowest: None"].
    """
    # FILLMEIN hint: use count_priorities and slowest here
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    print("one line: ", parse_ticket("T-102;high;nobody can log in;95"))
    tickets = read_tickets("tickets.txt")
    print("good lines:", len(tickets))
    for row in make_report(tickets):
        print(row)


if __name__ == "__main__":
    main()
