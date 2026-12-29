"""A small practice web server for lessons 2e and 2f. Start it from the main course folder:

    py courses/course2-networks/practice_server.py

It only listens on your own computer (127.0.0.1), so nobody else can reach it. Press Ctrl+C to stop it.
You don't need to read or change this file: the lessons tell you what to ask it.
"""
import html
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

HOST = "127.0.0.1"
PORT = 8080

HOME = """<!DOCTYPE html>
<html>
<head><title>Practice server</title></head>
<body>
<h1>It works!</h1>
<p>This page came from a server on your own computer.</p>
<!-- You found a comment. Browsers don't show these. The code word is: TEAPOT -->
<p><a href="/news">News</a></p>
</body>
</html>
"""
# path: (status, extra headers, body)
PAGES = {
    "/": (200, {"X-Code-Word": "lighthouse"}, HOME),
    "/news": (200, {}, "<h1>News</h1><p>The code word on this page is: HARVEST</p>\n"),
    "/old-news": (301, {"Location": "/news"}, "Moved to /news\n"),
    "/robots.txt": (200, {}, "User-agent: *\nDisallow: /staff-only\n"),
    "/staff-only": (403, {}, "<h1>403: you're not allowed to see this</h1>\n"),
    "/broken": (500, {}, "<h1>500: something went wrong inside the server</h1>\n"),
}


class Practice(BaseHTTPRequestHandler):
    server_version, sys_version = "PracticeServer/1.0", ""

    def do_GET(self) -> None:
        url = urlsplit(self.path)
        if url.path == "/hello":
            name = parse_qs(url.query).get("name", ["stranger"])[0]
            status, headers, body = 200, {}, f"<h1>Hello, {html.escape(name)}!</h1>\n"
        else:
            status, headers, body = PAGES.get(url.path, (404, {}, "<h1>404: there's no page here</h1>\n"))
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", f"text/{'plain' if url.path == '/robots.txt' else 'html'}; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(data)

    do_HEAD = do_GET


class Server(ThreadingHTTPServer):
    allow_reuse_address = sys.platform != "win32"   # on Windows this would let two servers share a port


def main() -> int:
    try:
        server = Server((HOST, PORT), Practice)
    except OSError:
        print(f"Port {PORT} is already in use. Is the practice server still running in another terminal? Stop that one with Ctrl+C first.")
        return 1
    print(f"The practice server is running at http://localhost:{PORT}  (press Ctrl+C to stop it)")
    print("Every request it gets shows up below:", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
