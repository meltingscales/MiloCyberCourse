"""5m: three functions for the help desk. Each one gives its answer back with return, and prints nothing.

Run it:  py exercise.py     The lines at the bottom try your functions. Behind each one you see what it should print.
"""


def mail_address(name: str, domain: str) -> str:
    """mail_address("Ada", "Example.com") gives back "ada@example.com": all in small letters."""
    raise NotImplementedError("FILLMEIN")


def priority(people: int, stopped: bool) -> str:
    """How urgent is a ticket? people is the number of people who have the problem. stopped is True when they can't work at all.

    10 people or more, and they can't work  ->  "high"
    only one of the two                     ->  "medium"
    neither of them                         ->  "low"
    """
    raise NotImplementedError("FILLMEIN")


def average(minutes: list[int]) -> float:
    """The average of a list of numbers: average([10, 20]) gives back 15.0. For an empty list, give back 0."""
    # FILLMEIN hint: take care of the empty list first, with a return of its own
    raise NotImplementedError("FILLMEIN")


print(mail_address("Ada", "Example.com"))   # ada@example.com
print(priority(25, True))                   # high
print(priority(1, True))                    # medium
print(priority(3, False))                   # low
print(average([10, 20, 60]))                # 30.0
print(average([]))                          # 0
