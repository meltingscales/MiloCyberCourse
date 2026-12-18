import csv
import random

import pytest

from helpers import both, last_line, learner, reference, run_py

C = "course904-pythonExcel"
P = "courses/course904-pythonExcel"
STATS = f"{P}/4a_apples/stats.py"
GRADES = f"{P}/4b_grades/grades.py"
GRADES_CSV = f"{P}/4b_grades/grades.csv"
APPLES_CSV = f"{P}/4a_apples/apples.csv"


@pytest.mark.item(C, "p4a", "apple stats (freebie)", files=[STATS, APPLES_CSV])
def test_p4a_stats():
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


@pytest.mark.item(C, "p4b", "load_grades", files=[GRADES, GRADES_CSV])
def test_p4b_load(tmp_path):
    mine, ref = both(GRADES)
    for path in (learner(GRADES_CSV), tmp_path / "r.csv"):
        if path.name == "r.csv":
            random_csv(path, 1)
        expected, got = ref.load_grades(path), mine.load_grades(path)
        assert isinstance(got, list) and len(got) == len(expected), f"expected {len(expected)} rows, got {len(got) if isinstance(got, list) else got!r}"
        assert got == expected, f"first row should be {expected[0]!r}, got {got[0]!r}"


@pytest.mark.item(C, "p4b", "average + rank", files=[GRADES, GRADES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2, 3])
def test_p4b_average_rank(tmp_path, seed):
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


@pytest.mark.item(C, "p4b", "grades.py output", files=[GRADES, GRADES_CSV])
def test_p4b_main():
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


@pytest.mark.item(C, "p4c", "parse_line", files=[ATTACKERS])
def test_p4c_parse():
    mine, ref = both(ATTACKERS)
    lines = learner(ACCESS_LOG).read_text(encoding="utf-8").splitlines()
    for line in lines + ["", "garbage", '1.2.3.4 - - [16/Dec/2026:01:0']:
        expected, got = ref.parse_line(line), mine.parse_line(line)
        assert got == expected, f"parse_line({line[:90]!r}...)\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "p4c", "find the attackers", files=[ATTACKERS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4c_analysis(tmp_path, seed):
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


@pytest.mark.item(C, "p4c", "attackers.py output", files=[ATTACKERS])
def test_p4c_main():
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


@pytest.mark.item(C, "p4d", "parse_auth_line", files=[SSH])
def test_p4d_parse():
    mine, ref = both(SSH)
    for line in learner(AUTH_LOG).read_text(encoding="utf-8").splitlines():
        expected, got = ref.parse_auth_line(line), mine.parse_auth_line(line)
        assert got == expected, f"parse_auth_line({line!r})\n  should be {expected}\n  got       {got}"


@pytest.mark.item(C, "p4d", "detect the break-in", files=[SSH])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4d_analysis(tmp_path, seed):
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


@pytest.mark.item(C, "p4d", "ssh_detector.py output", files=[SSH])
def test_p4d_main():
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


@pytest.mark.item(C, "p4g", "pandas: 4b again", files=[PANDAS])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4g_grades(tmp_path, seed):
    mine, ref = both(PANDAS)
    path = learner(GRADES_CSV)
    if seed is not None:
        path = tmp_path / "r.csv"
        random_csv(path, seed)
    expected, got = ref.rank_students(path), mine.rank_students(path)
    assert [n for n, _ in got] == [n for n, _ in expected], f"ranking should be {[n for n, _ in expected]}"
    assert [a for _, a in got] == pytest.approx([a for _, a in expected]), f"averages should be {expected}"
    assert "pandas" in learner(PANDAS).read_text(encoding="utf-8"), "use pandas for this one"


@pytest.mark.item(C, "p4g", "pandas: critters", files=[PANDAS, CRITTERS_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4g_critters(tmp_path, seed):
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


@pytest.mark.item(C, "p4g", "pandas_intro.py output", files=[PANDAS])
def test_p4g_main():
    check_main(PANDAS)


# ---------------- 4e passwords ----------------
PASSWORDS = f"{P}/4e_passwords/passwords.py"
BREACH_CSV = f"{P}/4e_passwords/breach.csv"
BENFORD = f"{P}/4f_benford/benford.py"
EXPENSES_CSV = f"{P}/4f_benford/expenses.csv"

TRICKY_PASSWORDS = ["", "a", "Password", "password1", "Tr0ub4dor&3", "correcthorsebatterystaple", "CorrectHorse!",
                    "aaaaaaaaaaaa", "AAAAAAAAAAA1", "abcdefghijk1!", "ABCDEFGHIJKL1", "hunter2", "日本語のパスワード12",
                    "with space 12A", "!!!!!!!!!!!!", "Summer2026", "summer2026!", "1234567890ab"]


@pytest.mark.item(C, "p4e", "password checks", files=[PASSWORDS])
def test_p4e_checks():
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


@pytest.mark.item(C, "p4e", "breach analysis", files=[PASSWORDS, BREACH_CSV])
@pytest.mark.parametrize("seed", [None, 1])
def test_p4e_analysis(tmp_path, seed):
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


@pytest.mark.item(C, "p4e", "passwords.py output", files=[PASSWORDS])
def test_p4e_main():
    check_main(PASSWORDS)


# ---------------- 4f Benford ----------------
@pytest.mark.item(C, "p4f", "Benford basics", files=[BENFORD])
def test_p4f_basics():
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


@pytest.mark.item(C, "p4f", "find the fraudster", files=[BENFORD, EXPENSES_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4f_suspects(tmp_path, seed):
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


@pytest.mark.item(C, "p4f", "benford.py output", files=[BENFORD])
def test_p4f_main():
    check_main(BENFORD)


# ---------------- 4h charts ----------------
CHARTS = f"{P}/4h_charts/charts.py"
EXCEL = f"{P}/4i_excel/excel_report.py"
SALES_XLSX = f"{P}/4i_excel/sales.xlsx"
CLEANUP = f"{P}/4j_cleanup/cleanup.py"
MESSY_CSV = f"{P}/4j_cleanup/signups_messy.csv"
MYDATA = f"{P}/4k_my_data/my_data.py"
STREAMING_JSON = f"{P}/4k_my_data/sample_streaming_history.json"
PHISHING = f"{P}/4l_phishing/phishing.py"
EMAILS_CSV = f"{P}/4l_phishing/emails.csv"


@pytest.mark.item(C, "p4h", "chart data", files=[CHARTS])
@pytest.mark.parametrize("seed", [None, 1])
def test_p4h_data(tmp_path, seed):
    mine, ref = both(CHARTS)
    grades, log = learner(GRADES_CSV), learner(ACCESS_LOG)
    if seed is not None:
        grades = tmp_path / "g.csv"
        random_csv(grades, seed)
        log = access_variant(tmp_path, seed)
    assert mine.grades_over_time(grades) == ref.grades_over_time(grades), "grades_over_time() is wrong"
    assert list(mine.failed_logins_per_hour(log)) == ref.failed_logins_per_hour(log), "failed_logins_per_hour() is wrong"


@pytest.mark.item(C, "p4h", "the charts", files=[CHARTS])
def test_p4h_charts(tmp_path):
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


@pytest.mark.item(C, "p4h", "charts.py output", files=[CHARTS])
def test_p4h_main():
    check_main(CHARTS)


# ---------------- 4i Excel ----------------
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


@pytest.mark.item(C, "p4i", "read the workbook", files=[EXCEL])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4i_read(tmp_path, seed):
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


@pytest.mark.item(C, "p4i", "write the formatted report", files=[EXCEL])
@pytest.mark.parametrize("seed", [None, 1])
def test_p4i_report(tmp_path, seed):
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


@pytest.mark.item(C, "p4i", "excel_report.py output", files=[EXCEL])
def test_p4i_main():
    check_main(EXCEL)


# ---------------- 4j cleanup ----------------
@pytest.mark.item(C, "p4j", "the cleaners", files=[CLEANUP])
def test_p4j_cleaners():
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


@pytest.mark.item(C, "p4j", "clean_rows", files=[CLEANUP, MESSY_CSV])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4j_rows(seed):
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


@pytest.mark.item(C, "p4j", "cleanup.py output", files=[CLEANUP])
def test_p4j_main():
    check_main(CLEANUP)


# ---------------- 4k my data ----------------
@pytest.mark.item(C, "p4k", "streaming history", files=[MYDATA])
@pytest.mark.parametrize("seed", [None, 1, 2])
def test_p4k_history(tmp_path, seed):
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


@pytest.mark.item(C, "p4k", "my_data.py output", files=[MYDATA])
def test_p4k_main():
    check_main(MYDATA)


# ---------------- 4l phishing ----------------
@pytest.mark.item(C, "p4l", "domains", files=[PHISHING])
def test_p4l_domains():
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


@pytest.mark.item(C, "p4l", "rules + scoring", files=[PHISHING])
def test_p4l_rules():
    mine, ref = both(PHISHING)
    with open(learner(EMAILS_CSV), newline="", encoding="utf-8") as f:
        emails = list(csv.DictReader(f))
    for e in crafted_emails() + emails:
        expected = ref.reasons(e)
        got = [tuple(r) for r in mine.reasons(e)]
        assert got == expected, f"reasons() for {e['subject'] or e['from_name'] or e['links']!r} should be {expected}, got {got}"
        assert mine.score(e) == ref.score(e), f"score() should be {ref.score(e)}"


@pytest.mark.item(C, "p4l", "precision + recall", files=[PHISHING, EMAILS_CSV])
@pytest.mark.parametrize("seed", [None, 1])
def test_p4l_evaluate(seed):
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


@pytest.mark.item(C, "p4l", "phishing.py output", files=[PHISHING])
def test_p4l_main():
    check_main(PHISHING)
