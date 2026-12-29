# D4: Who may see this?

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D4: who may see this?**

**Time:** 45–75 min · **Before you start:** [D3: cookies and sessions](../D3_sessions/README.md)

**Ready?** Where does the server keep the name that belongs to a session? If you don't know, reread [D3](../D3_sessions/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D3: what is in a good session cookie?
   <details><summary>Answer</summary>Only a long random id. Who it belongs to is written on the server.</details>
2. From D1: which two things of a request decide which function answers?
   <details><summary>Answer</summary>The method and the path, like <code>GET /notice</code>.</details>
3. From 3e: what is the difference between authentication and authorization?
   <details><summary>Answer</summary>Authentication: who are you? Authorization: what may you do?</details>

## Why it matters
The OWASP Top 10 is a well-known list of the biggest risks for web apps. Number 1 on it, in 2021 and again in 2025, is broken access control: the app knows who you are, and forgets to ask if this is yours. No tool is needed to use it. You change a number in the address.

## You will be able to
- find a page that forgets to ask whose data it is
- put the right questions in the right order
- say why a hidden address protects nothing

## New words
- **[access control](../../course0-computerFoundations/GLOSSARY.md#access-control)**: deciding for each request if this person may do this.
- **[OWASP](../../course0-computerFoundations/GLOSSARY.md#owasp)**: a group that writes free guides about secure web apps.

## The idea

**1. Logged in isn't allowed.** [3e](../../course3-securityFoundations/3e_who_are_you/README.md) had two questions: who are you, and what may you do? In an app, each one has its own answer when it goes wrong:

```mermaid
flowchart LR
    R["GET /loan?id=13"] --> A{"logged in?"}
    A -->|no| N["401<br>Log in first"]
    A -->|yes| B{"does it<br>exist?"}
    B -->|no| M["404<br>No such loan"]
    B -->|yes| C{"is it yours?"}
    C -->|no| F["403<br>This isn't your loan"]
    C -->|yes| P["200<br>the page"]
```

In words: first, is anybody logged in? If not, 401. Then, is there such a loan? If not, 404. Then the question that's often forgotten: is it *yours*? If not, 403. Only after that comes the page.

**2. The number in the address belongs to the visitor.** `/loan?id=12` is a link that your app made. But the visitor can type 13. So the app must not think: "they have the number, so it's theirs". Security people call this mistake IDOR (insecure direct object reference). You know it from 3e, as the order 1002.

**3. Every door needs its own lock.** An app often shows a link only to managers. That's nice, but the address behind the link still works for everybody who knows it, or guesses it. People find such addresses in old mails, in the history of a browser, or in the file `robots.txt`, which asks search engines to stay away from some pages, and everybody can read it. So each function asks for itself. That's also true for POST: a form that you don't show can still be sent (D2).

This is called [access control](../../course0-computerFoundations/GLOSSARY.md#access-control).

**4. The role comes from your own data.** Is this person a manager? Take the name from the session, and look the role up on the server. Never read it from the form, the address or a cookie: the visitor writes those.

If you forget a question, the safe answer is no. ([2h](../../course2-networks/2h_firewalls/README.md) called this "default deny".)

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** one question makes the difference. [`demo.py`](demo.py) is a library, and it has the same page twice.

```powershell
py web_lab.py D4 demo
```

Open <http://localhost:8080> and log in. Click on the first link, "the forgetful way". Now change the 12 in the address to 13. **You should see** a book that Ben borrowed. That's none of your business.

Go back, and do the same with the second link. **You should see** `403` and `This isn't your loan`. Compare `loan()` and `loan2()` in the code: two lines.

## More examples

Two small programs, a log, and a table to fill in. Take what helps you.

**1. The wrong order crashes.** Somebody asks "is it yours?" before "does it exist?":

```python
PHOTOS = {"5": {"owner": "ada", "title": "The lake"}}

found = PHOTOS.get("6")
try:
    print(found["owner"] == "kim")
except TypeError as error:
    print("crash:", error)

if found is None:
    print("404")
elif found["owner"] != "kim":
    print("403")
```

```text
crash: 'NoneType' object is not subscriptable
404
```

There's no photo 6, so `found` is `None`, and `None` has no owner. In the right order, each question can rely on the one before it.

**2. A sentence that sounds right.** "Refuse everybody whose role isn't nurse or doctor." In code, that easily becomes this:

```python
for role in ("nurse", "doctor", "visitor"):
    refused = role != "nurse" or role != "doctor"
    better = role not in ("nurse", "doctor")
    print(role, refused, better)
```

```text
nurse True False
doctor True False
visitor True True
```

Everybody is refused! A nurse isn't a doctor, so the second half of the question is true for a nurse, and `or` needs only one half. `not in` says what you mean. Try such a check with every role, also with those that *should* get in.

**3. Counting in a log.** Tickets of a repair service (made up). Ben is a customer, and he owns number 640:

```
14:02  ben  GET /ticket?id=640  200
14:03  ben  GET /ticket?id=641  200
14:03  ben  GET /ticket?id=642  200
14:03  ben  GET /ticket?id=643  200
```

Every request looks normal. The pattern doesn't: the numbers go up by one, three in the same minute, and none of them is his. The status 200 is the bad news: the app gave him the page each time. With `403` in the last three lines, you'd know that somebody tried, and that the lock works.

**4. Now you.** A team calendar has these rules: everybody in the team may *read* every event, only its owner may *change* it. Ben is the owner of event 5. Which status code fits?

| | nobody is logged in | ada (in the team) | ben |
|---|---|---|---|
| `GET /event?id=5` | ? | ? | ? |
| `POST /event/change` with `id=5` | ? | ? | ? |

<details><summary>Answer</summary>

Reading: 401, 200, 200. Changing: 401, <strong>403</strong>, 200. "Is it yours?" isn't the question for every page. The rule comes from the people who use the app, and it can be another one for reading than for changing. That's why you write the table first.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) shows the payslips of a small company. Your account is `kim`, with the password `tulip-7`.

1. **Attack.** Start it with `py web_lab.py D4 vulnerable`. Read somebody else's payslip. Then log out, and find a page that shows everything to everybody. Write both into [`attack.py`](attack.py), and run `py web_lab.py D4 attack`.
2. **Repair.** The description at the top of [`fixed.py`](fixed.py) has a list of questions for each function. Write `is_manager()` first. Then `py web_lab.py D4 attack fixed`.

Before you write, fill in this table on paper. It's how professionals plan it:

| | nobody | kim | vera (manager) |
|---|---|---|---|
| `/payslip?id=301` (kim's) | 401 | ? | ? |
| `/payslip?id=302` (ada's) | ? | ? | ? |
| `/all-payslips` | ? | ? | ? |
| `POST /delete` | ? | ? | ? |

Check from the main course folder: `py check.py D4`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| the manager can't see kim's payslip any more | the check only asks if it's yours | the owner *or* a manager |
| `KeyError: None` | nobody is logged in, and the code looks up the role | ask "logged in?" first |
| "nobody knows this address" | people guess, and links travel | a check in the function itself |
| delete still works for kim | only the page with the button is protected | `delete()` needs its own questions |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 150 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D4`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A programmer says: "Only managers see the button, so only managers can delete." What do you answer?

<details><summary>One good answer</summary>The button is only a part of the page. Anybody can send the same request without it. The function that deletes has to ask if this person is a manager, every time.</details>

## Stop point
✅ Good place to stop. Next is [D5: SQL injection](../D5_sql_injection/README.md), which needs a little SQL ([G1](../../trackG-sql/G1_select/README.md) and [G2](../../trackG-sql/G2_where_order/README.md)). If you don't know SQL yet, you can do [D6](../D6_scripts/README.md) first, and come back later.

## Optional challenge
Some apps answer 404 in place of 403, when something belongs to somebody else. What does an attacker learn from a 403 that they don't learn from a 404? (Not graded.)

---
← [D3: cookies and sessions](../D3_sessions/README.md) · Next: **[D5: SQL injection →](../D5_sql_injection/README.md)**
