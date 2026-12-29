"""The workbench of trackD: a tiny web server for your own practice apps, and a tiny browser to try attacks on them.

Run it in this folder (courses/trackD-webSecurity):

    py web_lab.py D1 demo             start D1's demo.py. Then open http://localhost:8080 in your browser. Ctrl+C stops it
    py web_lab.py D1 demo --show      the same, and show the text of every request and answer
    py web_lab.py D3 attack           try your attack.py on that lesson's vulnerable.py (no browser needed)
    py web_lab.py D3 attack fixed     the same attack, on your fixed.py

The server only listens on your own computer (127.0.0.1), and the attacks can only reach a practice app in this folder: there is
no way to give them the address of a website. Every start begins with fresh data, so you can't break anything.

You don't have to read this file to do the lessons. If you're curious: the first half is what the apps use, and the names are the
same as in the lessons. The second half (the server, the tiny browser) is more advanced.
"""
import atexit
import html
import importlib.util
import secrets
import shutil
import sqlite3
import sys
import tempfile
import threading
import traceback
from email import message_from_bytes
from html.parser import HTMLParser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from types import ModuleType
from typing import NotRequired, TypedDict
from urllib.parse import parse_qsl, quote, unquote, urlencode, urljoin, urlsplit

HOST = "127.0.0.1"          # this computer only. Never change it to 0.0.0.0: these apps have holes on purpose
PORT = 8080
MAX_BODY = 5_000_000        # bytes that the server reads of one request
TRACK = Path(__file__).resolve().parent

if __name__ == "__main__":  # when you start this file, an app that says "import web_lab" must get the same module, not a second copy
    sys.modules["web_lab"] = sys.modules["__main__"]


# ------------------------------------------------------------------ what your functions get, and what they give back
# Each class here describes a dictionary: which names it has, and what kind of value belongs to each. dict[str, str] means: texts, found by a text.

class File(TypedDict):
    """A file that a visitor sent."""
    name: str                       # what the visitor's browser says
    content: bytes


class Request(TypedDict):
    """What every page function gets. All values from the visitor are texts, also when they look like numbers, and any of them can be missing."""
    method: str                     # "GET" or "POST"
    path: str                       # "/room"
    query: dict[str, str]           # what stands behind the ? in the address
    form: dict[str, str]            # the fields of a form with method="post"
    files: dict[str, File]
    cookies: dict[str, str]
    headers: dict[str, str]
    session: dict[str, str]         # what log_in() keeps about this visitor, on the server. Empty if nobody is logged in


class Answer(TypedDict):
    """A complete answer. You don't write it by hand: answer(), error() and redirect() make one."""
    status: int
    body: str | bytes
    headers: dict[str, str]
    cookies: list[str]
    crash: NotRequired[str]         # only there if the app crashed
    details: NotRequired[str]


def answer(body: str | bytes, status: int = 200, headers: dict[str, str] | None = None, cookies: list[str] | None = None) -> Answer:
    """A complete answer. body is the page. headers is a dictionary, cookies a list of texts like "color=blue; HttpOnly"."""
    return {"status": status, "body": body, "headers": dict(headers or {}), "cookies": list(cookies or [])}


def redirect(to: str, cookies: list[str] | None = None) -> Answer:
    """Tell the browser: go and ask for this page instead."""
    return answer("", 303, {"Location": to}, cookies)


def error(status: int, text: str) -> Answer:
    """A short error page, like error(404, "No such room")."""
    return answer(f"<h1>{status}</h1>\n<p>{html.escape(text, quote=False)}</p>\n", status)


# ------------------------------------------------------------------ logging in (you build this yourself in D3; later lessons use this one)

SESSIONS = {}               # session id -> a dictionary that belongs to that visitor


def log_in(name: str, to: str = "/", cookie: str = "session", flags: str = "HttpOnly; SameSite=Lax") -> Answer:
    """Make a session for this person, give the browser its id in a cookie, and send it to the page `to`."""
    session_id = secrets.token_hex(16)
    SESSIONS[session_id] = {"user": name}
    return redirect(to, cookies=[f"{cookie}={session_id}; {flags}"])


def log_out(request: Request, to: str = "/") -> Answer:
    """Forget the session of this visitor."""
    for value in request["cookies"].values():
        SESSIONS.pop(value, None)
    return redirect(to)


# ------------------------------------------------------------------ data: a database in memory, and a folder that disappears at the end

def open_database(script: str) -> sqlite3.Connection:
    """A new database in memory, filled by a SQL script."""
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.executescript(script)
    return db


def query(db: sqlite3.Connection, sql: str, values: list | tuple = ()) -> list[dict]:
    """Run one SQL command, and give back a list with a dictionary for each row. Every ? in sql is filled with the next one of values."""
    rows = [dict(row) for row in db.execute(sql, values)]
    db.commit()
    return rows


def new_folder() -> Path:
    """An empty folder for this run of the app. It's deleted when the program ends."""
    folder = Path(tempfile.mkdtemp(prefix="web_lab_")).resolve()
    atexit.register(shutil.rmtree, folder, ignore_errors=True)
    return folder


# ------------------------------------------------------------------ from a request to your function, and back

def fields(text: str) -> dict[str, str]:
    """"a=1&b=2" -> {"a": "1", "b": "2"}. When a name is there twice, the first one counts."""
    found = {}
    for name, value in parse_qsl(text, keep_blank_values=True):
        found.setdefault(name, value)
    return found


def make_request(method: str, address: str, form: dict[str, str] | None = None, cookies: dict[str, str] | None = None,
                 headers: dict[str, str] | None = None, files: dict[str, File] | None = None) -> Request:
    """The dictionary that every one of your functions gets."""
    url = urlsplit(address)
    cookies = dict(cookies or {})
    session = next((SESSIONS[value] for value in cookies.values() if value in SESSIONS), {})
    return {"method": method, "path": unquote(url.path), "query": fields(url.query), "form": dict(form or {}), "files": dict(files or {}),
            "cookies": cookies, "headers": dict(headers or {}), "session": session}


def handle(app: ModuleType, request: Request) -> Answer:
    """Find the function for this request in app.ROUTES, call it, and turn what it gives back into a complete answer."""
    method, path = request["method"], request["path"]
    function = app.ROUTES.get(f"{method} {path}")
    if function is None:
        if any(route.endswith(f" {path}") for route in app.ROUTES):
            return error(405, f"This page exists, but not for {method}")
        return error(404, "There's no page here")
    try:
        reply: str | Answer | None = function(request)
        if reply is None:
            raise TypeError(f"{function.__name__}() gave back nothing. Is there a return in every case?")
        return reply if isinstance(reply, dict) else answer(reply)
    except Exception as problem:            # the app crashed: the server has to go on
        details = traceback.format_exc()
        if hasattr(app, "on_error"):
            reply = app.on_error(request, details)
            reply = reply if isinstance(reply, dict) else answer(reply, 500)
        else:
            reply = error(500, "The app crashed. The terminal shows where.")
        return {**reply, "crash": f"{type(problem).__name__}: {problem}", "details": details}


# ------------------------------------------------------------------ a tiny browser. It can't open websites: it only knows one app of this folder

class _Tags(HTMLParser):
    """Collects every tag of a page, with its attributes and (for a script) its text."""

    def __init__(self, page: str) -> None:
        super().__init__()
        self.tags = []
        self.feed(page)
        self.close()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags.append({"tag": tag, "attrs": {k: v or "" for k, v in attrs}, "text": ""})

    def handle_data(self, data: str) -> None:
        if self.tags:
            self.tags[-1]["text"] += data


def tags(page: str) -> list[dict]:
    """[{"tag": "a", "attrs": {"href": "/"}, "text": "Home"}, ...]"""
    return _Tags(page).tags


def scripts(page: str) -> list[str]:
    """Every piece of a page that a browser would run as a program: <script>, attributes like onclick, and javascript: links."""
    found = []
    for tag in tags(page):
        if tag["tag"] == "script":
            found.append(tag["attrs"].get("src") or tag["text"])
        for name, value in tag["attrs"].items():
            if name.startswith("on") or "".join(value.split()).lower().startswith("javascript:"):
                found.append(value)
    return found


def forms(page: str) -> list[dict]:
    """The forms of a page: [{"action": "/buy", "method": "POST", "fields": {"id": "3"}}, ...]. Radio buttons and lists are kept simple."""
    found = []
    for tag in tags(page):
        attrs = tag["attrs"]
        if tag["tag"] == "form":
            found.append({"action": attrs.get("action", ""), "method": attrs.get("method", "get").upper(), "fields": {}})
        elif tag["tag"] in ("input", "textarea", "select", "button") and found and attrs.get("name"):
            found[-1]["fields"].setdefault(attrs["name"], attrs.get("value", ""))
    return found


class Reply(Answer):
    """What the tiny browser shows you: the answer of the app, and a bit more."""
    path: str                                   # where you ended up, after redirects
    text: str                                   # the page
    method: NotRequired[str]                    # these three only come from visit_trap()
    address: NotRequired[str]
    sent_cookies: NotRequired[list[str]]


class Browser:
    """Asks an app for pages, keeps its cookies, and follows redirects.

        browser = Browser(app)
        reply = browser.get("/search", q="mouse")               /search?q=mouse
        reply = browser.post("/login", name="kim", password="tulip")
        reply["status"], reply["text"], reply["headers"], reply["path"]
    """

    def __init__(self, app: ModuleType, print_crashes: bool = False) -> None:
        self.app, self.cookies, self.flags, self._print_crashes = app, {}, {}, print_crashes

    def get(self, address: str, /, **query_part: str) -> Reply:
        if query_part:
            address += ("&" if "?" in address else "?") + urlencode(query_part)
        return self._ask("GET", address)

    def post(self, address: str, /, **form: str) -> Reply:
        return self._ask("POST", address, form={k: str(v) for k, v in form.items()})

    def upload(self, address: str, field: str, name: str, content: str | bytes, /, **form: str) -> Reply:
        """Send a file. name is what the browser says the file is called."""
        content = content.encode("utf-8") if isinstance(content, str) else content
        return self._ask("POST", address, form=form, files={field: {"name": name, "content": content}})

    def submit(self, reply: Reply, action: str, /, **filled: str) -> Reply:
        """Fill in the form with this action on the page `reply`, and send it with everything that is in it, hidden fields too."""
        for form in forms(reply["text"]):
            if urlsplit(urljoin(reply["path"], form["action"])).path == action:
                values = form["fields"] | {k: str(v) for k, v in filled.items()}
                return self.post(form["action"], **values) if form["method"] == "POST" else self.get(form["action"], **values)
        raise LookupError(f"there's no form for {action} on the page {reply['path']}")

    def visit_trap(self, page: str, old_browser: bool = False) -> list[Reply]:
        """Open a page of somebody else (a trap) while you're logged in to the app. Like a real browser, it loads the pictures. Then it
        clicks on every link, and sends the first form if a script does that by itself or if there's a button. Cookies go along only as
        far as SameSite allows. old_browser=True sends all cookies, as browsers did before SameSite. Gives back a list with the app's answers."""
        replies = []
        steps = [("GET", t["attrs"].get("src", ""), {}, "picture") for t in tags(page) if t["tag"] in ("img", "iframe")]
        steps += [("GET", t["attrs"].get("href", ""), {}, "link") for t in tags(page) if t["tag"] == "a"]
        auto = any("submit()" in script for script in scripts(page)) or any(t["tag"] == "button" or t["attrs"].get("type") == "submit" for t in tags(page))
        steps += [(f["method"], f["action"], f["fields"], "form") for f in forms(page)[:1] if auto]
        for method, address, filled, kind in steps:
            url = urlsplit(address)
            if url.hostname not in ("localhost", HOST):
                continue                    # not our app, and this browser can't go anywhere else
            allowed = {}
            for name, value in self.cookies.items():
                same_site = self.flags.get(name, {}).get("samesite", "lax").lower()     # no SameSite: today's browsers take Lax
                if url.hostname == "localhost" and (old_browser or same_site == "none" or (same_site == "lax" and kind != "picture" and method == "GET")):
                    allowed[name] = value
            target = url.path + ("?" + url.query if url.query else "")
            if method == "GET" and filled:
                target = url.path + "?" + urlencode(filled)
            reply = self._ask(method, target, form=filled if method == "POST" else None, cookies=allowed)
            replies.append(reply | {"method": method, "address": target, "sent_cookies": list(allowed)})
        return replies

    def _ask(self, method: str, address: str, form: dict[str, str] | None = None, files: dict[str, File] | None = None,
             cookies: dict[str, str] | None = None) -> Reply:
        address = quote(address, safe="/?&=%+:;,@!$'()*~-._")
        for _ in range(5):
            request = make_request(method, address, form, self.cookies if cookies is None else cookies, {"Host": f"localhost:{PORT}"}, files)
            reply = handle(self.app, request)
            if "crash" in reply and self._print_crashes:
                print(f"(the app crashed: {reply['crash']})")
            for text in reply["cookies"]:
                self._keep(text)
            if reply["status"] in (301, 302, 303) and reply["headers"].get("Location", "").startswith("/"):
                method, address, form, files = "GET", reply["headers"]["Location"], None, None
                continue
            break
        body = reply["body"]
        return {**reply, "path": request["path"], "text": body if isinstance(body, str) else body.decode("utf-8", errors="replace")}

    def _keep(self, text: str) -> None:
        pair, *flags = [part.strip() for part in text.split(";")]
        name, _, value = pair.partition("=")
        flags = {f.partition("=")[0].strip().lower(): f.partition("=")[2].strip() for f in flags}
        if value == "" or flags.get("max-age") == "0":
            self.cookies.pop(name, None)
        else:
            self.cookies[name], self.flags[name] = value, flags


# ------------------------------------------------------------------ the server

def read_form(content_type: str, body: bytes) -> tuple[dict[str, str], dict[str, File]]:
    """(form, files) from the body of a POST request."""
    if content_type.startswith("multipart/form-data"):      # a form with a file in it looks like an email with attachments
        form, files = {}, {}
        for part in message_from_bytes(b"Content-Type: " + content_type.encode() + b"\r\n\r\n" + body).walk():
            name = part.get_param("name", header="content-disposition")
            if name is None or part.is_multipart():
                continue
            content = part.get_payload(decode=True) or b""
            if part.get_filename() is None:
                form[name] = content.decode("utf-8", errors="replace")
            else:
                files[name] = {"name": part.get_filename(), "content": content}
        return form, files
    return fields(body.decode("utf-8", errors="replace")), {}


def printable(text: str) -> str:
    return "".join(c if c.isprintable() and c.isascii() else "?" for c in text)


class Handler(BaseHTTPRequestHandler):
    app: ModuleType         # make_server() fills it in
    show, lock = False, threading.Lock()
    server_version, sys_version = "WebLab", ""

    def do_GET(self) -> None:
        length = min(int(self.headers.get("Content-Length") or 0), MAX_BODY)
        body = self.rfile.read(length)
        form, files = read_form(self.headers.get("Content-Type", ""), body)
        cookies = dict(pair.strip().split("=", 1) for pair in self.headers.get("Cookie", "").split(";") if "=" in pair)
        with self.lock:         # one request at a time, so that an app never has to think about two at once
            reply = handle(self.app, make_request(self.command, self.path, form, cookies, dict(self.headers.items()), files))
            self.report(body if not files else b"(a form with a file)", reply)
        content = reply["body"].encode("utf-8") if isinstance(reply["body"], str) else reply["body"]
        headers = {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store"} | reply["headers"]
        self.send_response(reply["status"])
        for name, value in headers.items():
            self.send_header(name, value.replace("\r", " ").replace("\n", " "))
        for cookie in reply["cookies"]:
            self.send_header("Set-Cookie", cookie.replace("\r", " ").replace("\n", " "))
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    do_POST = do_GET

    def report(self, body: bytes, reply: Answer) -> None:
        """Print what came in and what went out."""
        if self.show:
            print(f"\n> {self.command} {printable(self.path)}")
            for name in ("Host", "Cookie", "Content-Type"):
                if name in self.headers:
                    print(f"> {name}: {printable(self.headers[name])}")
            if body:
                print(f">\n> {printable(body[:500].decode('utf-8', errors='replace'))}")
            print(f"< {reply['status']}")
            for name, value in [*reply["headers"].items(), *(("Set-Cookie", c) for c in reply["cookies"])]:
                print(f"< {name}: {printable(value)}")
        else:
            print(f"{self.command} {printable(self.path)}  ->  {reply['status']}")
        if "crash" in reply and not hasattr(self.app, "on_error"):
            print(reply["details"])
        sys.stdout.flush()

    def log_message(self, *args: object) -> None:
        pass                    # report() prints instead


class Server(ThreadingHTTPServer):
    allow_reuse_address = sys.platform != "win32"   # on Windows this would let two servers share a port
    daemon_threads = True


def make_server(app: ModuleType, port: int = PORT, show: bool = False) -> Server:
    """A server for this app. It isn't running yet: call serve_forever()."""
    return Server((HOST, port), type("AppHandler", (Handler,), {"app": app, "show": show}))


def load(path: Path) -> ModuleType:
    """Import a .py file by its path. Every call gives a fresh copy, with fresh data."""
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def lesson_folder(lesson: str) -> Path | None:
    return next((f for f in TRACK.glob("D*_*") if f.name.lower().startswith(lesson.lower() + "_")), None)


def main(args: list[str]) -> int:
    sys.stdout.reconfigure(errors="replace")
    show, args = "--show" in args, [a for a in args if a != "--show"]
    if not args:
        print(__doc__)
        return 0
    folder = lesson_folder(args[0])
    if folder is None:
        print(f"There's no lesson {args[0]!r} here. Try: py web_lab.py D1 demo")
        return 1
    programs = sorted(p.stem for p in folder.glob("*.py"))
    names = [a.removesuffix(".py") for a in args[1:]]
    if not names or any(n not in programs for n in names):
        print(f"What should I start? {folder.name} has: {', '.join(programs)}. For example: py web_lab.py {args[0]} {programs[0]}")
        return 1
    program = load(folder / f"{names[0]}.py")
    if hasattr(program, "run"):                         # an attack
        target = names[1] if len(names) > 1 else getattr(program, "TARGET", "vulnerable")
        if "FILLMEIN" in (folder / f"{names[0]}.py").read_text(encoding="utf-8"):
            print(f"{names[0]}.py isn't finished: there's a FILLMEIN in it. Let's see what happens anyway.")
        print(f"Trying {names[0]}.py on {target}.py ...\n")
        app = load(folder / f"{target}.py")
        for function in [program.run, *getattr(program, "MORE", [])]:   # each part gets a browser of its own
            function(Browser(app, print_crashes=True))
        return 0
    if not hasattr(program, "ROUTES"):
        print(f"{names[0]}.py isn't a web app: it has no ROUTES.")
        return 1
    try:
        server = make_server(program, show=show)
    except OSError:
        print(f"Port {PORT} is already in use. Is an app still running in another terminal? Stop that one with Ctrl+C first.")
        return 1
    print(f"{folder.name}/{names[0]}.py is running at http://localhost:{PORT}  (press Ctrl+C to stop it)")
    print("Changed the file? Stop it and start it again. Every request shows up below:", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
