# trackD-webSecurity: build it, attack it, repair it

[README](../../README.md) › [Courses](../README.md) › **trackD**

> **Later track** (see the [course list](../README.md)). It's optional, and you can start it once you've finished course5-pythonFromZero.

Most programs that people use today run on a web server: shops, banks, mail, school portals. In this track, you write small ones yourself, in Python. Then you attack them on your own PC, see why it works, and repair them. At the end, you go through a whole shop, and write a report about its holes. That report is something you can show to others.

> **Only at home.** Every attack in this track goes to a practice app that was written for it, on your own computer (`localhost`). The workbench, `web_lab.py`, can't even reach another address. Trying the same on somebody else's website is a crime in most countries, also if nothing breaks, and also if you only want to help. [Lesson 3l](../course3-securityFoundations/3l_law_and_ethics/README.md) explains what permission looks like. Read it again before you start.

## What you need first

| | Why |
|---|---|
| [course5](../course5-pythonFromZero/README.md) (Python) | functions, dictionaries, `try`, files. **You won't need classes** or any extra packages |
| [course2](../course2-networks/README.md), above all [2f (HTTP)](../course2-networks/2f_http/README.md) | requests, status codes and headers. You've done it on the way to course5 |
| [course3](../course3-securityFoundations/README.md) | permission (3l), who you are and what you may do (3e), passwords (3g), logs (3j) |
| SQL's `SELECT` and `WHERE`: [G1](../trackG-sql/G1_select/README.md) and [G2](../trackG-sql/G2_where_order/README.md) | only for [D5](D5_sql_injection/README.md), D10 and D11. About two hours, if you haven't done them. [G4 (joins)](../trackG-sql/G4_join/README.md) is nice to have |

**Total time:** about 14–22 hours, over many sessions.

## The lessons

```mermaid
flowchart LR
    A["D1, D2<br>pages and forms"] --> B["D3, D4<br>who are you,<br>what may you do"]
    B --> C["D5<br>SQL injection"]
    B --> D["D6, D7<br>scripts and<br>unwanted clicks"] --> E["D8, D9<br>files and secrets"]
    C --> P["D10<br>the shop"]
    E --> P --> Z["D11<br>assessment"]
```

In words: the first four lessons build on each other. After D4, you can do the SQL lesson, or go on with D6 to D9 first. The project and the assessment need everything.

| # | Lesson | What you learn | Time |
|---|---|---|---|
| D1 | [How a web app answers](D1_first_app/README.md) | an address, a function, a page | 45–75 min |
| D2 | [Forms, and what the visitor sends](D2_forms/README.md) | why a server checks everything itself | 45–75 min |
| D3 | [Cookies and sessions](D3_sessions/README.md) | how a website recognizes you, and ids that nobody can guess | 60–90 min |
| D4 | [Who may see this?](D4_access/README.md) | the question that's forgotten most often | 45–75 min |
| D5 | [SQL injection](D5_sql_injection/README.md) | input that becomes a command, and the `?` that stops it | 60–90 min |
| D6 | [Scripts in a page](D6_scripts/README.md) | XSS, escaping, and a second layer | 60–90 min |
| D7 | [A click you didn't mean](D7_csrf/README.md) | CSRF, tokens, and `SameSite` | 60–90 min |
| D8 | [Files: paths and uploads](D8_files/README.md) | `..` in a file name, and pictures that aren't pictures | 60–90 min |
| D9 | [Secrets, error pages and passwords](D9_secrets_and_errors/README.md) | tell less, store less, and hash slowly | 75–120 min |
| D10 | [Project: a shop with seven holes](D10_shop/README.md) | find, prove, repair, report | 4–6 hours |
| D11 | [The assessment](D11_assessment/README.md) | an app you've never seen, and 19 questions, in two versions | 90–150 min |

## How to work on this track

You need **two terminals** in VS Code (the `+` in the terminal panel opens another one):

1. The first one is for the apps. Go into this track's folder, and start one:
   ```powershell
   cd courses\trackD-webSecurity
   py web_lab.py D1 demo --show
   ```
   `D1` is the lesson, and `demo` is the file in its folder. `--show` prints each request and answer. Then open <http://localhost:8080> in your browser. `Ctrl+C` stops the app.
2. The second one is for checking. It stays in the main course folder:
   ```powershell
   py check.py D1
   ```

From D2 on, every lesson has the same files:

| File | What it is |
|---|---|
| `demo.py` | a finished example, for the Demo |
| `vulnerable.py` | an app with holes: your target. Leave it as it is |
| `attack.py` | here you write the input that shows the hole. `py web_lab.py D3 attack` tries it, without a browser |
| `fixed.py` | the same app, for you to repair. `py web_lab.py D3 attack fixed` runs your attack on it |
| `quiz.txt` | the quick quiz |

The grader tries your attack on the app with the holes, and it has to work. Then it uses your repaired app like an honest visitor, and attacks it in several ways.

**If something is strange:** an app doesn't notice when you change its file, so stop it and start it again. VS Code's ▶ button can't start these apps, because they need `web_lab.py`. And every start begins with fresh data: you can't break anything, and you have to log in again.

[`web_lab.py`](web_lab.py) is the small workbench behind all this: a web server that only listens on your own computer, and a tiny browser. You don't need to read it. After D3, its first half makes a good read.

## Want more?

* **Build a real website:** the [Django Girls tutorial](https://tutorial.djangogirls.org/en/) takes you from nothing to a blog that's online, with Django, a big framework for Python. It does much of what you built here by hand: escaping, tokens, sessions, `?` in SQL. You'll recognize it all.
* **More practice apps with holes on purpose:** [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/) is a modern shop with many challenges, and [bWAPP](http://www.itsecgames.com/) is an older collection. Run them on your own computer only, and never where others can reach them.
* **Labs in the browser:** the [Web Security Academy](https://portswigger.net/web-security) of PortSwigger is free. Its labs are made for attacks, and each one is your own copy.
* **The list:** the [OWASP Top 10](https://top10.owasp.org/) (2025) names the biggest risks for web apps. You've met A01 (broken access control: D4, D7, D8), A02 (security misconfiguration: D9), A04 (cryptographic failures: D9), A05 (injection: D5 and D6), A07 (authentication failures: D3) and A10 (mishandling of exceptional conditions: D9).

**Mentor checkpoint (suggested):** after D10, go through your report together. Explain one finding as if your mentor were the owner of the shop, and one as if they were the programmer.

## Connects to

* [2f (HTTP)](../course2-networks/2f_http/README.md) showed requests from the outside. D1 is the same from the inside.
* [3e (who are you?)](../course3-securityFoundations/3e_who_are_you/README.md) has the two questions that D3 and D4 turn into code, and [3g (passwords)](../course3-securityFoundations/3g_passwords/README.md) says what D9 builds.
* [trackG](../trackG-sql/README.md) teaches the SQL that D5 attacks and repairs.
* [B3e](../trackB-C/3e_dangerous/README.md) in trackB has the same idea in C: input that becomes a command.
* [course7](../course7-practicalSecurity/README.md) looks at the other side: the logs in which such attacks show up.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
