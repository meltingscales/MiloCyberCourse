"""5q: use modules: datetime, a random generator, and blocklist.py from this folder.

Run it:  py exercise.py     The lines at the bottom try your functions. Behind most of them you see what they should print.
"""
import random

# FILLMEIN: two imports are missing. You need   date   from the module datetime, and the module   blocklist


def password_age(changed: str, today: str) -> int:
    """How many days ago was the password changed? Both are texts: password_age("2026-01-30", "2026-02-02") gives back 3."""
    raise NotImplementedError("FILLMEIN")


def spot_check(rng: random.Random, names: list[str], count: int) -> list[str]:
    """Pick somebody from the list, count times, and give back the list of the picked names.

    rng is a random generator. Use rng.choice(names) for each pick. The same name may come twice.
    """
    raise NotImplementedError("FILLMEIN")


def gate(address: str) -> str:
    """Give back "blocked" if the address is in the set BLOCKED of the module blocklist, otherwise "allowed"."""
    raise NotImplementedError("FILLMEIN")


if __name__ == "__main__":
    print(password_age("2026-01-30", "2026-02-02"))                         # 3
    print(spot_check(random.Random(1), ["ada", "ben", "kim", "zoe"], 3))    # ['ben', 'ada', 'kim']
    print(gate("203.0.113.9"))                                              # blocked
    print(gate("192.0.2.1"))                                                # allowed
