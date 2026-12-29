"""5r: read a login log, and write a short report.

Each line of login.txt has a time, OK or FAIL, and a name:

    08:03 FAIL kim

Run it in this folder:  py exercise.py     Then open report_out.txt. It should look like this:

    admin: 4
    ben: 1
    kim: 2
    total: 7
"""


def count_failed(path: str) -> dict[str, int]:
    """Read the file at path. Give back a dictionary: how many FAIL lines are there for each name?

    Skip empty lines. A name without a FAIL isn't in the dictionary.
    """
    raise NotImplementedError("FILLMEIN")


def write_report(path: str, counts: dict[str, int]) -> None:
    """Write a NEW file: one line   name: number   for each name in counts, in alphabetical order, and at the end   total: number"""
    # FILLMEIN hint: every line needs its line break
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    failed = count_failed("login.txt")
    print(failed)                             # {'kim': 2, 'admin': 4, 'ben': 1}
    write_report("report_out.txt", failed)
    print("written: report_out.txt")
