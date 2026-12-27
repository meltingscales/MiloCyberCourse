"""trackG-sql's practice databases, as SQL text (CREATE TABLE + INSERT).

`build(name, seed)` is deterministic. Seed 0 is the version shipped in courses/trackG-sql; the grader also runs queries on other
seeds, so a query has to really work. Write the shipped files again after changing this:  python3 grader/trackg_data.py
"""
from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

SHIPPED = {"helpdesk": "courses/trackG-sql/helpdesk.db.sql", "shop": "courses/trackG-sql/G8_auto_shop/shop.db.sql"}
FIRST = ["Ana", "Ben", "Chloe", "Dev", "Elif", "Finn", "Grace", "Hugo", "Iris", "Jonas", "Kira", "Liam", "Maya", "Noor", "Omar", "Priya"]
LAST = ["Lopez", "Okafor", "Martin", "Patel", "Yilmaz", "Berg", "Kim", "Silva", "Novak", "Weber", "Sato", "Walsh"]

HELPDESK = """\
CREATE TABLE people (
  id    INTEGER PRIMARY KEY,
  name  TEXT,
  team  TEXT,
  email TEXT
);
CREATE TABLE computers (
  id           INTEGER PRIMARY KEY,
  name         TEXT,
  os           TEXT,
  disk_free_gb INTEGER,
  owner_id     INTEGER REFERENCES people(id)     -- NULL: nobody owns it
);
CREATE TABLE tickets (
  id          INTEGER PRIMARY KEY,
  computer_id INTEGER REFERENCES computers(id),
  category    TEXT,
  priority    TEXT,
  hours       REAL,                              -- time spent on it
  opened      TEXT
);
-- Copied from an old spreadsheet, so every column except id is text, and it is messy.
CREATE TABLE old_tickets (
  id     INTEGER PRIMARY KEY,
  team   TEXT,
  email  TEXT,
  note   TEXT,
  hours  TEXT,
  cost   TEXT,
  opened TEXT,
  closed TEXT
);
"""
SHOP = """\
CREATE TABLE customers (
  id   INTEGER PRIMARY KEY,
  name TEXT
);
CREATE TABLE cars (
  id          INTEGER PRIMARY KEY,
  customer_id INTEGER REFERENCES customers(id),
  plate       TEXT,
  make        TEXT
);
CREATE TABLE mechanics (
  id          INTEGER PRIMARY KEY,
  name        TEXT,
  hourly_cost REAL                               -- what one hour of this mechanic's work costs the shop
);
CREATE TABLE jobs (
  id          INTEGER PRIMARY KEY,
  car_id      INTEGER REFERENCES cars(id),
  mechanic_id INTEGER REFERENCES mechanics(id),
  kind        TEXT,
  dropped_off TEXT,
  picked_up   TEXT,                              -- NULL: the car is still in the shop
  hours       REAL,                              -- hours of work
  price       REAL,                              -- what the customer is charged
  paid_on     TEXT                               -- NULL: not paid yet
);
CREATE TABLE parts (
  id     INTEGER PRIMARY KEY,
  job_id INTEGER REFERENCES jobs(id),            -- a job can use several parts, or none
  name   TEXT,
  cost   REAL
);
"""


def _insert(table: str, rows: list[tuple]) -> str:
    def value(v) -> str:
        return "NULL" if v is None else str(v) if isinstance(v, (int, float)) else "'" + v.replace("'", "''") + "'"
    return f"\nINSERT INTO {table} VALUES\n" + ",\n".join("  (" + ", ".join(map(value, r)) + ")" for r in rows) + ";\n"


def _names(rng: random.Random, n: int) -> list[str]:
    return [f"{a} {b}" for a, b in zip(rng.sample(FIRST, n), rng.choices(LAST, k=n))]


def _stamp(t: datetime) -> str:
    return t.strftime("%Y-%m-%d %H:%M")


def _helpdesk(rng: random.Random) -> dict[str, list[tuple]]:
    teams = ["Finance", "IT", "Sales", "Support"]
    names = _names(rng, 12)
    people = [(i, n, teams[i % 4] if i < 5 else rng.choice(teams), n.lower().replace(" ", ".") + "@example.com") for i, n in enumerate(names, 1)]
    owners = rng.sample(range(1, 13), 9)          # three people without a computer
    owners += [owners[0], None, None, None]       # one person with two, three computers without an owner
    rng.shuffle(owners)
    computers = [(i, f"PC-{100 + i}", rng.choice(["Windows 11", "Windows 11", "Windows 10", "Ubuntu 24.04"]),
                  rng.choice([5, 8, 12, 17, 19, 20, 35, 60, 120, 240]), owner) for i, owner in enumerate(owners, 1)]
    quiet = rng.sample(range(1, 14), 3)           # computers that never had a ticket
    busy = [c for c in range(1, 14) if c not in quiet]
    start = datetime(2026, 11, 2, 8)
    tickets = []
    for i in range(1, 31):
        start += timedelta(minutes=30 * rng.randint(4, 30))
        tickets.append((i, rng.choice(busy), rng.choice(["password", "password", "password", "printer", "network", "network", "software", "malware"]),
                        rng.choice(["low", "medium", "medium", "high"]), rng.choice([0.5, 0.5, 1.0, 1.5, 2.0, 3.0, 4.5]), _stamp(start)))
    old = []
    notes = ["Forgot password", "Printer jam on floor 2", "PASSWORD reset", "Cannot reach the wifi", "New laptop", "Password expired again", "Strange pop-up"]
    for i in range(1, 16):
        team, name = rng.choice(teams), rng.choice(names).lower().replace(" ", ".")
        opened = datetime(2026, 9, 1, 8) + timedelta(minutes=30 * rng.randint(0, 1400))
        old.append((i, rng.choice(["{}", " {}", "{}  ", "  {} "]).format(rng.choice([team, team.upper(), team.lower()])),
                    f"{name}@{rng.choice(['example.com', 'example.com', 'example.org', 'Example.org', 'example.net'])}", rng.choice(notes),
                    rng.choice(["0.5", "1", "2.5", "9", "10", "12", "24"]),
                    f"${rng.choice([15, 40, 75, 120, 980, 1250, 2400])}.{rng.choice(['00', '50', '99'])}",
                    _stamp(opened), _stamp(opened + timedelta(minutes=30 * rng.randint(1, 300)))))
    old = [(*r[:5], f"${float(r[5][1:]):,.2f}", *r[6:]) for r in old]
    return {"people": people, "computers": computers, "tickets": tickets, "old_tickets": old}


def _helpdesk_ok(t: dict[str, list[tuple]]) -> bool:
    """Every exercise has something to find, and the usual mistake gives a different answer."""
    hours: dict[str, float] = {}
    for r in t["tickets"]:
        hours[r[2]] = hours.get(r[2], 0) + r[4]
    old = t["old_tickets"]
    return (2 <= sum(r[3] < 20 for r in t["computers"]) <= 9 and any(r[3] == 20 for r in t["computers"])
            and len({r[1] for r in t["people"]}) == 12 and len({r[2] for r in t["people"]}) == 4
            and 1 <= sum(h > 10 for h in hours.values()) < len(hours) and 10 not in hours.values()
            and sum(r[3] == "high" for r in t["tickets"]) >= 4
            and any(c[4] is None and any(k[1] == c[0] for k in t["tickets"]) for c in t["computers"])
            and {"9", "10"} <= {r[4] for r in old} and any("," in r[5] for r in old) and any("Example" in r[2] for r in old)
            and 2 <= sum("password" in r[3].lower() for r in old) <= 12 and any("PASSWORD" in r[3] for r in old))


def _shop(rng: random.Random) -> dict[str, list[tuple]]:
    customers = [(i, n) for i, n in enumerate(_names(rng, 9), 1)]
    cars = [(i, i if i <= 9 else rng.randint(1, 9), f"{rng.choice('ABCDEFGH')}{rng.choice('KLMNPRST')}-{rng.randint(100, 999)}",
             rng.choice(["Toyota", "Ford", "Volvo", "Honda", "Fiat"])) for i in range(1, 13)]
    mechanics = [(i, n, c) for i, (n, c) in enumerate(zip(_names(rng, 4), [28.0, 32.0, 35.0, 41.0]), 1)]
    kinds = {"oil change": (0.5, 90, [("oil", 24), ("oil filter", 9)]), "brakes": (3.0, 340, [("brake pads", 85), ("brake discs", 120)]),
             "tires": (1.5, 460, [("tire", 78), ("tire", 78), ("tire", 78), ("tire", 78)]), "inspection": (1.0, 70, []),
             "engine": (8.0, 900, [("gasket", 60), ("timing belt", 140), ("water pump", 95)])}
    jobs, parts, when = [], [], datetime(2026, 11, 2, 8)
    for i in range(1, 31):
        kind = list(kinds)[i % 5] if i <= 10 else rng.choice(list(kinds))
        hours, price, needs = kinds[kind]
        hours += rng.choice([0, 0, 0.5, 1.0, 2.5])
        when += timedelta(minutes=30 * rng.randint(2, 24))
        done = when + timedelta(minutes=30 * int(hours * 2 + rng.randint(1, 60)))
        gone = i <= 26 or rng.random() < 0.3
        paid = gone and rng.random() < 0.75
        jobs.append((i, rng.randint(1, 12), rng.randint(1, 4), kind, _stamp(when), _stamp(done) if gone else None, hours,
                     float(price + rng.randint(-30, 30)), done.strftime("%Y-%m-%d") if paid else None))
        for name, cost in needs[:rng.randint(1, 4)]:
            parts.append((len(parts) + 1, i, name, float(cost + rng.randint(-4, 9))))
    return {"customers": customers, "cars": cars, "mechanics": mechanics, "jobs": jobs, "parts": parts}


def _shop_ok(t: dict[str, list[tuple]]) -> bool:
    waits: dict[str, list[float]] = {}
    work = dict.fromkeys(range(1, 5), 0.0)
    cost = {m[0]: m[2] for m in t["mechanics"]}
    profits = []
    for j in t["jobs"]:
        work[j[2]] += j[6]
        profits.append(j[7] - j[6] * cost[j[2]] - sum(p[3] for p in t["parts"] if p[1] == j[0]))
        if j[5]:
            waits.setdefault(j[3], []).append((datetime.fromisoformat(j[5]) - datetime.fromisoformat(j[4])).total_seconds() / 3600)
    means = sorted(sum(w) / len(w) for w in waits.values())
    unpaid = [j[7] for j in t["jobs"] if j[5] and not j[8]]
    return (len(means) == 5 and all(b - a > 0.3 for a, b in zip(means, means[1:])) and len(set(work.values())) == 4 and all(work.values())
            and 2 <= sum(p < 0 for p in profits) <= 8 and len(set(profits)) == len(profits)
            and 3 <= len(unpaid) == len(set(unpaid)) and any(j[5] is None for j in t["jobs"]) and len({c[2] for c in t["cars"]}) == 12)


def build(name: str, seed: int) -> str:
    schema, make, ok = {"helpdesk": (HELPDESK, _helpdesk, _helpdesk_ok), "shop": (SHOP, _shop, _shop_ok)}[name]
    rng = random.Random(f"{name}-{seed}")
    while not ok(tables := make(rng)):
        pass
    return f"-- Practice data (made up). You don't need to change this file: every query starts from a fresh copy of it.\n{schema}" \
        + "".join(_insert(table, rows) for table, rows in tables.items())


if __name__ == "__main__":
    for db, rel in SHIPPED.items():
        path = Path(__file__).resolve().parent.parent / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(build(db, 0).encode())
        print("wrote", rel)
