"""course2's practice web server gives the answers that lesson 2f asks for."""
import http.client
import importlib.util
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "courses/course2-networks/practice_server.py"
spec = importlib.util.spec_from_file_location("practice_server", FILE)
practice_server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(practice_server)


@pytest.fixture(scope="module")
def get():
    server = practice_server.Server(("127.0.0.1", 0), practice_server.Practice)   # port 0: any free port
    threading.Thread(target=server.serve_forever, daemon=True).start()

    def ask(path):
        connection = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=10)
        connection.request("GET", path)
        response = connection.getresponse()
        return response.status, response.headers, response.read().decode()

    yield ask
    server.shutdown()
    server.server_close()


def test_only_this_computer_can_reach_it():
    assert practice_server.HOST == "127.0.0.1"


def test_the_code_words(get):
    status, headers, body = get("/")
    assert status == 200 and headers["X-Code-Word"] == "lighthouse" and "TEAPOT" in body.split("<!--")[1].split("-->")[0]
    assert "HARVEST" in get("/news")[2]


def test_the_status_codes(get):
    assert [get(p)[0] for p in ("/staff-only", "/nothing", "/broken", "/old-news")] == [403, 404, 500, 301]
    assert get("/old-news")[1]["Location"] == "/news"
    assert "/staff-only" in get("/robots.txt")[2]


def test_a_name_with_html_in_it_is_shown_as_text(get):
    assert get("/hello?name=Milo")[2] == "<h1>Hello, Milo!</h1>\n"
    assert "<script>" not in get("/hello?name=%3Cscript%3E")[2]
