"""9g guided practice: questions about bikes.csv. Fill in the four functions, then run it:  py guided.py

Each of them is one or two lines, without a loop.
"""
from pathlib import Path

import pandas as pd

BIKES = Path(__file__).parent / "bikes.csv"


def heavy(df, kilograms):
    """The models that weigh more than this, as a list, in the order of the table."""
    raise NotImplementedError("FILLMEIN")


def add_sale(df):
    """Give df a new column "sale": the price minus 100. Return df."""
    raise NotImplementedError("FILLMEIN")


def cheapest(df, n):
    """The models with the n lowest prices, cheapest first. The same price: from A to Z."""
    raise NotImplementedError("FILLMEIN")


def mean_price_per_year(df):
    """{2024: 1280.0, 2025: ...}: the mean price of each year, as a dictionary."""
    raise NotImplementedError("FILLMEIN")


# ---------------- the checks: nothing to change below this line ----------------
def check(name, call, expected):
    try:
        got = call()
    except NotImplementedError:
        print(f"todo     {name}")
    except Exception as error:
        print(f"not yet  {name}: Python says {type(error).__name__}: {error}")
    else:
        print(f"ok       {name}" if got == expected else f"not yet  {name}: expected {expected!r}, got {got!r}")


if __name__ == "__main__":
    check("heavy, 13 kg", lambda: heavy(pd.read_csv(BIKES), 13), ["Fjord", "Harbor One", "Harbor Cargo"])
    check("add_sale", lambda: add_sale(pd.read_csv(BIKES))["sale"].to_list()[:3], [640, 1790, 590])
    check("cheapest, 2", lambda: cheapest(pd.read_csv(BIKES), 2), ["Harbor One", "Fjord"])
    check("cheapest, 6", lambda: cheapest(pd.read_csv(BIKES), 6)[4:], ["Gale", "Summit"])
    check("mean price per year", lambda: mean_price_per_year(pd.read_csv(BIKES)), {2024: 1280.0, 2025: 1865.0})
