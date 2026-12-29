"""5n: failed logins per account.

Run it:  py exercise.py     The lines at the bottom try your functions. Behind each one you see what it should print.
"""


def count_failed(names: list[str]) -> dict[str, int]:
    """names is a list with one name for each failed login. Give back a dictionary: how many are there for each name?

    count_failed(["kim", "Admin", "admin"]) gives back {"kim": 1, "admin": 2}.
    Capital letters don't matter: the keys are all in small letters.
    """
    raise NotImplementedError("FILLMEIN")


def over_limit(counts: dict[str, int], limit: int) -> list[str]:
    """Which accounts have MORE than limit failed logins? Give back a list of the names, in alphabetical order."""
    raise NotImplementedError("FILLMEIN")


def top_account(counts: dict[str, int]) -> str | None:
    """The name with the most failed logins. If several have the same number, the one that comes first in the dictionary.

    An empty dictionary gives back None.
    """
    # FILLMEIN hint: remember the best name and the best number so far, and compare each account with them
    raise NotImplementedError("FILLMEIN")


failed = ["kim", "Admin", "admin", "ben", "ADMIN", "kim"]
counts = count_failed(failed)
print(counts)                  # {'kim': 2, 'admin': 3, 'ben': 1}
print(over_limit(counts, 1))   # ['admin', 'kim']
print(top_account(counts))     # admin
print(top_account({}))         # None
