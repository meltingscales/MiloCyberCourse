"""5x, version B, part 2: whose backup failed?

Each line of b2_backups.txt has three parts with a comma between them: the day, the computer, and   ok   or   failed

    mon,mail-01,failed

Write the four functions. main() is done. The finished program prints:

    entries: 8
    days: 3
    failed: {'mail-01': 3, 'files': 1}
    worst: mail-01

Run it in this folder:  py b2_backups.py
"""


def read_backups(path: str) -> list[dict[str, str]]:
    """Read the file. Give back a list with a dictionary for each entry:

        {"day": "mon", "computer": "mail-01", "result": "failed"}

    Skip every line that doesn't have exactly three parts.
    """
    raise NotImplementedError("FILLMEIN")


def count_days(backups: list[dict[str, str]]) -> int:
    """How many DIFFERENT days are in the list of backups?"""
    raise NotImplementedError("FILLMEIN")


def failed_per_computer(backups: list[dict[str, str]]) -> dict[str, int]:
    """A dictionary: how many backups of each computer failed? Computers without a failed backup aren't in it."""
    raise NotImplementedError("FILLMEIN")


def worst(counts: dict[str, int]) -> str | None:
    """The computer with the most failed backups. If several are equal, the first one. None for an empty dictionary."""
    raise NotImplementedError("FILLMEIN")


def main() -> None:
    backups = read_backups("b2_backups.txt")
    failed = failed_per_computer(backups)
    print("entries:", len(backups))
    print("days:", count_days(backups))
    print("failed:", failed)
    print("worst:", worst(failed))


if __name__ == "__main__":
    main()
