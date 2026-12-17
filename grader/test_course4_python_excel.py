import csv
import random

import pytest

from helpers import both, last_line, learner, reference, run_py

C = "course4-pythonExcel"
P = "courses/course4-pythonExcel"
STATS = f"{P}/4a_apples/stats.py"
GRADES = f"{P}/4b_grades/grades.py"
GRADES_CSV = f"{P}/4b_grades/grades.csv"
APPLES_CSV = f"{P}/4a_apples/apples.csv"


@pytest.mark.item(C, "4a", "apple stats (freebie)", files=[STATS, APPLES_CSV])
def test_4a_stats():
    expected = run_py(reference(STATS)).stdout
    proc = run_py(learner(STATS))
    assert proc.returncode == 0, f"stats.py crashed: {proc.stderr.strip()[-200:]}"
    assert proc.stdout == expected, "output differs from the reference. Did you change the freebie or the CSV?"


def random_csv(path, seed):
    rng = random.Random(seed)
    names = rng.sample(["Ana", "Ben", "Cy", "Dee", "Eli", "Fay", "Gus", "Hal"], 6)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["student", "date", "assignment", "grade"])
        for week in range(8):
            for name in names:
                if rng.random() < 0.85:
                    w.writerow([name, f"2026-0{1 + week // 4}-{10 + week:02d}", f"a{week}", rng.choice([rng.randint(50, 100), round(rng.uniform(50, 100), 1)])])


@pytest.mark.item(C, "4b", "load_grades", files=[GRADES, GRADES_CSV])
def test_4b_load(tmp_path):
    mine, ref = both(GRADES)
    for path in (learner(GRADES_CSV), tmp_path / "r.csv"):
        if path.name == "r.csv":
            random_csv(path, 1)
        expected, got = ref.load_grades(path), mine.load_grades(path)
        assert isinstance(got, list) and len(got) == len(expected), f"expected {len(expected)} rows, got {len(got) if isinstance(got, list) else got!r}"
        assert got == expected, f"first row should be {expected[0]!r}, got {got[0]!r}"


@pytest.mark.item(C, "4b", "average + rank", files=[GRADES, GRADES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2, 3])
def test_4b_average_rank(tmp_path, seed):
    mine, ref = both(GRADES)
    path = learner(GRADES_CSV)
    if seed is not None:
        path = tmp_path / "r.csv"
        random_csv(path, seed)
    rows = ref.load_grades(path)
    averages = ref.average_by_student(rows)
    got_avg = mine.average_by_student(rows)
    assert got_avg == pytest.approx(averages), f"averages should be {averages}, got {got_avg}"
    tied = dict(averages, Zed=max(averages.values()), Aaron=max(averages.values()))
    for avgs in (averages, tied):
        expected, got = ref.rank_students(avgs), mine.rank_students(avgs)
        assert [tuple(p) for p in got] == expected, f"ranking should be {expected}, got {got}"


@pytest.mark.item(C, "4b", "grades.py output", files=[GRADES, GRADES_CSV])
def test_4b_main():
    expected = run_py(reference(GRADES)).stdout
    proc = run_py(learner(GRADES))
    assert proc.returncode == 0, f"grades.py crashed: {proc.stderr.strip()[-200:]}"
    assert proc.stdout == expected, f"expected:\n{expected}\ngot:\n{proc.stdout}"


# ---------------- 4c access log ----------------
ATTACKERS = f"{P}/4c_access_log/attackers.py"
ACCESS_LOG = f"{P}/4c_access_log/access.log"
SSH = f"{P}/4d_auth_log/ssh_detector.py"
AUTH_LOG = f"{P}/4d_auth_log/auth.log"
PANDAS = f"{P}/4g_pandas/pandas_intro.py"
CRITTERS_CSV = f"{P}/4g_pandas/critters.csv"


def check_main(rel):
    expected = run_py(reference(rel)).stdout
    proc = run_py(learner(rel))
    assert proc.returncode == 0, f"{rel.rsplit('/', 1)[-1]} crashed: {last_line(proc.stderr)}"
    assert proc.stdout == expected, f"expected:\n{expected}\ngot:\n{proc.stdout}"


def access_variant(tmp_path, seed):
    """A different day: a sample of the real log plus a fresh attacker and scanner."""
    lines = reference(ACCESS_LOG).read_text(encoding="utf-8").splitlines()
    rng = random.Random(seed)
    lines = [l for l in lines if rng.random() < 0.7]
    ip = f"198.51.100.{rng.randint(100, 200)}"
    minute = f"16/Dec/2026:{rng.randint(10, 22):02d}:{rng.randint(10, 59):02d}"
    for s in range(rng.randint(20, 40)):
        lines.append(f'{ip} - - [{minute}:{s:02d} +0000] "POST /wp-login.php HTTP/1.1" 401 312 "-" "hydra"')
    for s in range(19):  # one short of the default limit: must NOT be flagged
        lines.append(f'192.0.2.99 - - [16/Dec/2026:07:07:{s:02d} +0000] "POST /wp-login.php HTTP/1.1" 401 312 "-" "x"')
    for s in range(rng.randint(50, 80)):
        lines.append(f'203.0.113.{rng.randint(2, 9)} - - [16/Dec/2026:05:{s % 60:02d}:00 +0000] "GET /.env HTTP/1.1" 404 0 "-" "scan"')
    rng.shuffle(lines)
    path = tmp_path / "access.log"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


@pytest.mark.item(C, "4c", "parse_line", files=[ATTACKERS])
def test_4c_parse():
    mine, ref = both(ATTACKERS)
    lines = learner(ACCESS_LOG).read_text(encoding="utf-8").splitlines()
    for line in lines + ["", "garbage", '1.2.3.4 - - [16/Dec/2026:01:0']:
        expected, got = ref.parse_line(line), mine.parse_line(line)
        assert got == expected, f"parse_line({line[:90]!r}...)\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "4c", "find the attackers", files=[ATTACKERS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_4c_analysis(tmp_path, seed):
    mine, ref = both(ATTACKERS)
    path = learner(ACCESS_LOG) if seed is None else access_variant(tmp_path, seed)
    entries = ref.load_log(path)
    assert mine.load_log(path) == entries, "load_log() should return every line that parse_line() accepts"
    for field, n in [("ip", 5), ("path", 3), ("status", 4), ("agent", 2)]:
        assert mine.top(entries, field, n) == ref.top(entries, field, n), f"top(entries, {field!r}, {n}) is wrong"
    for k in (10, 50, 100):
        assert mine.scanners(entries, k) == ref.scanners(entries, k), f"scanners(entries, {k}) is wrong"
    assert dict(mine.per_minute(entries)) == dict(ref.per_minute(entries)), "per_minute() counts are wrong"
    for limit in (3, 20, 50):
        expected = ref.brute_forcers(entries, limit)
        assert mine.brute_forcers(entries, limit) == expected, f"brute_forcers(entries, {limit}) should be {expected}"


@pytest.mark.item(C, "4c", "attackers.py output", files=[ATTACKERS])
def test_4c_main():
    check_main(ATTACKERS)


# ---------------- 4d auth log ----------------
def auth_variant(tmp_path, seed):
    """A different night: a sample of the real log, plus a fresh break-in and some near misses."""
    from datetime import datetime, timedelta
    rng = random.Random(seed)
    lines = [l for l in reference(AUTH_LOG).read_text(encoding="utf-8").splitlines() if rng.random() < 0.8]

    def at(t, msg):
        return (t, f"{t:%b %d %H:%M:%S} web01 sshd[{rng.randint(2000, 9999)}]: {msg}")

    extra, ip = [], f"198.51.100.{rng.randint(100, 200)}"
    t = datetime(2026, 12, 16, rng.randint(0, 10), rng.randint(0, 59))
    tries = rng.randint(10, 30)
    for i in range(tries):
        t += timedelta(seconds=rng.randint(1, 5))
        extra.append(at(t, f"Failed password for {rng.choice(['pi', 'admin', 'ubuntu'])} from {ip} port 4{i:04d} ssh2"))
    extra.append(at(t + timedelta(seconds=2), f"Accepted password for ubuntu from {ip} port 50000 ssh2"))
    t = datetime(2026, 12, 16, 11, 0)
    for i in range(9):  # 9 failures then success: under the default 10, flagged at 5
        extra.append(at(t + timedelta(seconds=i), f"Failed password for invalid user test from 203.0.113.250 port 1{i} ssh2"))
    extra.append(at(t + timedelta(seconds=30), "Accepted publickey for test from 203.0.113.250 port 9 ssh2"))
    merged = [(datetime.strptime("2026 " + l[:15], "%Y %b %d %H:%M:%S"), l) for l in lines] + extra
    merged.sort(key=lambda x: x[0])
    path = tmp_path / "auth.log"
    path.write_text("\n".join(l for _, l in merged) + "\n", encoding="utf-8")
    return path


@pytest.mark.item(C, "4d", "parse_auth_line", files=[SSH])
def test_4d_parse():
    mine, ref = both(SSH)
    for line in learner(AUTH_LOG).read_text(encoding="utf-8").splitlines():
        expected, got = ref.parse_auth_line(line), mine.parse_auth_line(line)
        assert got == expected, f"parse_auth_line({line!r})\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "4d", "detect the break-in", files=[SSH])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_4d_analysis(tmp_path, seed):
    mine, ref = both(SSH)
    path = learner(AUTH_LOG) if seed is None else auth_variant(tmp_path, seed)
    events = ref.load_events(path)
    assert mine.load_events(path) == events, "load_events() should keep every event parse_auth_line() returns, in order"
    for field in ("ip", "user"):
        assert mine.failures_by(events, field) == ref.failures_by(events, field), f"failures_by(events, {field!r}) is wrong"
    for k in (5, 10, 50):
        expected = ref.compromised(events, k)
        assert mine.compromised(events, k) == expected, f"compromised(events, {k}) should be {expected}"
    for ip, _ in ref.failures_by(events, "ip")[:4] + [(e["ip"], 0) for e in events if e["event"] == "accepted"][:3]:
        expected = ref.incident_report(events, ip)
        assert mine.incident_report(events, ip) == expected, f"incident_report(events, {ip!r}) should be {expected}"


@pytest.mark.item(C, "4d", "ssh_detector.py output", files=[SSH])
def test_4d_main():
    check_main(SSH)


# ---------------- 4g pandas ----------------
def random_critters(path, seed):
    rng = random.Random(seed)
    names = rng.sample([f"{a}{b}" for a in ("Zo", "Ka", "Mi", "Ru", "Te", "Va") for b in ("rp", "lix", "don", "mu", "sh")], 25)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "type", "generation", "hp", "attack", "defense", "speed"])
        for name in names:
            w.writerow([name, rng.choice(["Fire", "Water", "Rock", "Ghost"]), rng.randint(1, 3),
                        *(rng.randint(20, 120) for _ in range(3)), rng.choice([50, 80, 99, rng.randint(20, 120)])])


@pytest.mark.item(C, "4g", "pandas: 4b again", files=[PANDAS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_4g_grades(tmp_path, seed):
    mine, ref = both(PANDAS)
    path = learner(GRADES_CSV)
    if seed is not None:
        path = tmp_path / "r.csv"
        random_csv(path, seed)
    expected, got = ref.rank_students(path), mine.rank_students(path)
    assert [n for n, _ in got] == [n for n, _ in expected], f"ranking should be {[n for n, _ in expected]}"
    assert [a for _, a in got] == pytest.approx([a for _, a in expected]), f"averages should be {expected}"
    assert "pandas" in learner(PANDAS).read_text(encoding="utf-8"), "use pandas for this one"


@pytest.mark.item(C, "4g", "pandas: critters", files=[PANDAS, CRITTERS_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_4g_critters(tmp_path, seed):
    mine, ref = both(PANDAS)
    path = learner(CRITTERS_CSV)
    if seed is not None:
        path = tmp_path / "c.csv"
        random_critters(path, seed)
    df = mine.load_critters(path)
    assert "total" in df.columns, "load_critters() should add a 'total' column"
    assert list(df["total"]) == list(ref.load_critters(path)["total"]), "total = hp + attack + defense + speed"
    rdf = ref.load_critters(path)
    assert mine.type_counts(rdf) == ref.type_counts(rdf), "type_counts() is wrong"
    assert mine.strongest_type(rdf) == ref.strongest_type(rdf), f"strongest_type() should be {ref.strongest_type(rdf)}"
    for n in (1, 3, 6):
        assert list(mine.fastest(rdf, n)) == ref.fastest(rdf, n), f"fastest(df, {n}) should be {ref.fastest(rdf, n)}"
    expected = ref.best_per_generation(rdf)
    assert {int(k): v for k, v in mine.best_per_generation(rdf).items()} == expected, f"best_per_generation() should be {expected}"


@pytest.mark.item(C, "4g", "pandas_intro.py output", files=[PANDAS])
def test_4g_main():
    check_main(PANDAS)
