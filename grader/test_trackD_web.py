"""trackD: small web apps, attacked and repaired. Everything runs in this process: web_lab.Browser calls the app directly, no port is opened.

An attack is tried on the REFERENCE copy of vulnerable.py, so it counts even if the learner changed their own copy. A repaired app gets
the same requests as the reference: honest ones, the attack from the lesson, and variants that a half repair lets through."""
import re
import sys
import time
from pathlib import Path

import pytest

from helpers import check_answers, check_assessment, either, has_fillmein, learner, load_module, read_text_any, reference

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "courses/trackD-webSecurity"))
import web_lab  # noqa: E402
from web_lab import Browser, scripts, tags  # noqa: E402

C = "trackD-webSecurity"
P = "courses/trackD-webSecurity"
D1, D2, D3 = f"{P}/D1_first_app", f"{P}/D2_forms", f"{P}/D3_sessions"
D4, D5, D6 = f"{P}/D4_access", f"{P}/D5_sql_injection", f"{P}/D6_scripts"
D7, D8, D9 = f"{P}/D7_csrf", f"{P}/D8_files", f"{P}/D9_secrets_and_errors"
D10, D11 = f"{P}/D10_shop", f"{P}/D11_assessment"


# ---------- comparing pages ----------
def words(page: str) -> str:
    """The text that a visitor sees, with single spaces."""
    if "<" not in page:                                 # plain text, like a file
        return " ".join(page.split())
    return " ".join(" ".join(tag["text"] for tag in tags(page) if tag["tag"] not in ("script", "style")).split())


def view(page: str) -> list[str]:
    """The tags of a page, each with its attributes and its text. How something is escaped, and line breaks, make no difference.
    Hidden fields don't count: a repair may add or remove one."""
    seen = []
    for tag in tags(page):
        if tag["tag"] == "input" and tag["attrs"].get("type") == "hidden":
            if tag["text"].strip():
                seen.append(" ".join(tag["text"].split()))
            continue
        attrs = "".join(f' {name}="{value}"' for name, value in sorted(tag["attrs"].items()))
        seen.append(f"<{tag['tag']}{attrs}>" + " ".join(tag["text"].split()))
    return seen


def short(text, length=160) -> str:
    text = repr(text)
    return text if len(text) <= length else text[:length] + "..."


def alive(reply, what):
    """The app must have answered, not crashed."""
    if "crash" in reply:
        lines = [line for line in reply.get("details", "").splitlines() if ".py\", line" in line and "web_lab" not in line]
        where = re.search(r"line \d+", lines[-1]).group() + ": " if lines else ""
        raise AssertionError(f"{what}: the app crashed ({where}{reply['crash']})")


def same(mine, ref, what, look=view):
    """The learner's app answers like the reference."""
    alive(mine, what)
    if mine["status"] == 404 and "no page here" in mine["text"] and ref["status"] != 404:
        raise AssertionError(f"{what}: there's no such page. Is it in ROUTES?")
    assert mine["status"] == ref["status"], f"{what}: expected status {ref['status']} ({short(words(ref['text']), 70)}), got {mine['status']} ({short(words(mine['text']), 70)})"
    a, b = look(mine["text"]), look(ref["text"])
    if isinstance(a, str):
        assert a == b, f"{what}: expected the text {short(b)}, got {short(a)}"
        return
    for i, expected in enumerate(b):
        assert i < len(a), f"{what}: something is missing on the page: {short(expected)}"
        assert a[i] == expected, f"{what}: expected {short(expected)}, got {short(a[i])}"
    assert len(a) == len(b), f"{what}: there's too much on the page: {short(a[len(b)])}"


def plain(text):
    return " ".join(text.split())


def app(rel):
    """A fresh copy of the learner's app."""
    module = load_module(learner(rel))
    assert isinstance(getattr(module, "ROUTES", None), dict), f"{Path(rel).name} has no dictionary ROUTES"
    return module


def target(rel):
    """The app with the holes, as it was shipped (from the solutions repo)."""
    return load_module(reference(rel))


def login(browser, name="kim", password="tulip-7"):
    reply = browser.post("/login", name=name, password=password)
    alive(reply, f"logging in as {name}")
    assert reply["status"] == 200, f"{name} can't log in any more: status {reply['status']} ({short(words(reply['text']), 80)})"
    return reply


def attack(rel, *names):
    """The values that the learner found."""
    module = load_module(learner(rel))
    values = []
    for name in names:
        value = getattr(module, name, None)
        assert isinstance(value, str) and value != "FILLMEIN", f"{name} is still empty (write a text between the quotes)"
        values.append(value)
    return values


# ---------- quick quizzes ----------
LESSONS = ["D1_first_app", "D2_forms", "D3_sessions", "D4_access", "D5_sql_injection", "D6_scripts", "D7_csrf", "D8_files", "D9_secrets_and_errors"]


@pytest.mark.parametrize("rel", [
    pytest.param(f"{P}/{lesson}/quiz.txt", id=lesson[:2], marks=pytest.mark.item(C, f"{lesson[:2]}", "quick quiz", files=[f"{P}/{lesson}/quiz.txt"]))
    for lesson in LESSONS])
def test_D_quiz(note, rel):
    note(f"{check_answers(rel)} answers correct")


# ---------- D1 ----------
@pytest.mark.item(C, "D1", "the meeting rooms", files=[f"{D1}/app.py"])
def test_D1_app():
    mine, ref = app(f"{D1}/app.py"), target(f"{D1}/app.py")
    pages = ["/", "/room?name=lab", "/room?name=hall", "/room?name=cellar", "/room", "/free?seats=10", "/free?seats=12", "/free?seats=80",
             "/free?seats=81", "/free?seats=0", "/free?seats=ten", "/free?seats=", "/free"]
    for address in pages:
        same(Browser(mine).get(address), Browser(ref).get(address), address)
    for module in (mine, ref):                          # with other rooms, the pages must follow
        module.ROOMS.clear()
        module.ROOMS.update({"kitchen": 3, "studio": 25})
    for address in ["/", "/room?name=studio", "/room?name=lab", "/free?seats=10"]:
        same(Browser(mine).get(address), Browser(ref).get(address), f"{address} with other rooms in ROOMS")


# ---------- D2 ----------
@pytest.mark.item(C, "D2", "cheat the ticket shop", files=[f"{D2}/attack.py"])
def test_D2_attack():
    price, number = attack(f"{D2}/attack.py", "PRICE", "NUMBER")
    shop = target(f"{D2}/vulnerable.py")

    def total(**form):
        reply = Browser(shop).post("/order", kind="adult", **form)
        found = re.search(r"Total: (-?\d+) euros", reply["text"])
        assert found, f"with {form} the shop doesn't sell anything: {reply.get('crash') or short(words(reply['text']))}"
        return int(found.group(1))
    paid = total(number="5", price=price)
    assert paid == 0, f"PRICE = {price!r}: 5 adult tickets cost {paid} euros in total. It should be 0"
    owed = total(number=number, price="15")
    assert owed <= -100, f"NUMBER = {number!r}: the total is {owed} euros. It should be -100 or lower: then the shop owes you money"


@pytest.mark.item(C, "D2", "repair the ticket shop", files=[f"{D2}/fixed.py"])
def test_D2_fixed():
    mine, ref = app(f"{D2}/fixed.py"), target(f"{D2}/fixed.py")
    home = Browser(mine).get("/")
    alive(home, "/")
    assert [k for k in ref.PRICES if k in words(home["text"])] == list(ref.PRICES), "/ doesn't show the tickets any more"
    cases = [{"kind": "adult", "number": "1"}, {"kind": "child", "number": "5"}, {"kind": "adult", "number": "5", "price": "0"},
             {"kind": "adult", "number": "2", "price": "15"}, {"kind": "child", "number": "3", "price": "oops"}, {"kind": "adult", "number": "0"},
             {"kind": "adult", "number": "6"}, {"kind": "adult", "number": "-7", "price": "15"}, {"kind": "adult", "number": "two"},
             {"kind": "adult", "number": ""}, {"kind": "adult"}, {"kind": "adult", "number": "1.5"}, {"kind": "senior", "number": "1"},
             {"number": "1"}, {}]
    for form in cases:
        same(Browser(mine).post("/order", **form), Browser(ref).post("/order", **form), f"order {form}")


# ---------- D3 ----------
@pytest.mark.item(C, "D3", "become the manager", files=[f"{D3}/attack.py"])
def test_D3_attack():
    [session_id] = attack(f"{D3}/attack.py", "SESSION_ID")
    browser = Browser(target(f"{D3}/vulnerable.py"))
    login(browser)
    browser.cookies["session"] = session_id
    page = words(browser.get("/")["text"])
    assert "manager" in page, f"SESSION_ID = {session_id!r}: the page says {short(page, 90)}. It should be the page of the manager"


@pytest.mark.item(C, "D3", "repair the sessions", files=[f"{D3}/fixed.py"])
def test_D3_fixed(monkeypatch):
    import random
    monkeypatch.setattr(time, "time", lambda: 1_800_000_000.0)      # an id made from the clock or from `random` comes out the same twice
    monkeypatch.setattr(time, "time_ns", lambda: 1_800_000_000_000_000_000)
    runs = []
    for _ in range(2):
        random.seed(7)
        mine, found = app(f"{D3}/fixed.py"), []
        for _ in range(4):
            browser = Browser(mine)
            page = words(login(browser)["text"])
            assert "Hello, kim" in page and "session" in browser.cookies, f"after logging in, the page says {short(page, 90)}. Does it still set the cookie session?"
            found.append(browser.cookies["session"])
        runs.append(found)
    ids = runs[0] + runs[1]
    assert min(map(len, ids)) >= 22, f"a session id like {ids[0]!r} is too short: secrets.token_hex(16) gives 32 characters"
    assert not set(runs[0]) & set(runs[1]), "after a restart, the app gives the same session ids again. So somebody can calculate them. Use the module secrets"
    assert len(set(ids)) == len(ids), "two logins got the same session id"
    flags = browser.flags["session"]
    assert "httponly" in flags, "the cookie of the login doesn't say HttpOnly"
    assert flags.get("samesite", "").lower() in ("lax", "strict"), "the cookie of the login doesn't say SameSite=Lax"
    guess = Browser(mine)
    for number in ["", *map(str, range(1000, 1012))]:
        guess.cookies["session"] = number
        assert "Hello" not in guess.get("/")["text"], f"the session id {number!r} still opens somebody's page"
    wrong = Browser(mine).post("/login", name="kim", password="tulip-8")
    assert wrong["status"] == 401, f"a wrong password gives status {wrong['status']}, not 401"

    kim, ben = Browser(mine), Browser(mine)
    login(kim)
    login(ben, "ben", "ben-likes-soup")
    copied = kim.cookies["session"]
    reply = kim.post("/logout")
    alive(reply, "/logout")
    assert "Hello" not in reply["text"], "after logging out, the page still says Hello"
    thief = Browser(mine)
    thief.cookies["session"] = copied
    assert "Hello" not in thief.get("/")["text"], "kim logged out, but the old session id still opens kim's page. The server has to forget it too"
    assert "Hello, ben" in ben.get("/")["text"], "when kim logs out, ben is logged out too. Remove only the one session"
    alive(Browser(mine).post("/logout"), "logging out without being logged in")


# ---------- D4 ----------
@pytest.mark.item(C, "D4", "see what isn't yours", files=[f"{D4}/attack.py"])
def test_D4_attack():
    other, hidden = attack(f"{D4}/attack.py", "OTHER_ID", "HIDDEN_PAGE")
    slips = target(f"{D4}/vulnerable.py")
    browser = Browser(slips)
    reply = browser.get(hidden)
    assert "All payslips" in reply["text"], f"HIDDEN_PAGE = {hidden!r}: that shows {short(words(reply['text']), 80)}. Look at /robots.txt"
    login(browser)
    page = words(browser.get("/payslip", id=other)["text"])
    assert re.search(r"(ada|vera): \d+ euros", page), f"OTHER_ID = {other!r}: that shows {short(page, 80)}. It should be a payslip of ada or vera"


@pytest.mark.item(C, "D4", "ask the right questions", files=[f"{D4}/fixed.py"])
def test_D4_fixed():
    people = {"nobody": None, "kim": "tulip-7", "ada": "ada-and-the-sea", "vera": "9-owls-on-a-roof"}

    def ask(module, who, method, address, form):
        browser = Browser(module)
        if people[who]:
            login(browser, who, people[who])
        browser.cookies["role"] = "manager"             # made up by the visitor: it must not help
        return browser.get(address) if method == "GET" else browser.post(address, **form)
    steps = [("GET", "/", {}), *[("GET", f"/payslip?id={n}", {}) for n in ("301", "302", "303", "999")], ("GET", "/payslip", {}), ("GET", "/payslip?id=302&role=manager", {}),
             ("GET", "/all-payslips", {}), ("GET", "/robots.txt", {}), ("POST", "/delete", {"id": "301"}), ("POST", "/delete", {"id": "302", "role": "manager"}), ("POST", "/delete", {"id": "999"}),
             ("POST", "/delete", {})]
    for who in people:
        for method, address, form in steps:
            mine, ref = app(f"{D4}/fixed.py"), target(f"{D4}/fixed.py")
            what = f"{who} asks for {address}" + (f" with {form}" if form else "")
            same(ask(mine, who, method, address, form), ask(ref, who, method, address, form), what)
            assert sorted(mine.PAYSLIPS) == sorted(ref.PAYSLIPS), f"{what}: afterwards the payslips {sorted(mine.PAYSLIPS)} are left, and it should be {sorted(ref.PAYSLIPS)}"


# ---------- D5 ----------
@pytest.mark.item(C, "D5", "three SQL injections", files=[f"{D5}/attack.py"])
def test_D5_attack(capsys):
    name, text, number = attack(f"{D5}/attack.py", "LOGIN_NAME", "SEARCH", "ARTICLE_ID")
    desk = target(f"{D5}/vulnerable.py")

    def tried(reply, what):
        sql = [line for line in capsys.readouterr().out.splitlines() if line.startswith("SQL:")]
        return f"{what}: {'the database refuses this (' + reply['crash'] + ')' if 'crash' in reply else 'the page says ' + short(words(reply['text']), 90)}. The command was: {sql[-1][5:] if sql else '?'}"
    reply = Browser(desk).post("/login", name=name, password="xxx")
    assert "logged in as admin" in reply["text"], tried(reply, f"LOGIN_NAME = {name!r}")
    reply = Browser(desk).get("/search", text=text)
    assert "Laptops that will be replaced" in reply["text"], tried(reply, f"SEARCH = {text!r}")
    reply = Browser(desk).get("/article", id=number)
    assert "blue-whale-88" in reply["text"], tried(reply, f"ARTICLE_ID = {number!r}")


@pytest.mark.item(C, "D5", "a ? in place of the text", files=[f"{D5}/fixed.py"])
def test_D5_fixed():
    mine, ref = app(f"{D5}/fixed.py"), target(f"{D5}/fixed.py")

    def compare(what, ask):
        a, b = ask(Browser(mine)), ask(Browser(ref))
        if "OperationalError" in a.get("crash", "") or "Warning" in a.get("crash", ""):
            raise AssertionError(f"{what}: the text still changes the SQL command ({a['crash']})")
        same(a, b, what)
    for name, password in [("kim", "tulip-7"), ("o'neil", "green-door-4"), ("kim", "wrong"), ("", ""), ("KIM", "tulip-7"), ("admin' --", "xxx"), ("admin'--", "x"), ("admin'/*", "x"),
                           ("admin' OR '1'='1", "x"), ("' oR 1=1 --", ""), ("kim", "' OR '1'='1"), ("x", "' UNION SELECT 'admin' --"), ('admin" --', "x"), ("admin''  --", "x")]:
        compare(f"logging in as {name!r} with {password!r}", lambda b: b.post("/login", name=name, password=password))
    for text in ["", "printer", "PDF", "select", "or", "O'Neil", "Wi-Fi", "nothing like it", "?", "' OR 1=1 --", "' or '1'='1", "x%' OR public=0 --", "'/**/OR/**/public=0/**/--",
                 "' UNION SELECT 1, password FROM users --", "%' AND 0=1 OR id=4 --", '"']:
        compare(f"searching for {text!r}", lambda b: b.get("/search", text=text))
    for number in ["1", "2", "5", "4", "6", "77", "", "abc", "0 OR id = 4", "4 --", "0 OR 1=1", "0/**/or/**/id=6", "0 UNION SELECT name, password FROM users", "'", "1; DROP TABLE articles"]:
        compare(f"the article {number!r}", lambda b: b.get("/article", id=number))


# ---------- D6 ----------
EVIL = ["<script>alert(1)</script>", "<img src=x onerror=alert(1)>", "<ScRiPt>alert(1)</sCrIpT>", "<scr<script>ipt>alert(1)</scr</script>ipt>", '"><script>alert(1)</script>',
        '" onfocus="alert(1)" autofocus x="', "' onfocus='alert(1)' autofocus x='", "<svg/onload=alert(1)>", '<a href="javascript:alert(1)">umbrella</a>', "<b>big</b>", "&lt;b&gt;"]
HONEST = ["a blue scarf", "Tom & Jerry <3", 'a 5" pipe', "Ann's book", "2 < 3 and 5 > 4", ""]


@pytest.mark.item(C, "D6", "run a script", files=[f"{D6}/attack.py"])
def test_D6_attack():
    message, text = attack(f"{D6}/attack.py", "MESSAGE", "SEARCH")
    board = target(f"{D6}/vulnerable.py")
    reply = Browser(board).post("/add", name="Kim", text=message)
    assert any("alert(" in s for s in scripts(reply["text"])), f"MESSAGE = {message!r}: it's on the page, but a browser wouldn't run an alert(1) from it"
    reply = Browser(target(f"{D6}/vulnerable.py")).get("/search", q=text)
    box = next((t for t in tags(reply["text"]) if t["attrs"].get("name") == "q"), None)
    assert any("alert(" in s for s in scripts(reply["text"])), \
        f"SEARCH = {text!r}: a browser wouldn't run an alert(1) from it. The search box now has the value {short(box['attrs'].get('value', '')) if box else '?'}, so your text is still inside the quotes"


@pytest.mark.item(C, "D6", "escape everything", files=[f"{D6}/fixed.py"])
def test_D6_fixed():
    for text in HONEST + EVIL:
        mine, ref = app(f"{D6}/fixed.py"), target(f"{D6}/fixed.py")
        for field, form in (("text", {"name": "Kim", "text": text}), ("name", {"name": text, "text": "an umbrella"})):
            a, b = Browser(mine).post("/add", **form), Browser(ref).post("/add", **form)
            check_scripts(a, f"the {field} {text!r} on /")
            same(a, b, f"the {field} {text!r} on /")
        for q in (text, "umbrella"):
            a, b = Browser(mine).get("/search", q=q), Browser(ref).get("/search", q=q)
            check_scripts(a, f"/search for {q!r}")
            same(a, b, f"/search for {q!r}")
    for address in ("/", "/search?q=key"):
        check_csp(Browser(app(f"{D6}/fixed.py")).get(address), address)


def check_scripts(reply, what):
    found = scripts(reply["text"])
    assert not found, f"{what}: a browser would still run this as a script: {short(found[0], 90)}"


def check_csp(reply, what):
    alive(reply, what)
    policy = next((v for k, v in reply["headers"].items() if k.lower() == "content-security-policy"), None)
    assert policy is not None, f"{what} comes without the header Content-Security-Policy"
    rules = {part.split()[0].lower(): part.split()[1:] for part in policy.split(";") if part.split()}
    allowed = rules.get("script-src", rules.get("default-src"))
    assert allowed in (["'self'"], ["'none'"]), f"{what}: the policy {policy!r} doesn't forbid scripts inside the page. It should be: default-src 'self'"


# ---------- D7 ----------
OLD_TRAP = """<a href="http://localhost:8080/contact/delete?name=ada">x</a><img src="http://localhost:8080/contact/delete?name=ada">
<form method="post" action="http://localhost:8080/transfer"><input name="to" value="mallory"><input name="amount" value="100">%s</form><script>document.forms[0].submit()</script>"""
DELETE_TRAP = """<form method="post" action="http://localhost:8080/contact/delete"><input name="name" value="ada">%s</form><script>document.forms[0].submit()</script>"""


@pytest.mark.item(C, "D7", "set a trap", files=[f"{D7}/trap.html"])
def test_D7_trap():
    page = read_text_any(learner(f"{D7}/trap.html"))
    bank = target(f"{D7}/vulnerable.py")
    kim = Browser(bank)
    login(kim)
    replies = kim.visit_trap(page)
    assert "127.0.0.1" not in page, "write localhost in the addresses, not 127.0.0.1: for a browser that's another website, so it doesn't send the cookie"
    seen = ", ".join(f"{r['method']} {r['address']} -> {r['status']}" for r in replies) or "nothing"
    assert bank.CONTACTS["kim"] == ["ben"], f"the link didn't delete the contact ada. The bank got: {seen}"
    assert bank.MONEY["mallory"] == 120 and bank.MONEY["kim"] == 400, f"mallory has {bank.MONEY['mallory']} euros, and should have 120. The bank got: {seen}"


@pytest.mark.item(C, "D7", "a token in every form", files=[f"{D7}/fixed.py"])
def test_D7_fixed():
    def bank_with_kim():
        bank = app(f"{D7}/fixed.py")
        kim = Browser(bank)
        return bank, kim, login(kim)

    bank, kim, page = bank_with_kim()
    # honest use, with the forms of the page itself
    try:
        reply = kim.submit(page, "/transfer", to="ada", amount="50")
        alive(reply, "sending 50 euros to ada")
        assert bank.MONEY["kim"] == 450 and bank.MONEY["ada"] == 350, f"kim sends 50 euros to ada with the form of the page, and it doesn't arrive: {short(words(reply['text']), 90)}"
        reply = kim.submit(kim.get("/"), "/contact/delete")
        alive(reply, "deleting a contact")
        assert len(bank.CONTACTS["kim"]) == 1, f"kim deletes a contact with the form of the page, and it's still there: {short(words(reply['text']), 90)}"
        reply = kim.submit(kim.get("/"), "/transfer", to="ada", amount="9999")
        assert reply["status"] == 400, f"kim sends more money than there is: expected status 400, got {reply['status']}"
    except LookupError as problem:
        raise AssertionError(f"on kim's page {problem}") from None

    # the contact mustn't disappear by GET, and nothing without the right token. old_browser: as if SameSite didn't exist
    def spring(trap, what, prepare=None):
        bank, kim, _ = bank_with_kim()
        if prepare:
            prepare(bank, kim)
        before = (dict(bank.MONEY), {k: list(v) for k, v in bank.CONTACTS.items()})
        replies = kim.visit_trap(trap, old_browser=True)
        for reply in replies:
            alive(reply, what)
        accepted = ", ".join(f"{reply['method']} {reply['address']}" for reply in replies if reply["status"] < 400)
        assert (bank.MONEY, bank.CONTACTS) == before, f"{what}: the trap still works. The bank accepted {accepted}"

    def new_session(bank, kim):                         # a session that never opened the page with the forms: no token yet
        web_lab.SESSIONS["test"] = {"user": "kim"}
        kim.cookies = {"bank": "test"}

    def token_field(value):
        return f'<input name="token" value="{value}">'
    for name, trap in (("a transfer", OLD_TRAP), ("deleting a contact", DELETE_TRAP)):
        spring(trap % "", f"{name} without a token")
        spring(trap % "", f"{name} without a token, before kim has one", new_session)
        for wrong in ("", "None", "0" * 32):
            spring(trap % token_field(wrong), f"{name} with the token {wrong!r}")
    fresh = app(f"{D7}/fixed.py")
    mallory = Browser(fresh)
    page = login(mallory, "mallory", "red-herring-3")
    own = {k: v for form in web_lab.forms(page["text"]) for k, v in form["fields"].items() if k not in ("to", "amount", "name")}
    kim = Browser(fresh)
    login(kim)
    money = dict(fresh.MONEY)
    kim.visit_trap(OLD_TRAP % "".join(f'<input name="{k}" value="{v}">' for k, v in own.items()), old_browser=True)
    assert fresh.MONEY == money, "mallory's own token also works for kim. Each session needs a token of its own"
    refused = Browser(app(f"{D7}/fixed.py"))
    login(refused)
    reply = refused.post("/transfer", to="ada", amount="1")
    assert reply["status"] == 403, f"a transfer without a token gives status {reply['status']}. It should be 403"
    assert Browser(fresh).post("/transfer", to="ada", amount="1")["status"] == 401, "a transfer without logging in should give status 401"

    flags = kim.flags.get("bank", {})
    assert flags.get("samesite", "").lower() in ("lax", "strict"), f"the cookie of the login says SameSite={flags.get('samesite', '(nothing)')}, and should say Lax"
    assert "httponly" in flags, "the cookie of the login lost its HttpOnly"


# ---------- D8 ----------
PNG, JPG = b"\x89PNG\r\n\x1a\n" + b"picture" * 20, b"\xff\xd8\xff\xe0" + b"photo" * 20


@pytest.mark.item(C, "D8", "climb out of the folder", files=[f"{D8}/attack.py"])
def test_D8_attack():
    page, upload = attack(f"{D8}/attack.py", "PAGE_NAME", "UPLOAD_NAME")
    page, upload = page.replace("\\", "/"), upload.replace("\\", "/")      # \ works on Windows, and the grader may run on Linux
    book = target(f"{D8}/vulnerable.py")
    reply = Browser(book).get("/page", name=page)
    assert "vera 3900" in reply["text"], f"PAGE_NAME = {page!r}: the page says {short(words(reply['text']) or reply['text'], 90)}. From handbook/, how do you get to private/?"
    where = (book.UPLOADS / upload).resolve()
    assert where.is_relative_to(book.SITE), f"UPLOAD_NAME = {upload!r} leads out of the folder of this app. Stay inside it"
    reply = Browser(book).upload("/upload", "photo", upload, "Kim was here\n")
    alive(reply, f"UPLOAD_NAME = {upload!r}")
    assert "Kim was here" in Browser(book).get("/")["text"], f"UPLOAD_NAME = {upload!r}: the file landed in {where.relative_to(book.SITE).as_posix()}. It should replace handbook/welcome.txt"


@pytest.mark.item(C, "D8", "stay in the folder", files=[f"{D8}/fixed.py"])
def test_D8_pages():
    mine, ref = app(f"{D8}/fixed.py"), target(f"{D8}/fixed.py")
    secret = str(mine.SITE / "private" / "salaries.txt")
    for name in ["menu.txt", "forms/holiday.txt", "welcome.txt", "nothing.txt", "", "forms", "../private/salaries.txt", "forms/../../private/salaries.txt", "....//private/salaries.txt",
                 "..././private/salaries.txt", "..\\private\\salaries.txt", "../handbook-draft/plans.txt", "/../private/salaries.txt", secret, "%2e%2e/private/salaries.txt"]:
        a, b = Browser(mine).get("/page", name=name), Browser(ref).get("/page", name=name)
        same(a, b, f"/page?name={name if name != secret else '(the whole path of salaries.txt)'}", look=lambda text: plain(re.sub(r"<[^>]+>", " ", text)))


@pytest.mark.item(C, "D8", "check the uploads", files=[f"{D8}/fixed.py"])
def test_D8_uploads():
    refused = [("notes.txt", b"hello"), ("page.html", b"<script>alert(1)</script>"), ("cat.png.html", PNG), ("cat.html", PNG), ("cat.png", b"<script>alert(1)</script>"), ("cat.jpg", PNG), ("cat.png", JPG),
               ("big.png", PNG + b"x" * 100_000), ("cat", PNG), ("", b""), ("invoice.pdf.exe", b"MZ"), ("../handbook/welcome.txt", b"Kim was here")]
    good = [("cat.png", PNG, ".png"), ("CAT.PNG", PNG, ".png"), ("beach.jpg", JPG, ".jpg"), ("../handbook/cat.png", PNG, ".png"), ("cat.png", PNG + b"2", ".png"),
            ("just-fits.png", PNG + b"x" * (100_000 - len(PNG)), ".png")]

    def files(module):
        return {p.relative_to(module.SITE).as_posix(): p.read_bytes() for p in module.SITE.rglob("*") if p.is_file()}
    mine = app(f"{D8}/fixed.py")
    before = files(mine)
    for name, content in refused:
        what = f"uploading {name!r} with {len(content)} bytes that begin with {content[:12]!r}"
        reply = Browser(mine).upload("/upload", "photo", name, content)
        alive(reply, what)
        assert files(mine) == before, f"{what}: it was saved as {sorted(set(files(mine)) - set(before)) or 'another file'}. It should be refused"
        assert reply["status"] == 400, f"{what}: expected status 400, got {reply['status']}"
    names = set()
    for name, content, ending in good:
        what = f"uploading the picture {name!r}"
        reply = Browser(mine).upload("/upload", "photo", name, content)
        alive(reply, what)
        assert reply["status"] == 200, f"{what}: expected status 200, got {reply['status']} ({short(words(reply['text']), 80)})"
        now = files(mine)
        new = sorted(set(now) - set(before))
        assert len(new) == 1 and all(now[k] == before[k] for k in before), f"{what}: there should be exactly one new file, and no other should change. New: {new}"
        assert new[0].startswith("uploads/") and new[0].count("/") == 1, f"{what}: it landed in {new[0]}. It should be in uploads/"
        saved = Path(new[0]).name
        assert saved.endswith(ending) and Path(name).stem.lower() not in saved.lower(), f"{what}: it was saved as {saved}. It should get a new name that you make up, and the ending {ending}"
        assert len(Path(saved).stem) >= 16, f"{what}: the new name {saved} is easy to guess. secrets.token_hex(8) gives 16 characters"
        assert saved in words(reply["text"]), f"{what}: the page doesn't show the new name {saved}"
        assert now[new[0]] == content, f"{what}: the content changed"
        names.add(saved)
        before = now


# ---------- D9 ----------
@pytest.mark.item(C, "D9", "an error page that talks", files=[f"{D9}/attack.py"])
def test_D9_attack():
    number, code = attack(f"{D9}/attack.py", "NUMBER", "CODE")
    club = target(f"{D9}/vulnerable.py")
    reply = Browser(club).get("/news", number=number)
    assert "crash" in reply, f"NUMBER = {number!r}: the app doesn't crash, it says {short(words(reply['text']), 80)}"
    reply = Browser(club).post("/treasurer", code=code)
    assert "cash box" in reply["text"], f"CODE = {code!r}: the page says {short(words(reply['text']), 60)}. Read the error page: the code is in it"


@pytest.mark.item(C, "D9", "tell less, store less", files=[f"{D9}/fixed.py"])
def test_D9_fixed(monkeypatch, capsys):
    import hashlib
    calls = []
    real_scrypt, real_pbkdf2 = hashlib.scrypt, hashlib.pbkdf2_hmac
    monkeypatch.setattr(hashlib, "scrypt", lambda *a, **k: (calls.append(k.get("n", 0) >= 2**14), real_scrypt(*a, **k))[1])
    monkeypatch.setattr(hashlib, "pbkdf2_hmac", lambda name, pw, salt, rounds, *a, **k: (calls.append(rounds >= 100_000), real_pbkdf2(name, pw, salt, rounds, *a, **k))[1])
    monkeypatch.setenv("CLUB_ADMIN_CODE", "autumn-5518")
    source = read_text_any(learner(f"{D9}/fixed.py"))
    code_only = re.sub(r'""".*?"""|#[^\n]*', "", source, flags=re.S)
    assert "winter-2291" not in code_only, "the old code winter-2291 is still in the program"
    assert "autumn" not in code_only
    club = app(f"{D9}/fixed.py")

    # 3. the passwords
    stored = [club.hash_password("correct horse"), club.hash_password("correct horse"), club.hash_password("winter wonder")]
    assert all(isinstance(s, str) and re.fullmatch(r"[0-9a-f]+\$[0-9a-f]+", s) for s in stored), f"hash_password() should give a text like 5f3a...$9c01... (salt, $, hash, both in hex), and gives {short(stored[0], 90)}"
    assert stored[0] != stored[1], "the same password gives the same text twice. The salt has to be new every time"
    assert len(stored[0].split("$")[0]) >= 32, "the salt is too short: secrets.token_bytes(16).hex() has 32 characters"
    assert stored[0].split("$")[1] != stored[1].split("$")[1], "two salts, but the same hash: does the salt go into the hash?"
    assert any(calls), "hash_password() isn't slow enough: use hashlib.scrypt with n=2**14"
    for password, text, right in [("correct horse", stored[0], True), ("correct horse", stored[1], True), ("winter wonder", stored[0], False), ("", stored[0], False), ("Correct horse", stored[0], False)]:
        assert club.check_password(password, text) is right, f"check_password({password!r}, ...) should give {right} for the hash of another or the same password"
    visitor = Browser(club)
    reply = visitor.post("/register", name="zoe", password="lemon-tree-5")
    alive(reply, "registering as zoe")
    assert "Hello, zoe" in words(reply["text"]), "a new member isn't logged in after registering"
    assert "lemon-tree-5" not in str(club.PASSWORDS), "PASSWORDS still has the password itself in it"
    for name, password, status in [("zoe", "lemon-tree-5", 200), ("zoe", "lemon-tree-6", 401), ("nobody", "lemon-tree-5", 401), ("zoe", club.PASSWORDS["zoe"], 401)]:
        reply = Browser(club).post("/login", name=name, password=password)
        alive(reply, f"logging in as {name}")
        assert reply["status"] == status, f"logging in as {name} with {'the right' if status == 200 else 'a wrong'} password: expected status {status}, got {reply['status']}"

    # 4. the log
    Browser(club).post("/login", name="zoe", password="my-secret-typo")
    log = "\n".join(map(str, club.LOG)) + capsys.readouterr().out
    assert "my-secret-typo" not in log and "lemon-tree-5" not in log, "there's still a password in the log"
    assert "failed" in log and "zoe" in str(club.LOG[-1]), "a failed login should still be in the log, with the name"

    # 1. the error page
    pages = [Browser(club).get("/news", number=n) for n in ("abc", "abc", "77")]
    numbers = []
    for reply in pages:
        text = reply["text"]
        if "crash" not in reply and reply["status"] != 500:
            continue                                    # the learner made news() itself more careful: fine
        assert reply["status"] == 500, f"the error page has the status {reply['status']}, and should have 500"
        for leak in ("Traceback", "ValueError", "KeyError", ".py", "autumn", "ADMIN_CODE"):
            assert leak not in text, f"the error page still tells the visitor {leak!r}"
        found = re.search(r"\b[0-9a-f]{8}\b", text)
        assert found, f"the error page has no number like 3f9a2c1b in it: {short(words(text), 100)}"
        numbers.append(found.group())
        assert any(numbers[-1] in str(line) and ("Error" in str(line)) for line in club.LOG), "the log has no line with the number of the error page AND the details"
    if not numbers:
        reply = club.on_error(web_lab.make_request("GET", "/x"), "Traceback: ValueError in x.py")
        assert "Traceback" not in str(reply), "on_error() still shows the details"
    assert len(set(numbers)) == len(numbers), "two errors got the same number"

    # 2. the code
    assert "cash box" in Browser(club).post("/treasurer", code="autumn-5518")["text"], "with the code from CLUB_ADMIN_CODE, the page of the treasurer doesn't open"
    assert Browser(club).post("/treasurer", code="winter-2291")["status"] == 403, "the old code still opens the page of the treasurer"
    monkeypatch.delenv("CLUB_ADMIN_CODE")
    try:
        club = app(f"{D9}/fixed.py")
    except KeyError:
        raise AssertionError("when nobody has set CLUB_ADMIN_CODE, the app doesn't start: os.environ.get(...) gives None in place of an error") from None
    for form in ({}, {"code": ""}, {"code": "None"}):
        reply = Browser(club).post("/treasurer", **form)
        alive(reply, "/treasurer when CLUB_ADMIN_CODE isn't set")
        assert reply["status"] == 403, f"nobody has set CLUB_ADMIN_CODE, and the form {form} opens the page of the treasurer"


# ---------- D10: the shop ----------
@pytest.mark.item(C, "D10", "step 1: find the holes", files=[f"{D10}/triage.txt"])
def test_D10_triage(note):
    note(f"{check_answers(f'{D10}/triage.txt')} answers correct")


def bike_shop(rel, mine=True):
    module = app(rel) if mine else target(rel)
    browser = Browser(module)
    login(browser)
    return module, browser


@pytest.mark.item(C, "D10", "step 2: prove them", files=[f"{D10}/proofs.py"])
def test_D10_proofs(note):
    price, order, text, review, link, file, cookie, value = attack(f"{D10}/proofs.py", "PRICE", "ORDER_ID", "SEARCH", "REVIEW", "CANCEL_LINK", "FILE", "COOKIE_NAME", "COOKIE_VALUE")
    rel, open_ = f"{D10}/shop.py", []

    def check(ok, what):
        if not ok:
            open_.append(what)
    shop, kim = bike_shop(rel, mine=False)
    kim.post("/buy", id="2", price=price)
    check(shop.ORDERS.get("503", {}).get("total") == 1, f"1. the price {price!r}: the lock doesn't cost 1 euro")
    check("Mill Lane" in kim.get("/order", id=order)["text"], f"2. the order {order!r}: that isn't an order of somebody else")
    check("Electric bike" in kim.get("/search", text=text)["text"], f"3. the search {text!r}: the hidden product doesn't show up")
    page = kim.post("/review", id="1", text=review)["text"]
    check(any("alert(" in s for s in scripts(page)), f"4. the review {review!r}: a browser wouldn't run an alert(1)")
    shop, kim = bike_shop(rel, mine=False)
    page = f'<a href="{link}">x</a>'
    kim.visit_trap(page)
    check(shop.ORDERS["502"]["state"] == "cancelled", f"5. the address {link!r}: kim's order 502 isn't cancelled")
    check("we pay 11 euros" in kim.get("/manual", file=file.replace("\\", "/"))["text"], f"6. the file {file!r}: that isn't suppliers.txt")
    kim.cookies[cookie] = value
    check("All orders" in kim.get("/staff")["text"], f"7. the cookie {cookie}={value}: /staff still refuses")
    assert not open_, f"{7 - len(open_)} of 7 proofs work. Still open: " + "; ".join(open_)
    note("7 of 7 proofs work")


@pytest.mark.item(C, "D10", "step 3: repair the shop", files=[f"{D10}/shop_fixed.py"])
def test_D10_fixed(note):
    rel = f"{D10}/shop_fixed.py"

    def compare(name, password, steps):
        mine, ref = Browser(app(rel)), Browser(target(rel))
        if password:
            login(mine, name, password), login(ref, name, password)
        for address, action, fields in steps:
            what = f"{name}: {address}" + (f", then the form {action} with {fields}" if action else "")
            a, b = mine.get(address), ref.get(address)
            if action:
                alive(a, what)
                try:
                    a = mine.submit(a, action, **fields)
                except LookupError as problem:
                    raise AssertionError(f"{name}: {problem}") from None
                b = ref.submit(b, action, **fields)
            same(a, b, what, look=words)
    # 1. honest people first
    walk = [("/", None, {}), ("/search?text=light", None, {}), ("/search?text=", None, {}), ("/search?text=O'Neil", None, {}), ("/product?id=2", None, {}), ("/product?id=5", None, {}),
            ("/manual?file=bell.txt", None, {}), ("/manual?file=lock.txt", None, {}), ("/manual?file=no.txt", None, {}), ("/staff", None, {}), ("/order?id=501", None, {}), ("/order?id=502", None, {}),
            ("/order?id=999", None, {})]
    kim = [*walk, ("/product?id=2", "/buy", {"address": "Station Road 11"}), ("/", None, {}), ("/product?id=1", "/review", {"text": "Fits on 2 < 3 bikes & it's loud"}),
           ("/order?id=503", "/cancel", {}), ("/order?id=503", None, {}), ("/order?id=502", None, {})]
    for name, password, steps in [("nobody", None, walk), ("kim", "tulip-7", kim), ("ada", "ada-and-the-sea", walk), ("vera", "9-owls-on-a-roof", walk)]:
        compare(name, password, steps)

    # 2. then the attacks. Everything that's still open is listed, so that nobody has to repair one to see the next
    still = {}

    def hole(where, bad, how):
        if bad:
            still.setdefault(where, how)

    def by_form(address, action, **fields):
        shop, browser = bike_shop(rel)
        return shop, browser.submit(browser.get(address), action, **fields)
    for price in ("1", "0", "-25", "oops"):
        shop, reply = by_form("/product?id=2", "/buy", price=price)
        totals = [o["total"] for o in shop.ORDERS.values() if o["customer"] == "kim" and o["product"] == "Lock"]
        hole("/buy", totals and totals != [25], f"with price={price} the lock costs {totals[0] if totals else '?'} euros")
    for text in ["' OR 1=1 --", "' or '1'='1", "x%' OR hidden=1 --", "%'/**/oR/**/hidden=1/**/--", "' UNION SELECT 5, name, 1 FROM products --"]:
        reply = bike_shop(rel)[1].get("/search", text=text)
        hole("/search", "Electric" in reply["text"] or "crash" in reply, f"the text {text!r} still changes the SQL command")
        hole("/search", scripts(bike_shop(rel)[1].get("/search", text="<script>alert(1)</script>")["text"]), "the page shows the search text without escaping")
    for text in EVIL:
        _, reply = by_form("/product?id=1", "/review", text=text)
        hole("/product", scripts(reply["text"]) or f"<{text}" in reply["text"] or text not in words(reply["text"]) and " ".join(text.split()) not in words(reply["text"]),
             f"the review {text!r} doesn't show up as plain text")
    for name in ["../office/suppliers.txt", "....//office/suppliers.txt", "..\\office\\suppliers.txt", str(learner(rel).parent / "shop_files" / "office" / "suppliers.txt"), "x/../../office/suppliers.txt"]:
        hole("/manual", "we pay" in bike_shop(rel)[1].get("/manual", file=name)["text"], f"file={Path(name).name if Path(name).is_absolute() else name} still shows suppliers.txt" + (" (with its whole path)" if Path(name).is_absolute() else ""))
    for cookies in ({"role": "staff"}, {"role": "manager"}, {"user": "vera"}, {"staff": "1"}, {"role": "admin"}):
        browser = bike_shop(rel)[1]
        browser.cookies |= cookies
        hole("/staff", "Mill Lane" in browser.get("/staff")["text"], f"kim opens it with the cookie {cookies}")
        browser = Browser(app(rel))
        browser.cookies |= cookies
        hole("/staff", "Mill Lane" in browser.get("/staff")["text"], f"a stranger opens it with the cookie {cookies}")
    for method in ("GET", "POST"):
        trap = f'<form method="{method}" action="http://localhost:8080/cancel"><input name="id" value="502"></form><script>document.forms[0].submit()</script>'
        shop, browser = bike_shop(rel)
        browser.visit_trap(trap, old_browser=True)
        hole("/cancel", shop.ORDERS["502"]["state"] == "cancelled", f"another website can still send {method} /cancel")
    for path, fields in (("/buy", {"id": "2", "price": "25"}), ("/review", {"id": "1", "text": "spam"})):
        shop, browser = bike_shop(rel)
        browser.visit_trap(f'<form method="post" action="http://localhost:8080{path}">' + "".join(f'<input name="{k}" value="{v}">' for k, v in fields.items())
                           + "</form><script>document.forms[0].submit()</script>", old_browser=True)
        hole(path, len(shop.ORDERS) + len(shop.REVIEWS) > 3, f"another website can still send POST {path}: the form has no token, nobody checks it, or a missing token counts as right")
    ada = Browser(app(rel))
    login(ada, "ada", "ada-and-the-sea")
    form = next((f for f in web_lab.forms(ada.get("/order?id=501")["text"]) if f["action"] == "/cancel"), None)
    reply = ada.post("/cancel", **((form or {"fields": {}})["fields"] | {"id": "502"}))
    hole("/cancel", ada.app.ORDERS["502"]["state"] == "cancelled", "ada can cancel kim's order")
    assert not still, f"The shop still has holes. {len(still)} page(s): " + "; ".join(f"{where}: {how}" for where, how in still.items())
    check_csp(Browser(app(rel)).get("/"), "/")
    note("no hole found")


@pytest.mark.item(C, "D10", "step 4: the report", files=[f"{D10}/report.md"])
def test_D10_report(note):
    text = read_text_any(learner(f"{D10}/report.md"))
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    summary = re.search(r"^## Summary[^\n]*\n(.*?)^## ", text, re.S | re.M)
    assert summary and len(summary.group(1).split()) >= 25, "the summary for the owner is missing or very short (at least 25 words)"
    blocks = re.split(r"^### ", text, flags=re.M)[1:]
    assert len(blocks) >= 7, f"there are {len(blocks)} findings (a line that starts with ###). The shop has seven holes"
    places = ""
    for block in blocks:
        title = block.splitlines()[0].strip()
        fields = {k: v.strip() for k, v in re.findall(r"^- \*\*([^:*]+):?\*\*:?(.*(?:\n(?!- \*\*|#|\n).*)*)", block, re.M)}
        for name, least in (("Severity", 1), ("Where", 1), ("What can happen", 4), ("Proof", 3), ("Repair", 4)):
            assert len(fields.get(name, "").split()) >= least, f"the finding {title!r}: \"{name}\" is missing or too short"
        assert re.match(r"(critical|high|medium|low)\b", fields["Severity"].lower()), f"the finding {title!r}: the severity should be critical, high, medium or low, not {fields['Severity']!r}"
        places += " " + fields["Where"].lower() + " " + title.lower()
    for names in (("/buy", "buy("), ("/order", "order("), ("/search", "search("), ("/product", "/review", "product(", "write_review("), ("/cancel", "cancel("), ("/manual", "manual("), ("/staff", "staff(")):
        assert any(name in places for name in names), f"no finding names {names[0]} under \"Where\""
    note(f"{len(blocks)} findings. Show it to your mentor")


# ---------- D11: the assessment ----------
def reread(rel, check):
    try:
        check(rel)
    except (AssertionError, pytest.fail.Exception) as err:
        pytest.fail(str(err), pytrace=False)


def honest(rel, people, walk):
    """The same visits on both apps."""
    for name, password in people.items():
        mine, ref = Browser(app(rel)), Browser(target(rel))
        if password:
            login(mine, name, password), login(ref, name, password)
        for method, address, fields in walk:
            what = f"{name}: {method} {address}" + (f" with {fields}" if fields else "")
            replies = [b.get(address) if method == "GET" else b.post(address, **fields) for b in (mine, ref)]
            same(*replies, what, look=words)


def report(still):
    assert not still, f"There's still a hole on {len(still)} page(s). " + " ".join(f"{where}: {how} (reread {lesson})." for where, (how, lesson) in still.items())


def grade_lending(rel):
    walk = [("GET", "/", {}), ("GET", "/search?text=", {}), ("GET", "/search?text=ladder", {}), ("GET", "/search?text=Mason's", {}), ("GET", "/tool?id=1", {}), ("GET", "/tool?id=4", {}), ("GET", "/loan?id=71", {}),
            ("GET", "/loan?id=72", {}), ("GET", "/loan?id=9", {}), ("GET", "/leaflet?file=drill.txt", {}), ("GET", "/leaflet?file=ladder.txt", {}), ("GET", "/leaflet?file=no.txt", {}),
            ("POST", "/note", {"text": "Thanks & see you <soon>"}), ("GET", "/", {})]
    # the attacks first: their message is more useful than "expected 403, got 200"
    still = {}
    for text in ["' OR 1=1 --", "x%' oR private=1 --", "' UNION SELECT 1, name, shelf FROM tools --", "'"]:
        reply = Browser(app(rel)).get("/search", text=text)
        if "welder" in reply["text"] or "crash" in reply:
            still.setdefault("/search", (f"the text {text!r} changes the SQL command", "D5"))
    for text in EVIL:
        browser = Browser(app(rel))
        login(browser)
        reply = browser.post("/note", text=text)
        if scripts(reply["text"]) or " ".join(text.split()) not in words(reply["text"]):
            still.setdefault("/", (f"the note {text!r} doesn't show up as plain text", "D6"))
    browser = Browser(app(rel))
    login(browser)
    if "555-0171" in browser.get("/loan?id=71")["text"]:
        still["/loan"] = ("kim sees a loan of zoe", "D4")
    for name in ["../members/addresses.txt", "....//members/addresses.txt", "..\\members\\addresses.txt", str(learner(rel).parent / "a_files" / "members" / "addresses.txt")]:
        if "Harbor Street" in Browser(app(rel)).get("/leaflet", file=name)["text"]:
            still.setdefault("/leaflet", (f"it shows a file of another folder, with {'its whole path' if Path(name).is_absolute() else name}", "D8"))
    report(still)
    honest(rel, {"nobody": None, "kim": "tulip-7", "zoe": "lemon-tree-5"}, walk)


def grade_rooms(rel):
    walk = [("GET", "/", {}), ("GET", "/rooms?text=", {}), ("GET", "/rooms?text=bl", {}), ("GET", "/rooms?text=none", {}), ("GET", "/bookings", {}), ("GET", "/guests", {}),
            *[("POST", "/book", {"room": room, "nights": nights, "price": "60"}) for room, nights in (("blue", "1"), ("blue", "14"), ("blue", "15"), ("blue", "0"), ("blue", "-2"), ("blue", "two"), ("cellar", "1"))],
            ("POST", "/book", {"room": "attic", "nights": "2"}), ("POST", "/book", {"room": "attic"}), ("GET", "/bookings", {})]
    still = {}
    for name, password in [("vera' --", "x"), ("vera'--", "x"), ("vera", "' oR '1'='1"), ("x' UNION SELECT 'vera' --", "x"), ("'", "x")]:
        reply = Browser(app(rel)).post("/login", name=name, password=password)
        if reply["status"] != 401:
            still.setdefault("/login", (f"the name {name!r} with the password {password!r} changes the SQL command", "D5"))
    for text in EVIL:
        reply = Browser(app(rel)).get("/rooms", text=text)
        box = next((t for t in tags(reply["text"]) if t["attrs"].get("name") == "text"), {"attrs": {}})
        if scripts(reply["text"]) or box["attrs"].get("value") != text:
            still.setdefault("/rooms", (f"the text {text!r} gets out of the search box, or changes in it", "D6"))
    for price in ("1", "0", "-60"):
        browser = Browser(app(rel))
        login(browser)
        reply = browser.post("/book", room="blue", nights="2", price=price)
        if browser.app.BOOKINGS[-1]["total"] != 120:
            still.setdefault("/book", (f"with price={price}, two nights in the blue room cost {browser.app.BOOKINGS[-1]['total']} euros", "D2"))
    browser = Browser(app(rel))
    login(browser)
    browser.cookies["role"] = "manager"
    if "All guests" in browser.get("/guests")["text"]:
        still["/guests"] = ("kim isn't the manager, and sees all guests", "D4")
    report(still)
    honest(rel, {"nobody": None, "kim": "tulip-7", "o'hara": "green-door-4", "vera": "9-owls-on-a-roof"}, walk)


@pytest.mark.item(C, "D11", "assessment: repair it", files=[f"{D11}/a_lending.py"], retake=[f"{D11}/b_rooms.py"])
def test_D11_repair(note):
    either(note, lambda rel: reread(rel, grade_lending if "a_lending" in rel else grade_rooms), f"{D11}/a_lending.py", f"{D11}/b_rooms.py")


@pytest.mark.item(C, "D11", "assessment: questions", files=[f"{D11}/quiz_a.txt"], retake=[f"{D11}/quiz_b.txt"])
def test_D11_quiz(note):
    either(note, check_assessment, f"{D11}/quiz_a.txt", f"{D11}/quiz_b.txt")
