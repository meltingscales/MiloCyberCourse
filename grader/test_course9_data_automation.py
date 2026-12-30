import csv
import random
import shutil
from datetime import datetime, timedelta, timezone

import pytest

from helpers import both, check_answers, check_assessment, either, has_fillmein, last_line, learner, read_text_any, reference, run_py

C = "course9-dataAutomation"
P = "courses/course9-dataAutomation"
STATS = f"{P}/9a_apples/stats.py"
GRADES = f"{P}/9b_grades/grades.py"
GRADES_CSV = f"{P}/9b_grades/grades.csv"
APPLES_CSV = f"{P}/9a_apples/apples.csv"


@pytest.mark.item(C, "9a", "apple stats (a finished example)", files=[STATS, APPLES_CSV])
def test_9a_stats():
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


@pytest.mark.item(C, "9b", "load_grades", files=[GRADES, GRADES_CSV])
def test_9b_load(tmp_path):
    mine, ref = both(GRADES)
    for path in (learner(GRADES_CSV), tmp_path / "r.csv"):
        if path.name == "r.csv":
            random_csv(path, 1)
        expected, got = ref.load_grades(path), mine.load_grades(path)
        assert isinstance(got, list) and len(got) == len(expected), f"expected {len(expected)} rows, got {len(got) if isinstance(got, list) else got!r}"
        assert got == expected, f"first row should be {expected[0]!r}, got {got[0]!r}"


@pytest.mark.item(C, "9b", "average + rank", files=[GRADES, GRADES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2, 3])
def test_9b_average_rank(tmp_path, seed):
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


@pytest.mark.item(C, "9b", "grades.py output", files=[GRADES, GRADES_CSV])
def test_9b_main():
    expected = run_py(reference(GRADES)).stdout
    proc = run_py(learner(GRADES))
    assert proc.returncode == 0, f"grades.py crashed: {proc.stderr.strip()[-200:]}"
    assert proc.stdout == expected, f"expected:\n{expected}\ngot:\n{proc.stdout}"


# ---------------- 9c access log ----------------
ATTACKERS = f"{P}/9c_access_log/attackers.py"
ACCESS_LOG = f"{P}/9c_access_log/access.log"
SSH = f"{P}/9d_auth_log/ssh_detector.py"
AUTH_LOG = f"{P}/9d_auth_log/auth.log"
PANDAS = f"{P}/9g_pandas/pandas_intro.py"
CRITTERS_CSV = f"{P}/9g_pandas/critters.csv"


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


@pytest.mark.item(C, "9c", "parse_line", files=[ATTACKERS])
def test_9c_parse():
    mine, ref = both(ATTACKERS)
    lines = learner(ACCESS_LOG).read_text(encoding="utf-8").splitlines()
    for line in lines + ["", "garbage", '1.2.3.4 - - [16/Dec/2026:01:0']:
        expected, got = ref.parse_line(line), mine.parse_line(line)
        assert got == expected, f"parse_line({line[:90]!r}...)\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "9c", "find the attackers", files=[ATTACKERS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9c_analysis(tmp_path, seed):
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


@pytest.mark.item(C, "9c", "attackers.py output", files=[ATTACKERS])
def test_9c_main():
    check_main(ATTACKERS)


# ---------------- 9d auth log ----------------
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


@pytest.mark.item(C, "9d", "parse_auth_line", files=[SSH])
def test_9d_parse():
    mine, ref = both(SSH)
    for line in learner(AUTH_LOG).read_text(encoding="utf-8").splitlines():
        expected, got = ref.parse_auth_line(line), mine.parse_auth_line(line)
        assert got == expected, f"parse_auth_line({line!r})\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "9d", "detect the break-in", files=[SSH])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9d_analysis(tmp_path, seed):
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


@pytest.mark.item(C, "9d", "ssh_detector.py output", files=[SSH])
def test_9d_main():
    check_main(SSH)


# ---------------- 9g pandas ----------------
def random_critters(path, seed):
    rng = random.Random(seed)
    names = rng.sample([f"{a}{b}" for a in ("Zo", "Ka", "Mi", "Ru", "Te", "Va") for b in ("rp", "lix", "don", "mu", "sh")], 25)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["name", "type", "generation", "hp", "attack", "defense", "speed"])
        for name in names:
            w.writerow([name, rng.choice(["Fire", "Water", "Rock", "Ghost"]), rng.randint(1, 3),
                        *(rng.randint(20, 120) for _ in range(3)), rng.choice([50, 80, 99, rng.randint(20, 120)])])


@pytest.mark.item(C, "9g", "pandas: 9b again", files=[PANDAS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9g_grades(tmp_path, seed):
    mine, ref = both(PANDAS)
    path = learner(GRADES_CSV)
    if seed is not None:
        path = tmp_path / "r.csv"
        random_csv(path, seed)
    expected, got = ref.rank_students(path), mine.rank_students(path)
    assert [n for n, _ in got] == [n for n, _ in expected], f"ranking should be {[n for n, _ in expected]}"
    assert [a for _, a in got] == pytest.approx([a for _, a in expected]), f"averages should be {expected}"
    assert "pandas" in learner(PANDAS).read_text(encoding="utf-8"), "use pandas for this one"


@pytest.mark.item(C, "9g", "pandas: critters", files=[PANDAS, CRITTERS_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9g_critters(tmp_path, seed):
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


@pytest.mark.item(C, "9g", "pandas_intro.py output", files=[PANDAS])
def test_9g_main():
    check_main(PANDAS)


# ---------------- 9e passwords ----------------
PASSWORDS = f"{P}/9e_passwords/passwords.py"
BREACH_CSV = f"{P}/9e_passwords/breach.csv"
BENFORD = f"{P}/9f_benford/benford.py"
EXPENSES_CSV = f"{P}/9f_benford/expenses.csv"

TRICKY_PASSWORDS = ["", "a", "Password", "password1", "Tr0ub4dor&3", "correcthorsebatterystaple", "CorrectHorse!",
                    "aaaaaaaaaaaa", "AAAAAAAAAAA1", "abcdefghijk1!", "ABCDEFGHIJKL1", "hunter2", "日本語のパスワード12",
                    "with space 12A", "!!!!!!!!!!!!", "Summer2026", "summer2026!", "1234567890ab"]


@pytest.mark.item(C, "9e", "password checks", files=[PASSWORDS])
def test_9e_checks():
    mine, ref = both(PASSWORDS)
    for pw in TRICKY_PASSWORDS:
        assert mine.is_strong(pw) == ref.is_strong(pw), f"is_strong({pw!r}) should be {ref.is_strong(pw)}"
        assert mine.entropy_bits(pw) == pytest.approx(ref.entropy_bits(pw)), f"entropy_bits({pw!r}) should be {ref.entropy_bits(pw)}"
    for user, pw in [("Jamie_42", "jamie2026"), ("jamie_42", "JAMIE!"), ("sam.7", "password"), ("123", "123"),
                     ("riley", "myrileypass"), ("Al", "alpha"), ("x_y", "xy")]:
        row = {"username": user, "email": "", "password": pw}
        assert mine.reuses_username(row) == ref.reuses_username(row), f"reuses_username({user!r}, {pw!r}) should be {ref.reuses_username(row)}"
    for word in ("dragon", "abc123", "x"):
        assert set(mine.mutations(word)) == ref.mutations(word), f"mutations({word!r}) should be {sorted(ref.mutations(word))}"


@pytest.mark.item(C, "9e", "breach analysis", files=[PASSWORDS, BREACH_CSV])
@pytest.mark.parametrize("seed", [None, 1])
def test_9e_analysis(tmp_path, seed):
    mine, ref = both(PASSWORDS)
    path = learner(BREACH_CSV)
    if seed is not None:
        rows = ref.load_breach(reference(BREACH_CSV))
        rng = random.Random(seed)
        rows = rng.sample(rows, 400) + [{"username": f"u{i}", "email": "", "password": pw} for i, pw in enumerate(TRICKY_PASSWORDS)]
        path = tmp_path / "b.csv"
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, ["username", "email", "password"])
            w.writeheader()
            w.writerows(rows)
    rows = ref.load_breach(path)
    assert mine.load_breach(path) == rows, "load_breach() should return the CSV rows as dicts"
    for n in (1, 5, 12):
        assert mine.most_common(rows, n) == ref.most_common(rows, n), f"most_common(rows, {n}) is wrong"
    assert mine.length_counts(rows) == ref.length_counts(rows), "length_counts() is wrong"
    for words in (ref.WORDLIST, ["dragon"], [], ["iloveyou", "Password"]):
        expected = ref.dictionary_attack(rows, words)
        assert mine.dictionary_attack(rows, words) == expected, f"dictionary_attack(rows, {words[:3]}...) cracked the wrong accounts"


@pytest.mark.item(C, "9e", "passwords.py output", files=[PASSWORDS])
def test_9e_main():
    check_main(PASSWORDS)


# ---------------- 9f Benford ----------------
@pytest.mark.item(C, "9f", "Benford basics", files=[BENFORD])
def test_9f_basics():
    mine, ref = both(BENFORD)
    for amount in ["521.46", "0.07", "12", "9", "100.00", "0.000301", "7000000", "1.5"]:
        assert mine.first_digit(amount) == ref.first_digit(amount), f"first_digit({amount!r}) should be {ref.first_digit(amount)}"
    assert mine.benford() == pytest.approx(ref.benford()), "benford() should be {d: log10(1 + 1/d)} for d in 1..9"
    rng = random.Random(4)
    for amounts in (["1.00", "2", "19.99", "0.5"], [f"{rng.uniform(1, 999):.2f}" for _ in range(200)]):
        d = mine.distribution(amounts)
        assert sorted(d) == list(range(1, 10)), "distribution() needs a key for every digit 1..9"
        assert d == pytest.approx(ref.distribution(amounts)), "distribution() fractions are wrong"
        assert mine.mad(amounts) == pytest.approx(ref.mad(amounts)), "mad() is wrong"


def random_expenses(path, seed):
    rng = random.Random(seed)
    names = rng.sample(["Ana Ruiz", "Ben Ito", "Cy Moss", "Dee Park", "Eli Vance", "Fay Lund"], 5)
    cheats = set(rng.sample(names, rng.randint(1, 2)))
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "employee", "vendor", "amount"])
        for name in names:
            for _ in range(rng.randint(80, 120)):
                amount = rng.uniform(300, 999) if name in cheats else 10 ** rng.uniform(0.5, 3.5)
                w.writerow(["2026-05-01", name, "Hotel", f"{amount:.2f}"])


@pytest.mark.item(C, "9f", "find the fraudster", files=[BENFORD, EXPENSES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9f_suspects(tmp_path, seed):
    mine, ref = both(BENFORD)
    path = learner(EXPENSES_CSV)
    if seed is not None:
        path = tmp_path / "e.csv"
        random_expenses(path, seed)
    by = ref.amounts_by_employee(path)
    assert mine.amounts_by_employee(path) == by, "amounts_by_employee() is wrong"
    for t in (0.06, 0.03, 0.2):
        expected = ref.suspects(by, t)
        got = mine.suspects(by, t)
        assert [n for n, _ in got] == [n for n, _ in expected], f"suspects(by_employee, {t}) should be {[n for n, _ in expected]}"
        assert [m for _, m in got] == pytest.approx([m for _, m in expected]), "the MAD scores in suspects() are wrong"


@pytest.mark.item(C, "9f", "benford.py output", files=[BENFORD])
def test_9f_main():
    check_main(BENFORD)


# ---------------- 9h charts ----------------
CHARTS = f"{P}/9h_charts/charts.py"
EXCEL = f"{P}/9i_excel/excel_report.py"
SALES_XLSX = f"{P}/9i_excel/sales.xlsx"
CLEANUP = f"{P}/9j_cleanup/cleanup.py"
MESSY_CSV = f"{P}/9j_cleanup/signups_messy.csv"
MYDATA = f"{P}/9k_my_data/my_data.py"
STREAMING_JSON = f"{P}/9k_my_data/sample_streaming_history.json"
PHISHING = f"{P}/9l_phishing/phishing.py"
EMAILS_CSV = f"{P}/9l_phishing/emails.csv"


@pytest.mark.item(C, "9h", "chart data", files=[CHARTS])
@pytest.mark.parametrize("seed", [None, 1])
def test_9h_data(tmp_path, seed):
    mine, ref = both(CHARTS)
    grades, log = learner(GRADES_CSV), learner(ACCESS_LOG)
    if seed is not None:
        grades = tmp_path / "g.csv"
        random_csv(grades, seed)
        log = access_variant(tmp_path, seed)
    assert mine.grades_over_time(grades) == ref.grades_over_time(grades), "grades_over_time() is wrong"
    assert list(mine.failed_logins_per_hour(log)) == ref.failed_logins_per_hour(log), "failed_logins_per_hour() is wrong"


@pytest.mark.item(C, "9h", "the charts", files=[CHARTS])
def test_9h_charts(tmp_path):
    import matplotlib
    matplotlib.use("Agg")
    mine, ref = both(CHARTS)
    random_csv(tmp_path / "g.csv", 5)
    series = ref.grades_over_time(tmp_path / "g.csv")
    counts = [random.Random(h).randint(0, 30) for h in range(24)]
    for name, fig, path in [("plot_grades", mine.plot_grades(series, tmp_path / "g.png"), tmp_path / "g.png"),
                            ("plot_attacks", mine.plot_attacks(counts, tmp_path / "a.png"), tmp_path / "a.png")]:
        assert fig is not None and hasattr(fig, "axes"), f"{name}() must return the figure (fig)"
        assert path.exists() and path.read_bytes()[:4] == b"\x89PNG", f"{name}() must save a PNG to out_path"
        ax = fig.axes[0]
        assert ax.get_title() and ax.get_xlabel() and ax.get_ylabel(), f"{name}(): give the chart a title and axis labels"
        if name == "plot_grades":
            lines = {line.get_label(): [float(y) for y in line.get_ydata()] for line in ax.get_lines()}
            expected = {n: [g for _, g in pts] for n, pts in series.items()}
            assert lines == expected, f"plot_grades(): expected one line per student labeled with their name, y = their grades"
            assert ax.get_legend() is not None, "plot_grades(): add a legend (ax.legend()) so colors aren't the only clue"
        else:
            heights = [p.get_height() for p in ax.patches]
            assert heights == counts, "plot_attacks(): bar heights should be the 24 counts, in hour order"


@pytest.mark.item(C, "9h", "charts.py output", files=[CHARTS])
def test_9h_main():
    check_main(CHARTS)


# ---------------- 9i Excel ----------------
def random_sales(path, seed):
    from openpyxl import Workbook
    rng = random.Random(seed)
    reps = rng.sample(["Ana Ruiz", "Ben Ito", "Cy Moss", "Dee Park", "Eli Vance", "Fay Lund", "Gus Ward"], 5)
    wb = Workbook()
    wb.remove(wb.active)
    for q in ("Q1", "Q2", "Q3", "Q4"):
        ws = wb.create_sheet(q)
        ws.append(["rep", "region", "product", "units", "unit_price"])
        for _ in range(rng.randint(5, 25)):
            rep = rng.choice(reps[:-1] if q == "Q2" else reps)
            ws.append([rep, "North", "Thing", rng.randint(1, 500), rng.choice([9.99, 100, 250.5])])
    wb.save(path)


@pytest.mark.item(C, "9i", "read the workbook", files=[EXCEL])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9i_read(tmp_path, seed):
    mine, ref = both(EXCEL)
    path = learner(SALES_XLSX)
    if seed is not None:
        path = tmp_path / "s.xlsx"
        random_sales(path, seed)
    rows = ref.load_sales(path)
    assert mine.load_sales(path) == rows, f"load_sales() should give {len(rows)} rows; first should be {rows[0]}"
    expected = ref.revenue_table(rows)
    got = mine.revenue_table(rows)
    assert sorted(got) == sorted(expected), f"revenue_table() reps should be {sorted(expected)}"
    for rep in expected:
        assert got[rep] == pytest.approx(expected[rep]), f"revenue_table()[{rep!r}] should be {expected[rep]}"


@pytest.mark.item(C, "9i", "write the formatted report", files=[EXCEL])
@pytest.mark.parametrize("seed", [None, 1])
def test_9i_report(tmp_path, seed):
    from openpyxl import load_workbook
    mine, ref = both(EXCEL)
    path = learner(SALES_XLSX)
    if seed is not None:
        path = tmp_path / "s.xlsx"
        random_sales(path, seed)
    table = ref.revenue_table(ref.load_sales(path))
    out = tmp_path / "report.xlsx"
    mine.write_report(table, out)
    wb = load_workbook(out)
    assert wb.sheetnames == ["Summary"], f"the report should have one sheet named 'Summary', not {wb.sheetnames}"
    ws = wb["Summary"]
    reps = sorted(table)
    last = len(reps) + 1
    header = [c.value for c in ws[1]]
    assert header == ["Rep", "Q1", "Q2", "Q3", "Q4", "Total"], f"row 1 should be the header, got {header}"
    assert all(c.font.bold for c in ws[1]), "the header row should be bold"
    for i, rep in enumerate(reps, start=2):
        row = [c.value for c in ws[i]]
        assert row[0] == rep, f"A{i} should be {rep!r} (reps A-Z), got {row[0]!r}"
        assert row[1:5] == pytest.approx([table[rep][q] for q in ("Q1", "Q2", "Q3", "Q4")]), f"B{i}:E{i} should be {rep}'s quarters"
        assert str(row[5]).replace(" ", "").upper() == f"=SUM(B{i}:E{i})", f"F{i} should be the formula =SUM(B{i}:E{i}), got {row[5]!r}"
        hit = sum(table[rep].values()) >= ref.TARGET
        fill = ws[f"A{i}"].fill
        green = fill.fill_type == "solid" and str(fill.fgColor.rgb).upper().endswith("C6EFCE")
        assert green == hit, f"A{i} ({rep}): {'fill it green, they hit' if hit else 'no green fill, they missed'} the target"
    total = [str(c.value).replace(" ", "").upper() for c in ws[last + 1]]
    assert total == ["TOTAL"] + [f"=SUM({c}2:{c}{last})" for c in "BCDEF"], f"row {last + 1} should be the Total row of =SUM formulas, got {total}"
    assert all(c.font.bold for c in ws[last + 1]), "the Total row should be bold"
    for row in ws.iter_rows(min_row=2, max_row=last + 1, min_col=2, max_col=6):
        for c in row:
            assert c.number_format == "#,##0.00", f"{c.coordinate} should have number format '#,##0.00'"
    assert ws.freeze_panes == "A2", "freeze the header row: ws.freeze_panes = 'A2'"
    assert (ws.column_dimensions["A"].width or 0) >= 14, "make column A wider so names fit"


@pytest.mark.item(C, "9i", "excel_report.py output", files=[EXCEL])
def test_9i_main():
    check_main(EXCEL)


# ---------------- 9j cleanup ----------------
@pytest.mark.item(C, "9j", "the cleaners", files=[CLEANUP])
def test_9j_cleaners():
    mine, ref = both(CLEANUP)
    with open(learner(MESSY_CSV), newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    extra = {
        "name": ["", "   ", "a", "ÉMILE zola", "mary ann o'neil", "X\tY"],
        "email": ["", "@x.com", "a@", "a@b@c", " A@B.C ", "no-at-sign", "a@b"],
        "signup_date": ["", "2026-02-30", "02/30/2026", "1 Jan 2026", "January 1, 2026", " 2026/12/31 ", "2026-1-5"],
        "age": ["", "0", "120", "121", "-0", "37.5", "1e1", "  8  ", "abc"],
        "country": ["", "U.S.A.", "Deutschland ", "France", "u k", "GB"],
    }
    func = {"name": "clean_name", "email": "clean_email", "signup_date": "clean_date", "age": "clean_age", "country": "clean_country"}
    for column, fname in func.items():
        for value in sorted({r[column] for r in raw}) + extra[column]:
            expected = getattr(ref, fname)(value)
            got = getattr(mine, fname)(value)
            assert got == expected and type(got) is type(expected), f"{fname}({value!r}) should be {expected!r}, got {got!r}"


@pytest.mark.item(C, "9j", "clean_rows", files=[CLEANUP, MESSY_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9j_rows(seed):
    mine, ref = both(CLEANUP)
    with open(learner(MESSY_CSV), newline="", encoding="utf-8") as f:
        raw = list(csv.DictReader(f))
    if seed is not None:
        random.Random(seed).shuffle(raw)
    expected = ref.clean_rows(raw)
    got = mine.clean_rows(raw)
    assert len(got) == len(expected), f"clean_rows() should keep {len(expected)} rows, kept {len(got)}"
    for i, (g, e) in enumerate(zip(got, expected)):
        assert g == e, f"row {i} should be {e}, got {g}"


@pytest.mark.item(C, "9j", "cleanup.py output", files=[CLEANUP])
def test_9j_main():
    check_main(CLEANUP)


# ---------------- 9k my data ----------------
@pytest.mark.item(C, "9k", "streaming history", files=[MYDATA])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9k_history(tmp_path, seed):
    import json
    mine, ref = both(MYDATA)
    path = learner(STREAMING_JSON)
    if seed is not None:
        plays = json.loads(path.read_text(encoding="utf-8"))
        rng = random.Random(seed)
        rng.shuffle(plays)
        path = tmp_path / "export"
        path.mkdir()
        cut = rng.randint(100, 800)
        (path / "Streaming_History_Audio_2026_1.json").write_text(json.dumps(plays[cut:]), encoding="utf-8")
        (path / "Streaming_History_Audio_2025_0.json").write_text(json.dumps(plays[:cut]), encoding="utf-8")
        (path / "Streaming_History_Video_2026.json").write_text(json.dumps(plays[:5]), encoding="utf-8")
    plays = ref.load_history(path)
    assert mine.load_history(path) == plays, (
        "load_history() is wrong" + (" (folder: read Streaming_History_Audio_*.json sorted by name, nothing else)" if seed else ""))
    for n in (1, 5, 10):
        assert mine.top_artists(plays, n) == ref.top_artists(plays, n), f"top_artists(plays, {n}) should be {ref.top_artists(plays, n)}"
    for n in (1, 3, 8):
        assert mine.most_skipped(plays, n) == ref.most_skipped(plays, n), f"most_skipped(plays, {n}) should be {ref.most_skipped(plays, n)}"
    assert list(mine.minutes_by_hour(plays)) == pytest.approx(ref.minutes_by_hour(plays)), "minutes_by_hour() is wrong"


@pytest.mark.item(C, "9k", "my_data.py output", files=[MYDATA])
def test_9k_main():
    check_main(MYDATA)


# ---------------- 9l phishing ----------------
@pytest.mark.item(C, "9l", "domains", files=[PHISHING])
def test_9l_domains():
    mine, ref = both(PHISHING)
    for a in ["a@b.com", "A@B.COM", "nope", "x@y@evil.test", "", "no-reply@paypal.com"]:
        assert mine.domain_of(a) == ref.domain_of(a), f"domain_of({a!r}) should be {ref.domain_of(a)!r}"
    for d, brand in [("paypal.com", "paypal"), ("www.paypal.com", "paypal"), ("paypal.com.evil.test", "paypal"),
                     ("mypaypal.com", "paypal"), ("paypal-security.example", "paypal"), ("login.microsoft.com", "microsoft"),
                     ("microsoft.co", "microsoft"), ("amazon.com", "netflix")]:
        assert mine.is_brand_domain(d, brand) == ref.is_brand_domain(d, brand), f"is_brand_domain({d!r}, {brand!r}) should be {ref.is_brand_domain(d, brand)}"


def crafted_emails():
    base = {"id": "0", "from_name": "", "from_address": "", "reply_to": "", "subject": "", "body": "", "links": "", "label": "ham"}
    cases = [
        dict(from_name="PayPal Support", from_address="help@paypal.com.evil.test"),
        dict(from_name="Microsoft", from_address="no-reply@login.microsoft.com", reply_to="x@login.microsoft.com"),
        dict(from_name="Grandma", from_address="g@freemail.example", reply_to="g@other.example"),
        dict(links="http://10.0.0.1/a https://www.amazon.com/x"),
        dict(links="https://amazon.com.evil.test/login HTTP://upper.example"),
        dict(subject="ACTION REQUIRED", body="Please VERIFY"),
        dict(from_name="netflix", from_address="NO-REPLY@NETFLIX.COM", links="https://help.netflix.com/"),
        dict(links="https://999.1.1.1/x http://plain.example/"),
    ]
    return [dict(base, **c, id=str(i)) for i, c in enumerate(cases)]


@pytest.mark.item(C, "9l", "rules + scoring", files=[PHISHING])
def test_9l_rules():
    mine, ref = both(PHISHING)
    with open(learner(EMAILS_CSV), newline="", encoding="utf-8") as f:
        emails = list(csv.DictReader(f))
    for e in crafted_emails() + emails:
        expected = ref.reasons(e)
        got = [tuple(r) for r in mine.reasons(e)]
        assert got == expected, f"reasons() for {e['subject'] or e['from_name'] or e['links']!r} should be {expected}, got {got}"
        assert mine.score(e) == ref.score(e), f"score() should be {ref.score(e)}"


@pytest.mark.item(C, "9l", "precision + recall", files=[PHISHING, EMAILS_CSV])
@pytest.mark.parametrize("seed", [None, 1])
def test_9l_evaluate(seed):
    mine, ref = both(PHISHING)
    with open(learner(EMAILS_CSV), newline="", encoding="utf-8") as f:
        emails = list(csv.DictReader(f))
    if seed is not None:
        emails = random.Random(seed).sample(emails, 60)
    for t in range(0, 12):
        expected = ref.evaluate(emails, t)
        got = mine.evaluate(emails, t)
        assert got == pytest.approx(expected), f"evaluate(emails, {t}) should be {expected}, got {got}"
    hams = [e for e in emails if e["label"] == "ham"]
    assert mine.evaluate(hams, 99) == pytest.approx(ref.evaluate(hams, 99)), "evaluate() with no phish and nothing flagged: ratios should be 0.0"


@pytest.mark.item(C, "9l", "phishing.py output", files=[PHISHING])
def test_9l_main():
    check_main(PHISHING)


# ---------------- 9p patterns and times ----------------
DOOR = f"{P}/9p_patterns_and_times/door.py"
DOOR_LOG = f"{P}/9p_patterns_and_times/door.log"


def door_variant(tmp_path, seed):
    """A different day at the library: fresh IN/OUT taps, plus a couple of broken lines."""
    rng = random.Random(seed)
    day = datetime(2026, 3, 10)
    rows = []
    for _ in range(rng.randint(40, 70)):
        t = day + timedelta(seconds=rng.randint(8 * 3600, 19 * 3600))
        rows.append((t, f"[{t:%d %b %Y %H:%M}] {rng.choice(['IN', 'IN', 'OUT'])} member=M{rng.randint(1000, 1099)} gate={rng.choice(['north', 'south'])}"))
    rows.sort(key=lambda p: p[0])
    out = [text for _, text in rows]
    out.insert(3, "[10 Mar 2026 08:0")          # cut off
    out.insert(12, "--- turnstile reset ---")    # a maintenance marker, not an event
    path = tmp_path / "door.log"
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return path


@pytest.mark.item(C, "9p", "parse_line", files=[DOOR])
def test_9p_parse():
    mine, ref = both(DOOR)
    lines = learner(DOOR_LOG).read_text(encoding="utf-8").splitlines()
    for line in lines + ["", "garbage", "[09 Mar 2026 08:0", "[09 Mar 2026 08:04] GO member=M1 gate=north"]:
        expected, got = ref.parse_line(line), mine.parse_line(line)
        assert got == expected, f"parse_line({line[:70]!r})\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "9p", "load + arrivals_by_hour", files=[DOOR, DOOR_LOG])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_9p_analysis(tmp_path, seed):
    mine, ref = both(DOOR)
    path = learner(DOOR_LOG) if seed is None else door_variant(tmp_path, seed)
    entries = ref.load(path)
    assert mine.load(path) == entries, "load() should keep every line that parse_line() accepts, in order"
    assert mine.arrivals_by_hour(entries) == ref.arrivals_by_hour(entries), "arrivals_by_hour() counts are wrong (count only IN, key = strftime('%H:00'))"


@pytest.mark.item(C, "9p", "door.py output", files=[DOOR])
def test_9p_main():
    check_main(DOOR)


# ---------- the quick quizzes ----------
LESSONS = ["9a_apples", "9b_grades", "9p_patterns_and_times", "9c_access_log", "9d_auth_log", "9e_passwords", "9f_benford", "9g_pandas", "9h_charts", "9i_excel",
           "9j_cleanup", "9k_my_data", "9l_phishing", "9m_timeline", "9n_monthly_report"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:2], marks=pytest.mark.item(C, f"{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_9_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- 9m: the incident timeline ----------
TIMELINE = f"{P}/9m_timeline/timeline.py"
LOGS_9M = [f"{P}/9m_timeline/{name}" for name in ("vpn.log", "fileserver.log", "door.csv")]


def show(value):
    """A value for a message, with short times: 2026-12-03 05:14:31+00:00 instead of datetime.datetime(2026, 12, ...)."""
    if isinstance(value, dict):
        return "{" + ", ".join(f"{k}: {show(v)}" for k, v in value.items()) + "}"
    return str(value) if isinstance(value, datetime) else repr(value)


def same(got, expected, what):
    """Compare lists entry by entry, so that the message names the first difference."""
    assert isinstance(got, list), f"{what} should give back a list, got {type(got).__name__}"
    for i, (g, e) in enumerate(zip(got, expected)):
        assert g == e, f"{what}: number {i + 1} should be {show(e)}, got {show(g)}"
    assert len(got) == len(expected), f"{what} should have {len(expected)} entries, got {len(got)}"


@pytest.mark.item(C, "9m", "to_utc", files=[TIMELINE])
def test_9m_to_utc():
    mine, ref = both(TIMELINE)
    for args, kwargs in [(("2026-12-03T05:09:12Z", "%Y-%m-%dT%H:%M:%S%z"), {}), (("2026-07-01T00:30:00+0200", "%Y-%m-%dT%H:%M:%S%z"), {}),
                         (("03/Dec/2026:06:20:31 +0100", "%d/%b/%Y:%H:%M:%S %z"), {"minutes_fast": 6}), (("03.12.2026 07:42:10", "%d.%m.%Y %H:%M:%S"), {"offset_hours": 1}),
                         (("03.12.2026 07:42:10", "%d.%m.%Y %H:%M:%S"), {}), (("31.12.2026 21:00:00", "%d.%m.%Y %H:%M:%S"), {"offset_hours": -5, "minutes_fast": -3})]:
        got, expected = mine.to_utc(*args, **kwargs), ref.to_utc(*args, **kwargs)
        call = f"to_utc({args[0]!r}, ..." + "".join(f", {k}={v}" for k, v in kwargs.items()) + ")"
        assert isinstance(got, datetime), f"{call} should give back a datetime, got {got!r}"
        assert got.tzinfo is not None, f"{call} gave a time without a time zone"
        assert got == expected, f"{call} should be {expected}, got {got}"
        assert got.utcoffset() == timedelta(0), f"{call} is the right moment, but not written in UTC: use .astimezone(timezone.utc)"


@pytest.mark.item(C, "9m", "the three loaders", files=[TIMELINE, *LOGS_9M])
def test_9m_loaders(tmp_path):
    mine, ref = both(TIMELINE)
    (tmp_path / "vpn.log").write_text("nothing here\n2026-12-04T22:59:59Z LOGOUT ok account=lea from=192.0.2.9\n2026-12-04T23:0\n", encoding="utf-8")
    (tmp_path / "fileserver.log").write_text("[04/Dec/2026:00:03:00 +0100] lea DELETE a.txt\n[04/Dec/2026 oh no\n", encoding="utf-8")
    (tmp_path / "door.csv").write_text("time,person,door,direction\n04.12.2026 00:30:00,Lea,side door,out\n4 Dec,Lea,side door,in\n", encoding="utf-8")
    for name, rel in zip(("load_vpn", "load_files", "load_door"), LOGS_9M):
        for path in (reference(rel), tmp_path / rel.rsplit("/", 1)[1]):
            same(getattr(mine, name)(path), getattr(ref, name)(path), f"{name}({path.name})")


@pytest.mark.item(C, "9m", "merge and around", files=[TIMELINE])
def test_9m_merge():
    mine, ref = both(TIMELINE)
    at = lambda minute, source: {"time": datetime(2026, 12, 3, 5, minute, tzinfo=timezone.utc), "source": source, "who": "x", "what": "y"}
    lists = [[at(9, "vpn"), at(3, "vpn")], [], [at(9, "door"), at(1, "door"), at(20, "door")], [at(9, "files")]]
    events = ref.merge(lists)
    same(mine.merge(lists), events, "merge()")
    for minute, minutes in ((9, 0), (9, 6), (9, 8), (9, 11), (40, 5)):
        when = datetime(2026, 12, 3, 5, minute, tzinfo=timezone.utc)
        same(mine.around(events, when, minutes), ref.around(events, when, minutes), f"around(..., {when:%H:%M}, {minutes})")


@pytest.mark.item(C, "9m", "timeline.py output", files=[TIMELINE, *LOGS_9M])
def test_9m_output():
    compare_output(TIMELINE)


@pytest.mark.item(C, "9m", "the case", files=[f"{P}/9m_timeline/case.txt"])
def test_9m_case(note):
    note(f"{check_answers(f'{P}/9m_timeline/case.txt')} answers correct")


def compare_output(rel):
    expected, proc = run_py(reference(rel)).stdout, run_py(learner(rel))
    name = rel.rsplit("/", 1)[1]
    assert proc.returncode == 0, f"{name} crashed: {last_line(proc.stderr)}"
    for got, want in zip(proc.stdout.splitlines(), expected.splitlines()):
        assert got.rstrip() == want.rstrip(), f"{name} should print {want!r}, but printed {got!r}"
    assert proc.stdout.split() == expected.split(), f"{name} printed {len(proc.stdout.splitlines())} lines instead of {len(expected.splitlines())}"


# ---------- 9n: the monthly report ----------
REPORT = f"{P}/9n_monthly_report/report.py"
WORDS_9N = f"{P}/9n_monthly_report/words.txt"
DATA_9N = [f"{P}/9n_monthly_report/{name}" for name in ("logins.csv", "checked.csv", "computers.csv", "mails.csv")]
HEADINGS = ["Summary", "Alarms", "False alarms", "Choosing the limit", "Updates", "Reported mails", "What to do", "What we don't know"]


def read(rel):
    with open(reference(rel), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def small_logins():
    """Handmade: a success before, during and after the failures, midnight in the middle, two addresses, a strange name."""
    rows, clock = [], datetime(2026, 11, 3, 23, 30)

    def add(account, address, result, count=1):
        nonlocal clock
        for _ in range(count):
            clock += timedelta(minutes=1)
            rows.append({"time": f"{clock:%Y-%m-%d %H:%M:%S}", "account": account, "address": address, "result": result})
    add("ada", "192.0.2.5", "ok"); add("ada", "192.0.2.5", "fail", 4); add("ada", "192.0.2.5", "ok"); add("ben", "203.0.113.5", "fail", 3)
    add("cleo", "203.0.113.5", "fail", 2); add("ben", "203.0.113.5", "ok"); add("ben", "203.0.113.5", "fail", 30); add("+dan", "203.0.113.5", "fail", 2)
    add("cleo", "203.0.113.5", "ok", 2); add("ada", "192.0.2.5", "ok"); add("eve", "198.51.100.5", "fail", 5)
    return rows


SMALL_CHECKED = [{"day": "2026-11-04", "address": "192.0.2.5", "result": "harmless", "reason": "wrong day"},
                 {"day": "2026-11-03", "address": "203.0.113.5", "result": "harmless", "reason": "-a test"},
                 {"day": "2026-11-04", "address": "198.51.100.5", "result": "attack", "reason": "=unknown"}]


@pytest.mark.item(C, "9n", "the rule", files=[REPORT, *DATA_9N])
def test_9n_rule():
    mine, ref = both(REPORT)
    for logins, limits, where in ((small_logins(), (1, 3, 5, 6, 99), "a small test list"), (read(DATA_9N[0]), (5, 10, 60), "logins.csv")):
        for limit in limits:
            same(mine.login_alarms(logins, limit), ref.login_alarms(logins, limit), f"login_alarms({where}, {limit})")
    alarm = lambda day, address, got_in: {"day": day, "address": address, "failed": 9, "accounts": ["ada"], "got_in": got_in}
    for a in [alarm("2026-11-03", "203.0.113.5", ["ada"]), alarm("2026-11-04", "203.0.113.5", ["ada"]), alarm("2026-11-04", "203.0.113.5", []),
              alarm("2026-11-04", "198.51.100.5", []), alarm("2026-11-04", "198.51.100.5", ["ada"]), alarm("2026-11-03", "192.0.2.5", [])]:
        got, expected = mine.judge(a, SMALL_CHECKED), ref.judge(a, SMALL_CHECKED)
        assert got == expected, f"judge() for {a['day']} {a['address']} with got_in={a['got_in']} should be {expected}, got {got!r}"


@pytest.mark.item(C, "9n", "the numbers", files=[REPORT, *DATA_9N])
def test_9n_numbers():
    mine, ref = both(REPORT)
    checked = read(DATA_9N[1])
    same(mine.compare_limits(read(DATA_9N[0]), checked, [5, 10, 20, 50]), ref.compare_limits(read(DATA_9N[0]), checked, [5, 10, 20, 50]), "compare_limits()")
    same(mine.compare_limits(small_logins(), SMALL_CHECKED, [1, 5]), ref.compare_limits(small_logins(), SMALL_CHECKED, [1, 5]), "compare_limits(a small test list)")
    computers = [{"computer": c, "owner": o, "last_update": d} for c, o, d in (("B", "x", "2026-01-10"), ("A", "y", "2026-01-10"), ("C", "z", "2026-02-01"), ("D", "z", "2026-01-31"), ("E", "x", "2025-12-31"))]
    for rows, today, days in ((read(DATA_9N[2]), datetime(2026, 12, 1), 30), (computers, datetime(2026, 3, 3), 30), (computers, datetime(2026, 3, 3), 400)):
        same(mine.old_computers(rows, today, days), ref.old_computers(rows, today, days), f"old_computers(..., {days})")
    for mails in (read(DATA_9N[3]), [{"result": "harmless", "clicked": "yes"}]):
        assert mine.mail_numbers(mails) == ref.mail_numbers(mails), f"mail_numbers() should be {ref.mail_numbers(mails)}, got {mine.mail_numbers(mails)}"


@pytest.mark.item(C, "9n", "alarms.csv", files=[REPORT])
def test_9n_table(tmp_path):
    mine, ref = both(REPORT)
    for text in ("ada", "=1+1", "+49", "-x", "@home", "a=b", ""):
        assert mine.safe_cell(text) == ref.safe_cell(text), f"safe_cell({text!r}) should be {ref.safe_cell(text)!r}, got {mine.safe_cell(text)!r}"
    alarms = ref.login_alarms(small_logins(), 2)
    for module, name in ((mine, "mine.csv"), (ref, "ref.csv")):
        module.write_alarms(alarms, SMALL_CHECKED, tmp_path / name)
    got, expected = (list(csv.reader((tmp_path / name).open(newline="", encoding="utf-8"))) for name in ("mine.csv", "ref.csv"))
    same(got, expected, "the rows of alarms.csv")


@pytest.mark.item(C, "9n", "report.md", files=[REPORT, WORDS_9N, *DATA_9N])
def test_9n_report(tmp_path):
    mine, ref = both(REPORT)
    words = ref.read_words(learner(WORDS_9N))
    for name, least in (("summary", 10), ("to_do", 8), ("unknown", 6)):
        assert len(words.get(name, "").split()) >= least, f"words.txt: write at least {least} words after {name!r}, all in one line"
    # the program runs in a copy of the folder, so that the learner's own report.md stays as it is
    folder = tmp_path / "9n"
    folder.mkdir()
    shutil.copy(learner(REPORT), folder)
    shutil.copy(learner(WORDS_9N), folder)
    for rel in DATA_9N:
        shutil.copy(reference(rel), folder)
    proc = run_py(folder / "report.py")
    assert proc.returncode == 0, f"report.py crashed: {last_line(proc.stderr)}"
    for name in ("report.md", "alarms.csv"):
        assert (folder / name).exists(), f"report.py didn't write {name}"
    text = read_text_any(folder / "report.md")
    lines = [line.strip() for line in text.splitlines()]
    assert lines and lines[0] == "# Security report: November 2026", "the first line of report.md should be: # Security report: November 2026"
    found = [line[3:].strip() for line in lines if line.startswith("## ")]
    assert found == HEADINGS, f"the headings of report.md should be {HEADINGS}, got {found}"
    parts = dict(zip(HEADINGS, ("\n".join(lines).split("\n## ")[1:])))

    def needs(heading, *things):
        for thing in things:
            assert str(thing) in parts[heading], f"report.md: {thing!r} should be under '## {heading}'"
    logins, checked = read(DATA_9N[0]), read(DATA_9N[1])
    judged = [(a, *ref.judge(a, checked)) for a in ref.login_alarms(logins, mine.LIMIT)]
    false = [j for j in judged if j[1] == "false alarm"]
    needs("Summary", words["summary"], len(judged), len(false))
    for alarm, level, reason in judged:
        row = lambda heading: [line for line in parts[heading].splitlines() if alarm["day"] in line and alarm["address"] in line]
        here, there = ("False alarms", "Alarms") if level == "false alarm" else ("Alarms", "False alarms")
        assert row(here), f"report.md: the alarm of {alarm['day']} from {alarm['address']} should be under '## {here}', in one line"
        assert not row(there), f"report.md: the alarm of {alarm['day']} from {alarm['address']} belongs under '## {here}', not under '## {there}'"
        wanted = [reason] if level == "false alarm" else [level, str(alarm["failed"]), *alarm["got_in"]]
        missing = [w for w in wanted if w not in row(here)[0]]
        assert not missing, f"report.md, '## {here}': the line of {alarm['day']} should also have {missing[0]!r} in it"
    firsts = [(min(i for i, line in enumerate(parts["Alarms"].splitlines()) if a["day"] in line and a["address"] in line), level) for a, level, _ in judged if level != "false alarm"]
    assert [level for _, level in sorted(firsts)] == sorted(level for _, level in firsts), "report.md, '## Alarms': the alarms with the level high come first"
    for limit, count, wrong in ref.compare_limits(logins, checked, [5, 10, 20, 50]):
        numbers = [[word for word in line.replace("|", " ").split() if word.isdigit()] for line in parts["Choosing the limit"].splitlines()]
        assert [str(limit), str(count), str(wrong)] in numbers, f"report.md, '## Choosing the limit': there should be a line with {limit}, {count} and {wrong}"
    old = ref.old_computers(read(DATA_9N[2]), datetime(2026, 12, 1), 30)
    for days, computer, owner in old:
        needs("Updates", computer, owner, days)
    for row in read(DATA_9N[2]):
        assert row["computer"] in [o[1] for o in old] or row["computer"] not in parts["Updates"], f"report.md, '## Updates': {row['computer']} isn't old enough for this list"
    needs("Reported mails", *ref.mail_numbers(read(DATA_9N[3])).values())
    needs("What to do", words["to_do"])
    needs("What we don't know", words["unknown"])


# ---------- 9o: the assessment ----------
EXAM = f"{P}/9o_assessment"


def reread(lessons, check):
    """check(rel), with the lessons to reread in front of its message once the learner has written something."""
    def grade(rel):
        try:
            check(rel)
        except NotImplementedError:
            pytest.fail(f"{rel.rsplit('/', 1)[1]} isn't finished yet", pytrace=False)
        except (AssertionError, pytest.fail.Exception) as err:
            pytest.fail(("" if has_fillmein(rel) else f"Worth rereading: {lessons}. ") + str(err), pytrace=False)
    return grade


def count_and_rank(rel):
    mine, ref = both(rel)
    who, rank, many = ("source", "blocked_by_source", "scanners") if "a1_" in rel else ("person", "pages_by_person", "wanderers")
    same(mine.load(reference(rel).with_suffix(".csv")), ref.load(reference(rel).with_suffix(".csv")), "load()")
    rng = random.Random(9)
    rows = [{"source": f"192.0.2.{rng.randint(1, 9)}", "port": rng.randint(1, 9), "action": rng.choice(["allowed", "blocked"])} if who == "source" else
            {"person": rng.choice("ABCDEFG"), "printer": rng.choice(["P1", "P2", "P3", "P4"]), "pages": rng.randint(1, 4), "state": rng.choice(["done", "done", "failed"])} for _ in range(40)]
    for data in (ref.load(reference(rel).with_suffix(".csv")), rows, rows[:9], []):
        same(getattr(mine, rank)(data), getattr(ref, rank)(data), f"{rank}()")
        for limit in (1, 2, 3, 4):
            same(getattr(mine, many)(data, limit), getattr(ref, many)(data, limit), f"{many}(..., {limit})")
    compare_output(rel)


def read_a_log(rel):
    mine, ref = both(rel)
    a = "a2_" in rel
    name, who, log = ("guessed", "user", "a2_logins.log") if a else ("persistent", "badge", "b2_door.log")
    path = reference(rel).parent / log
    for line in path.read_text(encoding="utf-8").splitlines():
        got, expected = mine.parse(line), ref.parse(line)
        assert got == expected, f"parse({line!r}) should be {show(expected)}, got {show(got)}"
        assert got is None or got["time"].utcoffset() == timedelta(0), f"parse({line!r}): the time should be in UTC"
    same(mine.load(path), ref.load(path), f"load({log})")
    good, bad = ("ok", "FAIL") if a else ("open", "denied")
    start = datetime(2026, 12, 31, 23, 50, tzinfo=timezone.utc)
    for plan in ("xxxo", "xxoxo", "oxxxoxxxxo", "xXxXxoXO", "xxxoooxxx", "XXXxxO", "", "xxxxoxO"):  # small letters: one person, capital ones: another
        events = [{"time": start + timedelta(seconds=47 * i), who: "ada" if c.islower() else "ben", "ip" if a else "door": f"d{i % 2}", "result": bad if c in "xX" else good}
                  for i, c in enumerate(plan)]
        for limit in (1, 3):
            same(getattr(mine, name)(events, limit), getattr(ref, name)(events, limit),
                 f"{name}(..., {limit}) for these events in a row: {' '.join(e[who] + ':' + e['result'] for e in events) or 'none'}")
    compare_output(rel)


@pytest.mark.item(C, "9o", "assessment: count and rank", files=[f"{EXAM}/a1_firewall.py"], retake=[f"{EXAM}/b1_printer.py"])
def test_9o_count(note):
    either(note, reread("9a, 9b, 9c", count_and_rank), f"{EXAM}/a1_firewall.py", f"{EXAM}/b1_printer.py")


@pytest.mark.item(C, "9o", "assessment: read a log", files=[f"{EXAM}/a2_guessed.py"], retake=[f"{EXAM}/b2_door.py"])
def test_9o_log(note):
    either(note, reread("9c, 9d, 9m", read_a_log), f"{EXAM}/a2_guessed.py", f"{EXAM}/b2_door.py")


@pytest.mark.item(C, "9o", "assessment: the questions", files=[f"{EXAM}/quiz_a.txt"], retake=[f"{EXAM}/quiz_b.txt"])
def test_9o_questions(note):
    either(note, check_assessment, f"{EXAM}/quiz_a.txt", f"{EXAM}/quiz_b.txt")
