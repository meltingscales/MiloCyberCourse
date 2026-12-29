# 2f: HTTP: asking for a page

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2f: HTTP: asking for a page**

**Time:** 40–60 min · **Before you start:** [2e: ports, TCP and UDP](../2e_ports/README.md)

**Ready?** Can you say which port HTTPS uses? If not, reread [2e](../2e_ports/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2e: what does LISTENING mean in `netstat`?
   <details><summary>Answer</summary>A program is waiting for connections at that port.</details>
2. From 2d: what has to happen before a browser can connect to a name?
   <details><summary>Answer</summary>DNS has to find the address that belongs to it.</details>
3. From 1e: why do you start the practice server from the main course folder?
   <details><summary>Answer</summary>The path <code>courses/...</code> is relative: it starts from the current folder.</details>

## Why it matters
Websites, apps and most attacks on them speak HTTP. Once you've seen the raw text go back and forth, the web stops being magic.

## You will be able to
- take a URL apart
- read a request and a response
- say whose problem a 4xx or a 5xx is

## New words
- **[URL](../../course0-computerFoundations/GLOSSARY.md#url)**: the full address of something on the web.
- **[HTTP](../../course0-computerFoundations/GLOSSARY.md#http)**: the protocol browsers and web servers speak.
- **[header](../../course0-computerFoundations/GLOSSARY.md#header)**: an extra line of information with a request or response.
- **[status code](../../course0-computerFoundations/GLOSSARY.md#status-code)**: the number that says how a request went, like 200 or 404.

## The idea

**1. A URL has parts.**

![https is the protocol, shop.example.com is the host, 443 is the port, /cart is the path, and item=42 is the query](url-parts.svg)

In words: the **protocol** says how to talk, the **host** says to which server, the **port** at which door (usually left out), the **path** which page, and the **query**, after the `?`, gives extra information.

**2. A request and a response are just text.** The browser connects and sends something like this:

```
GET /news HTTP/1.1
Host: localhost:8080
User-Agent: Mozilla/5.0 ...
```

`GET` means "give me". The lines below it are **headers**: extra information, one per line. The server answers:

```
HTTP/1.0 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 59

<h1>News</h1> ...
```

First a **status code** (200), then headers, then an empty line, and then the page itself. A page is written in **HTML**, and the browser turns that into what you see.

```mermaid
sequenceDiagram
    participant B as Browser or curl
    participant S as Practice server
    B->>S: GET /news
    S-->>B: 200 OK + the page
    B->>S: GET /old-news
    S-->>B: 301: it moved, go to /news
    B->>S: GET /nothing
    S-->>B: 404: there's no such page
```

In words: every request gets exactly one response, and each starts with a status code. The server answers when a page is missing, too.

**3. The first digit says how it went.**

| Code | Means | Examples |
|---|---|---|
| **2**xx | it worked | 200 OK |
| **3**xx | look somewhere else | 301 moved for good |
| **4**xx | something about your *request* | 401 log in first, 403 not allowed, 404 no such page |
| **5**xx | the *server* has a problem | 500 it crashed, 503 too busy |

So 404 doesn't mean that the site is down. It means that the server is alive, and doesn't have that page.

**4. Hidden isn't protected.** A page without a link can still be asked for by anyone who guesses its name, and everything a server sends can be read, also what the browser doesn't show. What protects a page is a server that refuses: 401 or 403.

## More examples

More practice with addresses and codes. Leave it out if you'd rather start the server right away.

**1. Take it apart from left to right.**

```text
http://192.0.2.15:8000/photos/cat.png?size=small
```

| Part | Here | Notice |
|---|---|---|
| protocol | `http` | not encrypted |
| host | `192.0.2.15` | an address instead of a name: then DNS isn't needed |
| port | `8000` | not the usual 80, so it has to be written |
| path | `/photos/cat.png` | everything up to the `?` |
| query | `size=small` | extra information for the server |

**2. One page, and one 404 in it.** A page opens fine, but there's an empty box where the logo should be. For the browser, that wasn't one request but three:

```text
GET /             200
GET /style.css    200
GET /logo.png     404
```

The browser first gets the page, and then asks for each picture and file that the page mentions. Each request has its own answer. So a page can work and still have a 404 inside it.

**3. Two kinds of no.** Two colleagues can't open the same report.

| | Kim sees 401 | Sam sees 403 |
|---|---|---|
| The server says | log in first | I won't give you this |
| What helps | logging in | asking the owner of the report for access |
| What doesn't help | asking for more rights | logging in again and again |

The number saves both of them a useless afternoon.

**4. Now you.** `https://help.example.org:8443/printer` works. Somebody leaves out `:8443` "because it looks untidy", and now gets something else. Why?

<details><summary>Answer</summary>

Without a port, the browser takes the usual one, 443 for https. That's another door on the same computer (2e), and behind it may be another program, or nothing. The port is part of the address.

</details>

## Try it

Start the practice server, as in 2e: `py courses/course2-networks/practice_server.py`. Then, in a **second** terminal:

```powershell
curl.exe -i http://localhost:8080/hello?name=Milo
```

`curl` is a browser without a window: it shows the raw text. `-i` adds the status code and the headers.
(Type `curl.exe`, with `.exe`. In Windows PowerShell, plain `curl` is a different command.)

Now look at the *first* terminal: the server wrote down your request. That's a **log**, and every web server keeps one.

## Your turn

With the server running, go on a hunt:

1. Open <http://localhost:8080/news> in your browser. Find the code word.
2. In the second terminal: `curl.exe -i http://localhost:8080/` There are *two* code words that the browser doesn't show.
3. Ask for `/staff-only`, `/nothing`, `/old-news` and `/robots.txt` in the same way.

Then answer the questions in [`answers.txt`](answers.txt), save, and check: `py check.py 2f`. Stop the server with Ctrl+C when you're done.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Failed to connect to localhost port 8080` | the server isn't running | start it in another terminal, and leave that one open |
| `Cannot find drive. A drive with the name 'http' does not exist`, or `A parameter cannot be found that matches parameter name 'i'` | PowerShell used its own `curl` | type `curl.exe` |
| the browser shows an old page | it kept a copy (a cache) | reload with Ctrl+F5 |

## Explain it back
A colleague says: "I get a 404, the website is down." What do you answer?

<details><summary>One good answer</summary>The website is up: a server answered, and said that it has no such page. Check the address, or a link that's out of date.</details>

## Stop point
✅ Good place to stop, or carry on with [2g: HTTPS and certificates](../2g_https/README.md).

## Optional challenge
In your browser, press **F12** and open the **Network** tab. Load the practice server's front page, and click on the request. Find the same status code and headers. (Not graded.)

---
← [2e: ports, TCP and UDP](../2e_ports/README.md) · Next: **[2g: HTTPS and certificates →](../2g_https/README.md)**
