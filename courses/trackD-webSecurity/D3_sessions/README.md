# D3: Cookies and sessions

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D3: cookies and sessions**

**Time:** 60–90 min · **Before you start:** [D2: forms](../D2_forms/README.md)

**Ready?** Why can't a server believe a field with `type="hidden"`? If you don't know, reread [D2](../D2_forms/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D2: a form has <code>max="5"</code>. Can a bigger number arrive at the server?
   <details><summary>Answer</summary>Yes. Only the browser checks max, and a visitor can change the page or send a request without it.</details>
2. From D1: in which dictionary do our apps look up the function for a page?
   <details><summary>Answer</summary>In ROUTES, with the method and the path as the key.</details>
3. From 5q: what do you write at the top of a program, to use a module like <code>random</code>?
   <details><summary>Answer</summary><code>import random</code>. Then you use it with its name in front, like <code>random.randint(1, 6)</code>.</details>

## Why it matters
You log in once, and the website still knows you ten pages later. That memory is a short text in your browser. Whoever has that text is you, without a password. So it has to be impossible to guess, and hard to steal.

## You will be able to
- explain how a website recognizes you
- show why numbers that count up are bad ids
- log somebody out so that it really counts

## New words
- **[cookie](../../course0-computerFoundations/GLOSSARY.md#cookie)**: a short text that a website gives your browser, and that comes back with every request.
- **[session](../../course0-computerFoundations/GLOSSARY.md#session)**: what a server remembers about one visitor, from logging in to logging out.

## The idea

**1. HTTP forgets you after every answer.** Each request stands alone. So the server gives the browser a [cookie](../../course0-computerFoundations/GLOSSARY.md#cookie), a short text with a name. From then on, the browser sends it along with every request to that website:

```mermaid
sequenceDiagram
    participant B as Ada's browser
    participant S as the app
    B->>S: POST /login, name and password
    Note over S: the password is right<br>new id: 7f3c...<br>notes: 7f3c... is ada
    S->>B: Set-Cookie: session=7f3c...
    B->>S: GET / with Cookie: session=7f3c...
    Note over S: 7f3c... is ada
    S->>B: 200: Hello, ada
```

In words: after the login, the server makes an id and writes down whose it is. The header `Set-Cookie` hands the id to the browser. With each later request, the browser shows the id again, and the server looks it up. The password travels only once.

**2. A wristband with a number.** At a festival, you show your ticket once and get a wristband. The wristband only has a number, and the list at the entrance says what it's good for. In an app, that list is the [session](../../course0-computerFoundations/GLOSSARY.md#session): a dictionary on the server, from the id to the person.

Why not write `name=ada` into the cookie? Because cookies come from the visitor, like the fields in D2. Anybody can write another name into them. A role or a name in a cookie is a wish, not a fact.

**3. The id is a key, so nobody may guess it.** If the ids count up (7001, 7002, 7003), you get one and know all the others. Even the module `random` isn't good enough: it's made for games, and whoever sees some of its numbers can calculate the next ones. Python has another module for this:

| | gives | good for |
|---|---|---|
| `random.randint(1, 6)` | a number that looks random | games |
| `secrets.token_hex(2)` | 4 characters, like `9e0b`: 65,536 possibilities | trying it out |
| `secrets.token_hex(16)` | 32 characters: 16 x 16 x 16 ..., 32 times | ids, tokens, keys |

**4. Who can get at the id?** Behind the value, the server can write a few extra words into the cookie. They tell the browser to be careful:

| Word | Tells the browser |
|---|---|
| `HttpOnly` | don't show this cookie to scripts in the page (D6 shows why) |
| `SameSite=Lax` | don't send it along when *another website* sends something to us (D7) |
| `Secure` | only send it over HTTPS. Every real website needs this one |

And logging out? Throwing away the cookie isn't enough: somebody may have copied it. The server has to delete the id from *its* list. Then every copy is worth nothing.

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** see a cookie travel. [`demo.py`](demo.py) counts your visits.

```powershell
py web_lab.py D3 demo --show
```

Open <http://localhost:8080>, and reload the page twice. **You should see** the number go up, and in the terminal something like this (your id is another one):

```
> GET /
> Host: localhost:8080
> Cookie: visitor=d4c359716df8b4684113a7674af97512
< 200
< Set-Cookie: visitor=d4c359716df8b4684113a7674af97512; HttpOnly
```

Now open the same address in a private window. **You should see** visit number 1 again, and `I know 2 visitor(s)`. A private window has its own cookies.

You can also look at the cookie in the browser: press `F12`, then **Application** (in Firefox: **Storage**), then **Cookies**.

## Your turn

[`vulnerable.py`](vulnerable.py) is the intranet of a small company. Two colleagues logged in this morning, before you.

1. **Attack.** Start it with `py web_lab.py D3 vulnerable --show`, log in as `kim` with the password `tulip-7`, and look at your cookie. What could the others have? Find the id that shows the page of the *manager*. Change the cookie in the browser (`F12`, double-click on the value, then reload), or write the id into [`attack.py`](attack.py) and run:
   ```powershell
   py web_lab.py D3 attack
   ```
2. **Repair.** In [`fixed.py`](fixed.py), three places are marked. Then run the attack on it: `py web_lab.py D3 attack fixed`.

Check from the main course folder: `py check.py D3`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| `Hello, ben` | that's a colleague, but not the manager | two people logged in before you |
| after the repair nobody stays logged in | the id in the cookie isn't the one in `SESSIONS` | make the id once, store it, and give the same one back |
| `KeyError: 'session'` when you log out | somebody without a cookie logs out | `SESSIONS.pop(..., None)`, and `.get()` for the cookie |
| an app says `Log in first`, and you were logged in | it was started again, so its list is empty | log in again |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D3`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Somebody copied your session cookie from a computer in a library. You change nothing, and click on "Log out" at home. When does that help?

<details><summary>One good answer</summary>It helps if the server deletes the session: then the copy opens nothing. If the page only throws away the cookie in my browser, the copy still works.</details>

## Stop point
✅ Good place to stop, or carry on with [D4: who may see this?](../D4_access/README.md).

## Optional challenge
How long would guessing take? Imagine an attacker who tries 1,000 ids per second. Calculate it in Python for `token_hex(2)` and for `token_hex(16)`, in years. (Not graded.)

---
← [D2: forms, and what the visitor sends](../D2_forms/README.md) · Next: **[D4: who may see this? →](../D4_access/README.md)**
