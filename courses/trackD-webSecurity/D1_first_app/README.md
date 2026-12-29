# D1: How a web app answers

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D1: how a web app answers**

**Time:** 45–75 min · **Before you start:** [course5](../../course5-pythonFromZero/README.md), [2f: HTTP](../../course2-networks/2f_http/README.md), and the [setup of this track](../README.md#how-to-work-on-this-track)

**Ready?** What does `ages.get("zoe", 0)` give, when there's no zoe in the dictionary `ages`? If you don't know, reread [5n](../../course5-pythonFromZero/5n_dictionaries/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2f: what do status codes that start with 4 and with 5 mean?
   <details><summary>Answer</summary>4: something is wrong with the request, like a page that doesn't exist. 5: the server has a problem.</details>
2. From 5n: how do you ask a dictionary for a key that may be missing, without an error?
   <details><summary>Answer</summary>With <code>.get(key, default)</code>. It gives the default if the key isn't there.</details>
3. From 2b: who can reach a server that listens on 127.0.0.1?
   <details><summary>Answer</summary>Only programs on the same computer. It always means "this computer".</details>

## Why it matters
A shop, a bank, a school's website: behind each of them is a program that gets a request and gives back a page. Before you can protect such a program, you have to know what it does. So you build one.

## You will be able to
- say what happens between a click and a page
- write functions that answer a request
- read values from an address, and refuse what makes no sense

## New words
- **[route](../../course0-computerFoundations/GLOSSARY.md#route)**: the rule that says which function answers which address.
- **[HTML](../../course0-computerFoundations/GLOSSARY.md#html)**: the language of web pages: text with marks like `<h1>` around it.
- **[query string](../../course0-computerFoundations/GLOSSARY.md#query-string)**: the part of an address after the `?`, with names and values.

## The idea

**1. An address belongs to a function.** A web app is a program with functions, one for each page. A table says which one is for which address. Such a rule is called a [route](../../course0-computerFoundations/GLOSSARY.md#route):

![The browser asks for /notice?about=soup. The table ROUTES finds the function notice, which gives back the page](request.svg)

In words: the browser sends the method (GET) and the path (`/notice`). The app looks for `GET /notice` in its table, and calls that function. The function gives back a text, and the browser shows it. What comes after the `?` doesn't matter for the table.

In our apps, the table is a dictionary called `ROUTES`. Everything that you know from [2f](../../course2-networks/2f_http/README.md) about requests and answers is still true: now you're on the other side.

**2. The request is a dictionary.** Your function gets it as `request`. For the address `/notice?about=soup`, there is:

| | gives |
|---|---|
| `request["path"]` | `"/notice"` |
| `request["query"]` | `{"about": "soup"}`, from the [query string](../../course0-computerFoundations/GLOSSARY.md#query-string) |
| `request["query"].get("about", "")` | `"soup"` |
| `request["query"].get("size", "")` | `""`, because there's no `size` in this address |

The values are always texts, even when they look like numbers. Use `.get()` with a second value, so that a missing name doesn't stop your program.

The type hint of a page function is `request: Request`. What's in a `Request` stands near the top of [`web_lab.py`](../web_lab.py). For example `query: dict[str, str]`: a dictionary where the names are texts, and the values too. That's no promise that the name you want is in there.

**3. The answer has a status and a page.** If your function gives back a text, that's the page, with the status 200. If something is wrong, it gives back `error(...)`:

| Your function returns | When |
|---|---|
| `"<h1>Hello</h1>"` | it worked: 200 |
| `error(400, "days must be a number")` | the request makes no sense |
| `error(404, "No such notice")` | there's nothing with this name |

So after the arrow `->`, you'll often see `str | Answer`: a page, or a complete answer like the one that `error(...)` makes. `Answer` is described next to `Request`.

If your function crashes, the visitor gets a 500: the server's own problem.

**4. The page is [HTML](../../course0-computerFoundations/GLOSSARY.md#html).** That's text with marks around it. You need only a few of them: `<h1>` for a heading, `<p>` for a paragraph, `<ul>` with `<li>` for a list, and `<a href="/address">text</a>` for a link. A mark ends with a slash: `</h1>`.

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** open an app of your own. [`demo.py`](demo.py) is a notice board. Read it first: two functions, and the table at the end.

```powershell
py web_lab.py D1 demo --show
```

Open <http://localhost:8080> in your browser, and click on `soup`. **You should see** the page with the soup, and in the terminal something like this:

```
> GET /notice?about=soup
> Host: localhost:8080
< 200
```

Now change `soup` to `cake` in the address, and press Enter. **You should see** a page with 404. Stop the app with `Ctrl+C`.

(`web_lab.py` is the workbench of this track. It starts your app, and only your own computer can reach it. It's like `practice_server.py` from 2f, but the pages come from your functions.)

## More examples

You can skip these. The programs don't need a server: paste one into a new file, and run it with `py`.

**1. A function without a browser.** A page function gets a dictionary and gives back a text. So you can call it yourself, with a request that you made up:

```python
def bus(request: dict) -> str:
    """The page /bus?line=12"""
    line = request["query"].get("line", "")
    return f"<h1>Bus {line}</h1>"


print(bus({"query": {"line": "12", "stop": "harbor"}}))     # /bus?line=12&stop=harbor
print(bus({"query": {}}))                                   # /bus
```

```text
<h1>Bus 12</h1>
<h1>Bus </h1>
```

In the address, `&` separates two values. The function takes what it needs, and doesn't mind the rest. Without a line, there's a page with nothing behind `Bus`. That's a hint that a check is missing.

**2. A 9 that's bigger than 18.** The values are always texts, and texts are compared letter by letter:

```python
query = {"age": "9"}

print(query["age"] >= "18")
print(int(query["age"]) >= 18)
```

```text
True
False
```

`"9"` comes after `"1"`, so the first line lets a child in. Make a number of it before you compare.

**3. Read the log.** The bus company's app has the routes `GET /` and `GET /bus`, and it knows the lines 12 and 14. These lines are made up:

| Request | Status | What happened |
|---|---|---|
| `GET /bus?line=12` | 200 | fine |
| `GET /bsu?line=12` | 404 | a typo in the *path*: no route, so no function was called |
| `GET /bus?line=99` | 404 | the route is there, and the *function* said "no such line" |
| `GET /bus` | 500 | the function crashed: it used `request["query"]["line"]`, without `.get()` |

The first 404 comes from the table, and the second one from your own code. The 500 is a job for the programmer, not for the visitor.

**4. Now you.** This app doesn't even start. Python says `TypeError: bus() missing 1 required positional argument: 'request'`, and it points to the last line. What's wrong?

```python
def bus(request: dict) -> str:
    return "<h1>Buses</h1>"


ROUTES = {"GET /bus": bus()}
```

<details><summary>Answer</summary>

The brackets. <code>bus()</code> calls the function right now, while there's no visitor and no request. The table needs the function itself: <code>{"GET /bus": bus}</code>. The app calls it later, once for each request.

</details>

## Your turn

An office wants a page for its meeting rooms. In [`app.py`](app.py), the descriptions of the pages are at the top of each function.

1. Write `room_list()`, then `home()`. Start the app with `py web_lab.py D1 app`, and look at it in the browser.
2. Write `room()`, and add it to `ROUTES`. Try a room that doesn't exist.
3. Write `free()`, and add it too. Try `/free?seats=10`, then `/free?seats=ten`, then `/free` without anything.

After every change: save, stop the app with `Ctrl+C`, and start it again. Then check from the main course folder: `py check.py D1`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| your change doesn't show up | the old program is still running | `Ctrl+C`, and start it again |
| `There's no page here` for `/room` | the table doesn't know it | add `"GET /room": room` to `ROUTES`, without brackets after `room` |
| the app crashes at `/free` | `int("")` is an error | `try` and `except ValueError`, as in 5p |
| `Port 8080 is already in use` | an app is still running in another terminal | stop it there with `Ctrl+C` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D1`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A friend asks: "I click on a link, and a page comes. What did the server do?"

<details><summary>One good answer</summary>It got a request with a method and a path. It looked in its table which function belongs to it, and called the function. The function made a text in HTML, and the server sent it back with a status code.</details>

## Stop point
✅ Good place to stop, or carry on with [D2: forms, and what the visitor sends](../D2_forms/README.md).

## Optional challenge
Add a page `/random` that shows one of the rooms, a different one each time. (Not graded.)

---
← [trackD](../README.md) · Next: **[D2: forms, and what the visitor sends →](../D2_forms/README.md)**
