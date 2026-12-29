"""trackD's workbench: courses/trackD-webSecurity/web_lab.py. The server, the tiny browser, the demos, and that the targets really have their holes."""
import http.client
import subprocess
import sys
import threading
from contextlib import contextmanager
from pathlib import Path

import pytest

TRACK = Path(__file__).resolve().parents[1] / "courses" / "trackD-webSecurity"
sys.path.insert(0, str(TRACK))
import web_lab  # noqa: E402
from web_lab import Browser, load, scripts  # noqa: E402


def app(path):
    return load(TRACK / path)


@contextmanager
def running(module, show=False):
    server = web_lab.make_server(module, port=0, show=show)     # port 0: any free one
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        yield server.server_address
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def ask(address, method, path, body=None, headers=None):
    connection = http.client.HTTPConnection(*address, timeout=10)
    connection.request(method, path, body, headers or {})
    reply = connection.getresponse()
    text = reply.read().decode("utf-8")
    connection.close()
    return reply, text


# ---------- the server ----------
def test_only_on_this_computer():
    assert web_lab.HOST == "127.0.0.1"
    with running(app("D1_first_app/demo.py")) as address:
        assert address[0] == "127.0.0.1"


def test_get_and_errors():
    with running(app("D1_first_app/demo.py")) as address:
        reply, text = ask(address, "GET", "/notice?about=soup")
        assert reply.status == 200 and "tomato soup" in text and reply.headers["Content-Type"].startswith("text/html")
        assert ask(address, "GET", "/notice?about=cake")[0].status == 404
        assert ask(address, "GET", "/nothing")[0].status == 404


def test_forms_cookies_and_uploads(capsys):
    form = {"Content-Type": "application/x-www-form-urlencoded"}
    with running(app("D3_sessions/vulnerable.py"), show=True) as address:
        reply, _ = ask(address, "POST", "/login", "name=kim&password=tulip-7", form)
        assert reply.status == 303 and reply.headers["Set-Cookie"] == "session=1003" and reply.headers["Location"] == "/"
        assert "Hello, kim" in ask(address, "GET", "/", headers={"Cookie": "color=blue; session=1003"})[1]
    out = capsys.readouterr().out
    assert "> POST /login" in out and "< Set-Cookie: session=1003" in out and "> Cookie: color=blue; session=1003" in out
    book = app("D8_files/vulnerable.py")
    body = ('--xyz\r\nContent-Disposition: form-data; name="photo"; filename="cat.png"\r\nContent-Type: image/png\r\n\r\n'
            'four\r\n--xyz--\r\n')
    with running(book) as address:
        reply, _ = ask(address, "POST", "/upload", body, {"Content-Type": "multipart/form-data; boundary=xyz"})
        assert reply.status == 200 and (book.UPLOADS / "cat.png").read_bytes() == b"four"


def test_a_crash_doesnt_stop_the_server():
    with running(app("D2_forms/vulnerable.py")) as address:
        assert ask(address, "POST", "/order", "kind=adult&number=two&price=1", {"Content-Type": "application/x-www-form-urlencoded"})[0].status == 500
        assert ask(address, "GET", "/")[0].status == 200


# ---------- the tiny browser ----------
def test_browser_keeps_and_forgets_cookies():
    browser = Browser(app("D3_sessions/vulnerable.py"))
    assert "Hello, kim" in browser.post("/login", name="kim", password="tulip-7")["text"]
    assert browser.cookies == {"session": "1003"}
    browser.post("/logout")
    assert browser.cookies == {}


@pytest.mark.parametrize("flags, picture, link, form", [
    ("SameSite=None; Secure", True, True, True), ("SameSite=Lax", False, True, False), ("SameSite=Strict", False, False, False), ("HttpOnly", False, True, False)])
def test_same_site_like_a_real_browser(flags, picture, link, form):
    module = app("D7_csrf/vulnerable.py")
    module.login = lambda request: web_lab.log_in("kim", cookie="bank", flags=flags)
    module.ROUTES["POST /login"] = module.login
    browser = Browser(module)
    browser.post("/login")
    base = "http://localhost:8080"
    trap = (f'<img src="{base}/a"><a href="{base}/b">x</a><a href="https://www.example.com/">y</a>'
            f'<form method="post" action="{base}/transfer"></form><script>document.forms[0].submit()</script>')
    replies = browser.visit_trap(trap)
    assert [bool(r["sent_cookies"]) for r in replies] == [picture, link, form]      # and example.com was never asked
    assert all(r["sent_cookies"] for r in browser.visit_trap(trap, old_browser=True))


def test_sessions_belong_to_one_visitor():
    module = app("D10_shop/shop.py")
    kim, ada = Browser(module), Browser(module)
    kim.post("/login", name="kim", password="tulip-7")
    assert "Hello, kim" in kim.get("/")["text"] and "Hello" not in ada.get("/")["text"]


@pytest.mark.parametrize("page, runs", [
    ("<script>alert(1)</script>", True), ('<img src=x onerror="alert(1)">', True), ('<a href="javascript:alert(1)">x</a>', True), ('<a href=" JaVaScRiPt:alert(1)">x</a>', True),
    ("&lt;script&gt;alert(1)&lt;/script&gt;", False), ('<input value="alert(1)">', False), ("<p>alert(1)</p>", False)])
def test_what_counts_as_a_script(page, runs):
    assert bool(scripts(page)) is runs


# ---------- the command line ----------
def lab(*args, cwd=TRACK):
    return subprocess.run([sys.executable, str(TRACK / "web_lab.py"), *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=60)


def test_command_line(tmp_path):
    assert "py web_lab.py D1 demo" in lab().stdout
    assert "no lesson" in lab("D77", "demo").stdout
    assert "vulnerable" in lab("D3", "nothing").stdout
    done = lab("D3", "attack", cwd=tmp_path)            # from any folder
    assert done.returncode == 0 and "FILLMEIN" in done.stdout and "Hello, kim" in done.stdout, done.stderr
    assert "isn't a web app" in lab("D9", "demo").stdout


# ---------- the demos do what the pages promise ----------
def test_demo_D1():
    browser = Browser(app("D1_first_app/demo.py"))
    assert "tomato soup" in browser.get("/notice?about=soup")["text"]
    assert browser.get("/notice?about=cake")["status"] == 404


def test_demo_D2():
    browser = Browser(app("D2_forms/demo.py"))
    assert "roof, 3 days: 12 euros" in browser.post("/book", place="roof", days="3")["text"]
    assert "cellar, 90 days: 810 euros" in browser.post("/book", place="cellar", days="90")["text"]


def test_demo_D3():
    module = app("D3_sessions/demo.py")
    one, two = Browser(module), Browser(module)
    one.get("/")
    assert "Your visit number 2. I know 1 visitor(s)." in one.get("/")["text"]
    assert "Your visit number 1. I know 2 visitor(s)." in two.get("/")["text"]


def test_demo_D4():
    browser = Browser(app("D4_access/demo.py"))
    assert browser.get("/loan?id=12")["status"] == 401
    browser.post("/login")
    assert "How to change your job" in browser.get("/loan?id=13")["text"]
    assert browser.get("/loan2?id=13")["status"] == 403 and browser.get("/loan2?id=12")["status"] == 200


def test_demo_D5():
    browser = Browser(app("D5_sql_injection/demo.py"))
    evil = "x' OR secret = 1 --"
    assert "555-0100" in browser.get("/glued", team=evil)["text"]
    assert "555-0100" not in browser.get("/safe", team=evil)["text"] and "4711" in browser.get("/safe", team="sales")["text"]


def test_demo_D6():
    page = Browser(app("D6_scripts/demo.py")).post("/sign", message="<b>Hello</b>")["text"]
    assert "<p><b>Hello</b></p>" in page and "<p>&lt;b&gt;Hello&lt;/b&gt;</p>" in page


def test_demo_D7():
    module = app("D7_csrf/demo.py")
    browser = Browser(module)
    browser.post("/login")
    [reply] = browser.visit_trap((TRACK / "D7_csrf/demo_trap.html").read_text(encoding="utf-8"))
    assert reply["sent_cookies"] == ["lamp"] and module.LAMP["state"] == "on"


def test_demo_D8():
    browser = Browser(app("D8_files/demo.py"))
    secret = "7302"
    assert secret in browser.get("/glued", name="../office/alarm.txt")["text"]
    assert browser.get("/safe", name="../office/alarm.txt")["status"] == 404 and browser.get("/safe", name="concert.txt")["status"] == 200


def test_demo_D9():
    done = subprocess.run([sys.executable, str(TRACK / "D9_secrets_and_errors/demo.py")], capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert done.returncode == 0 and "give the same hash: True" in done.stdout and "times slower" in done.stdout


# ---------- the assessment ships with its holes ----------
def test_holes_of_the_assessment():
    a, b = Browser(app("D11_assessment/a_lending.py")), Browser(app("D11_assessment/b_rooms.py"))
    for browser in (a, b):
        browser.post("/login", name="kim", password="tulip-7")
    evil = "<script>alert(1)</script>"
    assert "welder" in a.get("/search", text="' OR 1=1 --")["text"]
    assert scripts(a.post("/note", text=evil)["text"])
    assert "555-0171" in a.get("/loan?id=71")["text"]
    assert "Harbor Street" in a.get("/leaflet", file="../members/addresses.txt")["text"]
    assert Browser(b.app).post("/login", name="vera' --", password="x")["status"] == 200
    assert scripts(b.get("/rooms", text='">' + evil)["text"])
    assert "blue, 2 nights, 2 euros" in b.post("/book", room="blue", nights="2", price="1")["text"]
    assert "All guests" in b.get("/guests")["text"]


def test_apps_are_ascii_and_offline():
    """What the apps print also works in an old Windows terminal, and nothing in the track opens an address of its own."""
    for path in TRACK.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert text.isascii(), path
        assert not any(word in text for word in ("import socket", "urlopen", "http.client", "import requests")), path
