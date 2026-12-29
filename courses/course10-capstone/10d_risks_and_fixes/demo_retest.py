"""10d demo: a hole, a bad fix and a good fix, each tested three times. Run it:  py demo_retest.py

It starts a tiny website with parcels on YOUR computer only (127.0.0.1), asks it for pages, and stops it again.
Every parcel has a secret code, which its owner got by mail. Parcel 71 is Lena's (code blue), and parcel 72 is Omar's (code green).
"""
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

PARCELS = {"71": ("blue", "a lamp for Lena"), "72": ("green", "a drum for Omar")}


def allowed(version: str, page: str, parcel: str, code: str) -> bool:
    """May this visitor see this parcel?"""
    if version == "before":
        return True                                  # the hole: nobody checks anything
    if version == "bad fix" and page == "/print":
        return True                                  # one page was forgotten
    return code == PARCELS[parcel][0]


class Website(BaseHTTPRequestHandler):
    version = "before"

    def do_GET(self) -> None:
        address = urlsplit(self.path)
        asked = parse_qs(address.query)
        parcel, code = asked["no"][0], asked.get("code", [""])[0]
        ok = allowed(Website.version, address.path, parcel, code)
        self.send_response(200 if ok else 403)
        self.end_headers()
        self.wfile.write(PARCELS[parcel][1].encode() if ok else b"not yours")

    def log_message(self, *args: object) -> None:
        pass                                         # don't print a line for every request


def status(port: int, path: str) -> int:
    """Ask for a page, and give back only the status code."""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as answer:
            return answer.status
    except urllib.error.HTTPError as error:
        return error.code


TESTS = [
    ("the bad thing:  somebody else's parcel", "/parcel?no=72&code=blue", 403),
    ("the way around: the same, by /print", "/print?no=72&code=blue", 403),
    ("the good thing: your own parcel", "/parcel?no=71&code=blue", 200),
]


def main() -> None:
    server = HTTPServer(("127.0.0.1", 0), Website)   # port 0: any port that's free
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        for version in ("before", "bad fix", "good fix"):
            Website.version = version
            print(version.upper())
            results = []
            for name, path, wanted in TESTS:
                got = status(server.server_port, path)
                results.append(got == wanted)
                print(f"  {name:<42} wanted {wanted}  got {got}  {'ok' if got == wanted else 'NOT OK'}")
            print("  the fix is", "PROVEN" if all(results) else "NOT PROVEN")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
