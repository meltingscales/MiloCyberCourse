"""trackG-sql's practice databases, as SQL text (CREATE TABLE + INSERT).

`build(name, seed)` is deterministic. Seed 0 is the version shipped in courses/trackG-sql; the grader also runs queries on other
seeds, so a query has to really work. Write the shipped files again after changing this:  python3 grader/trackg_data.py
"""
from __future__ import annotations

import random
from datetime import datetime, timedelta
from pathlib import Path

_T = "courses/trackG-sql"
SHIPPED = {"helpdesk": f"{_T}/helpdesk.db.sql", "shop": f"{_T}/G8_auto_shop/shop.db.sql", "fishery": f"{_T}/G9_fishery/fishery.db.sql",
           "logins": f"{_T}/G10_login_audit/logins.db.sql", "patches": f"{_T}/G11_patches/patches.db.sql",
           "library": f"{_T}/G12_assessment/library.db.sql"}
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


FISHERY = """\
CREATE TABLE boats (
  id     INTEGER PRIMARY KEY,
  name   TEXT,
  harbor TEXT
);
CREATE TABLE species (
  id       INTEGER PRIMARY KEY,
  name     TEXT,
  quota_kg INTEGER                               -- how much may be caught this year, by all boats together
);
CREATE TABLE trips (
  id       INTEGER PRIMARY KEY,
  boat_id  INTEGER REFERENCES boats(id),
  season   TEXT,
  departed TEXT,
  returned TEXT
);
-- What each trip reported: one row per species. A trip without rows here didn't send in its report.
CREATE TABLE catches (
  id         INTEGER PRIMARY KEY,
  trip_id    INTEGER REFERENCES trips(id),
  species_id INTEGER REFERENCES species(id),
  weight     TEXT                                -- typed in by hand, like '1,250 kg'
);
"""
LOGINS = """\
CREATE TABLE staff (
  id      INTEGER PRIMARY KEY,
  name    TEXT,
  left_on TEXT                                   -- the last working day. NULL: still works here
);
CREATE TABLE accounts (
  id       INTEGER PRIMARY KEY,
  username TEXT,                                 -- always lowercase
  staff_id INTEGER REFERENCES staff(id)
);
-- Every attempt to log in. The username is what somebody typed: capitals differ, and the account may not even exist.
CREATE TABLE logins (
  id        INTEGER PRIMARY KEY,
  logged_at TEXT,
  username  TEXT,
  source    TEXT,                                -- the IP address it came from
  result    TEXT                                 -- 'ok' or 'failed'
);
"""
PATCHES = """\
CREATE TABLE computers (
  id         INTEGER PRIMARY KEY,
  name       TEXT,
  department TEXT,
  owner      TEXT                                -- NULL: nobody owns it
);
CREATE TABLE patches (
  id       INTEGER PRIMARY KEY,
  name     TEXT,
  severity TEXT,                                 -- critical or normal, but the capitals differ
  released TEXT
);
-- One row for each patch that is on a computer. A patch that's missing has no row.
CREATE TABLE installed (
  computer_id  INTEGER REFERENCES computers(id),
  patch_id     INTEGER REFERENCES patches(id),
  installed_on TEXT
);
"""
LIBRARY = """\
CREATE TABLE members (
  id     INTEGER PRIMARY KEY,
  name   TEXT,
  city   TEXT,
  joined TEXT
);
CREATE TABLE books (
  id    INTEGER PRIMARY KEY,
  title TEXT,
  genre TEXT,
  pages INTEGER
);
CREATE TABLE loans (
  id        INTEGER PRIMARY KEY,
  book_id   INTEGER REFERENCES books(id),
  member_id INTEGER REFERENCES members(id),
  borrowed  TEXT,
  returned  TEXT                                 -- NULL: not back yet
);
-- Copied from an old spreadsheet: every column except id is text, and it is messy.
CREATE TABLE old_fines (
  id     INTEGER PRIMARY KEY,
  member TEXT,
  amount TEXT,
  note   TEXT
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


def _hours(a: str, b: str) -> float:
    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() / 3600


def _apart(values, gap: float) -> bool:
    values = sorted(values)
    return all(b - a > gap for a, b in zip(values, values[1:]))


def _fishery(rng: random.Random) -> dict[str, list[tuple]]:
    boats = [(i, n, rng.choice(["Northport", "Eastbay", "Skerry"])) for i, n in
             enumerate(rng.sample(["Sea Otter", "Blue Anna", "Stormbird", "Gull", "Marigold", "Old Tom", "Northern Star", "Pelican"], 6), 1)]
    quotas = {"cod": 24000, "haddock": 15000, "herring": 40000, "mackerel": 30000, "plaice": 9000, "sole": 6000}
    species = [(i, n, q) for i, (n, q) in enumerate(quotas.items(), 1)]
    uncaught = rng.randint(1, 6)
    trips, catches = [], []
    silent = rng.sample(range(1, 25), rng.randint(3, 5))
    for i in range(1, 25):
        season, month = [("winter", 1), ("spring", 4), ("summer", 7), ("autumn", 10)][(i - 1) // 6]
        out = datetime(2026, month, 2 + (i - 1) % 6 * 4, rng.randint(3, 8))
        trips.append((i, i if i <= 6 else rng.randint(1, 6), season, _stamp(out), _stamp(out + timedelta(minutes=30 * rng.randint(16, 96)))))
        if i in silent:
            continue
        for s in sorted(rng.sample([s for s in range(1, 7) if s != uncaught], rng.randint(1, 4))):
            kg = max(40, round(species[s - 1][2] / 14 * rng.uniform(0.3, 1.9), -1))
            catches.append((len(catches) + 1, i, s, rng.choice(["{:,.0f} kg", "{:,.0f} kg", "{:,.0f}kg", " {:,.0f} kg", "{:,.0f} KG"]).format(kg)))
    return {"boats": boats, "species": species, "trips": trips, "catches": catches}


def _fishery_ok(t: dict[str, list[tuple]]) -> bool:
    kg_of = {c[0]: float(c[3].lower().replace(",", "").replace("kg", "")) for c in t["catches"]}
    trip_kg: dict[int, float] = {}
    kind_kg = dict.fromkeys((s[0] for s in t["species"]), 0.0)
    for c in t["catches"]:
        trip_kg[c[1]] = trip_kg.get(c[1], 0) + kg_of[c[0]]
        kind_kg[c[2]] += kg_of[c[0]]
    rates = {}
    for b in t["boats"]:
        mine = [r for r in t["trips"] if r[1] == b[0] and r[0] in trip_kg]
        if not mine:
            return False
        rates[b[0]] = sum(trip_kg[r[0]] for r in mine) / sum(_hours(r[3], r[4]) for r in mine)
    used = [100 * kind_kg[s[0]] / s[2] for s in t["species"]]
    silent = {r[1] for r in t["trips"] if r[0] not in trip_kg}
    return (_apart(rates.values(), 0.3) and _apart(used, 0.3) and sum(u == 0 for u in used) == 1 and 1 <= sum(u > 100 for u in used) <= 2
            and len(silent) >= 2 and any("," in c[3] for c in t["catches"]))


def _logins(rng: random.Random) -> dict[str, list[tuple]]:
    names = _names(rng, 10)
    leavers = rng.sample(range(1, 11), 2)
    staff = [(i, n, f"2026-11-{rng.randint(9, 16):02d}" if i in leavers else None) for i, n in enumerate(names, 1)]
    users = [f"{n.split()[0][0]}.{n.split()[1]}".lower() for n in names]
    accounts = [(i, u, i) for i, u in enumerate(users, 1)]
    events: list[tuple[datetime, str, str, str]] = []

    def typed(user: str) -> str:
        return rng.choice([user, user, user, user.title(), user.upper()])

    def add(at: datetime, user: str, source: str, result: str) -> None:
        events.append((at, typed(user), source, result))

    def day(lo: int, hi: int) -> datetime:
        return datetime(2026, 11, rng.randint(lo, hi), rng.randint(7, 16), rng.randint(0, 59))

    present = [i for i in range(1, 11) if i not in leavers]
    for i, user in enumerate(users, 1):
        home = f"10.0.0.{20 + i}"
        for _ in range(rng.randint(2, 4)):       # normal days, with a typo now and then
            at = day(2, 8) if i in leavers else day(2, 27)
            for k in range(rng.choice([0, 0, 0, 1, 2])):
                add(at - timedelta(minutes=2 * k + 2), user, home, "failed")
            add(at, user, home, "ok")
    guessed, clumsy, forgetful = rng.sample(present, 3)
    at = datetime(2026, 11, rng.randint(17, 26), rng.randint(1, 4), rng.randint(0, 20))
    for _ in range(rng.randint(8, 13)):          # password guessing that works in the end
        add(at, users[guessed - 1], "203.0.113.77", "failed")
        at += timedelta(minutes=rng.randint(1, 3))
    add(at, users[guessed - 1], "203.0.113.77", "ok")
    for d in range(rng.randint(5, 6)):           # many failures, but spread over days
        add(datetime(2026, 11, 3 + 4 * d, 8, rng.randint(0, 50)), users[clumsy - 1], f"10.0.0.{20 + clumsy}", "failed")
    at = day(18, 26)
    for k in range(3):                           # a few failures in a row, then right
        add(at + timedelta(minutes=k), users[forgetful - 1], f"10.0.0.{20 + forgetful}", "failed")
    add(at + timedelta(minutes=4), users[forgetful - 1], f"10.0.0.{20 + forgetful}", "ok")
    at = datetime(2026, 11, rng.randint(17, 26), 23, 5)
    for k in range(rng.randint(5, 9)):           # guessing on an account that doesn't exist
        add(at + timedelta(minutes=2 * k), "admin", "198.51.100.23", "failed")
    at = datetime(2026, 11, rng.randint(17, 26), 5, 10)
    for k, i in enumerate(rng.sample(present, rng.randint(4, 7))):   # one password, many accounts
        add(at + timedelta(minutes=k), users[i - 1], "192.0.2.140", "failed")
    add(day(18, 27), users[leavers[0] - 1], rng.choice(["203.0.113.9", "10.0.0.77"]), "ok")    # an account nobody closed
    events.sort(key=lambda e: e[0])
    return {"staff": staff, "accounts": accounts, "logins": [(i, _stamp(e[0]), *e[1:]) for i, e in enumerate(events, 1)]}


def _logins_ok(t: dict[str, list[tuple]]) -> bool:
    fails: dict[str, int] = {}
    for r in t["logins"]:
        if r[4] == "failed":
            fails[r[2].lower()] = fails.get(r[2].lower(), 0) + 1
    before, gaps = [], []
    for ok in (r for r in t["logins"] if r[4] == "ok"):
        ago = [_hours(r[1], ok[1]) for r in t["logins"] if r[4] == "failed" and r[2].lower() == ok[2].lower()]
        gaps += ago
        before.append((sum(0 < a < 1 for a in ago), sum(a > 0 for a in ago)))
    return (len({a[1] for a in t["accounts"]}) == 10 and 1 not in gaps and 0 not in gaps
            and sum(near >= 5 for near, _ in before) == 1 and any(near < 5 <= ever for near, ever in before)
            and sum(n >= 5 for n in fails.values()) >= 3 and max(fails, key=fails.get) != "admin" and len(set(sorted(fails.values())[-2:])) == 2)


TODAY = datetime(2026, 12, 1)


def _patches(rng: random.Random) -> dict[str, list[tuple]]:
    rooms = ["Finance", "IT", "Sales", "Support"]
    owners = iter(_names(rng, 9) + [None] * 4)
    computers = [(i, f"PC-{200 + i}", rooms[i % 4] if i < 5 else rng.choice(rooms), None) for i in range(1, 14)]
    order = rng.sample(range(13), 13)
    for k in order:
        computers[k] = (*computers[k][:3], next(owners))
    names = rng.sample(["browser", "mail", "network driver", "office", "printing", "remote desktop", "VPN", "zip tool"], 6)
    levels = ["critical", "Critical", "CRITICAL", "normal", "Normal", "normal"]
    rng.shuffle(levels)
    patches = [(i, f"{n} fix", level, (TODAY - timedelta(days=rng.randint(3, 80))).strftime("%Y-%m-%d"))
               for i, (n, level) in enumerate(zip(names, levels), 1)]
    installed = []
    for c in computers:
        care = rng.choice([1.0, 0.85, 0.6, 0.4])
        for p in patches:
            if rng.random() < care:
                out = datetime.fromisoformat(p[3])
                installed.append((c[0], p[0], (out + timedelta(days=rng.randint(0, (TODAY - out).days))).strftime("%Y-%m-%d")))
    return {"computers": computers, "patches": patches, "installed": installed}


def _patches_ok(t: dict[str, list[tuple]]) -> bool:
    have = {(r[0], r[1]) for r in t["installed"]}
    critical = {p[0]: (TODAY - datetime.fromisoformat(p[3])).days - 14 for p in t["patches"] if p[2].lower() == "critical"}
    missing = [(c, p) for c in t["computers"] for p in critical if (c[0], p) not in have]
    late = [critical[p] for _, p in missing]
    per_room = {}
    for room in {c[2] for c in t["computers"]}:
        per_room[room] = sum(c[2] == room for c, _ in missing) / sum(c[2] == room for c in t["computers"])
    behind = {c[0] for c, _ in missing}
    return (0 not in critical.values() and any(d < 0 for d in late) and sum(d > 0 for d in late) >= 4 and len(per_room) == 4
            and _apart((round(v, 1) for v in per_room.values()), 0.05) and any(c[0] not in behind for c in t["computers"] if c[3] is None)
            and sum(c[3] is None and c[0] in behind for c in t["computers"]) >= 2)


def _library(rng: random.Random) -> dict[str, list[tuple]]:
    names = _names(rng, 14)
    def date(year: int, first: int = 1, last: int = 12) -> datetime:
        return datetime(year, rng.randint(first, last), rng.randint(1, 28))
    members = [(i, n, rng.choice(["Lakeside", "Milltown", "Oakford", "Redhill"]), date(rng.choice([2024, 2025, 2026]), 1, 6).strftime("%Y-%m-%d"))
               for i, n in enumerate(names, 1)]
    words = rng.sample([f"The {a} {b}" for a in ("Silent", "Last", "Glass", "Broken", "Golden") for b in ("Harbor", "Code", "Garden", "Winter", "Key")], 18)
    books = [(i, w, rng.choice(["crime", "fantasy", "history", "science", "travel"]), rng.randint(12, 65) * 10) for i, w in enumerate(words, 1)]
    readers, shelf = rng.sample(range(1, 15), 11), rng.sample(range(1, 19), 15)
    loans = []
    when = datetime(2026, 7, 1)
    for i in range(1, 41):
        when += timedelta(days=rng.randint(0, 6))
        back = None if i > 34 and rng.random() < 0.6 else (when + timedelta(days=rng.randint(2, 45))).strftime("%Y-%m-%d")
        loans.append((i, rng.choice(shelf), rng.choice(readers), when.strftime("%Y-%m-%d"), back))
    fines = []
    for i in range(1, 17):
        n = rng.choice(names[:6])
        fines.append((i, rng.choice(["{}", " {}", "{}  "]).format(rng.choice([n, n.upper(), n.lower()])),
                      f"${rng.choice([2.5, 4, 7.5, 12, 35, 60, 1150, 1400]):,.2f}",
                      rng.choice(["returned late", "LOST book", "lost in the mail", "damaged cover", "Late again", "Book lost"])))
    return {"members": members, "books": books, "loans": loans, "old_fines": fines}


def _library_ok(t: dict[str, list[tuple]]) -> bool:
    def sizes(rows, column):
        values = [r[column] for r in rows]
        return {values.count(v) for v in values}
    genre = {b[0]: b[2] for b in t["books"]}
    days: dict[str, list[int]] = {g: [] for g in genre.values()}
    for r in t["loans"]:
        if r[4]:
            days[genre[r[1]]].append(round(_hours(r[3], r[4]) / 24))
    every = [d for ds in days.values() for d in ds]
    lost = [f for f in t["old_fines"] if "lost" in f[3].lower()]
    return (all(days.values()) and _apart((sum(d) / len(d) for d in days.values()), 0.2) and 21 in every and max(every) > 30
            and all({3} < sizes(rows, 2) and max(sizes(rows, 2)) > 3 for rows in (t["members"], t["books"]))
            and any(b[3] == 300 for b in t["books"]) and any("," in f[2] for f in lost) and 2 <= len(lost) <= 12
            and any(r[4] is None for r in t["loans"]))


def build(name: str, seed: int) -> str:
    schema, make, ok = {"helpdesk": (HELPDESK, _helpdesk, _helpdesk_ok), "shop": (SHOP, _shop, _shop_ok),
                        "fishery": (FISHERY, _fishery, _fishery_ok), "logins": (LOGINS, _logins, _logins_ok),
                        "patches": (PATCHES, _patches, _patches_ok), "library": (LIBRARY, _library, _library_ok)}[name]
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
