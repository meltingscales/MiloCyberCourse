"""5x, version A, part 3: this program has THREE bugs, one in each function. Find them, and repair them.

It checks a list of passwords (made up, of course). It should print:

    too short: 2
    longest: 25 letters
    percent: 50.0
    percent of nothing: 0.0

Use the debugger, and test the functions with other lists too.
Repair the functions, and don't write new ones: a small change is enough for each bug.

FILLMEIN: delete this line when you have repaired all three.
"""


def count_short(passwords: list[str]) -> int:
    """How many passwords have fewer than 12 characters?"""
    for password in passwords:
        count = 0
        if len(password) < 12:
            count += 1
    return count


def longest(passwords: list[str]) -> int:
    """The length of the longest password, 0 for an empty list."""
    most = 0
    for i in range(1, len(passwords)):
        if len(passwords[i]) > most:
            most = len(passwords[i])
    return most


def percent(part: int, total: int) -> float:
    """How many percent of total is part? If total is 0, the answer is 0.0."""
    return part / total * 100


if __name__ == "__main__":
    examples = ["river-lamp-yellow-bicycle", "summer", "three green umbrellas", "kim1998"]
    short = count_short(examples)
    print("too short:", short)
    print("longest:", longest(examples), "letters")
    print("percent:", percent(short, len(examples)))
    print("percent of nothing:", percent(0, 0))
