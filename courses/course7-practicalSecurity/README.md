# course7: Practical beginner cybersecurity

[README](../../README.md) › [Courses](../README.md) › **course7: practical security**

You're the new analyst at the security desk of Harbor Bikes, a small (made-up) bike company. Every lesson starts with a ticket 🎫 from a colleague, and you find the answer: is this link safe? Did somebody change our website? What happened last Wednesday night?

**Before you start:** [course3](../course3-securityFoundations/README.md). No programming is needed, so you can do this course before, after or next to course4 to course6.
**Total time:** about 8–13 hours, spread over several sessions.
**Mentor checkpoint:** after the project (7k), go over your report together.

```mermaid
flowchart LR
    A["7a, 7b<br>links<br>and mails"] --> B["7c, 7d<br>passwords,<br>certificates"] --> C["7e, 7f<br>files: changed?<br>open to whom?"] --> D["7g, 7h<br>logins and<br>the network"] --> E["7i, 7j<br>updates,<br>timelines"] --> F["7k<br>a whole case"] --> G["7l<br>assessment"]
```

In words: first the things that come in from outside, then passwords and certificates, then files, then logs and the network, then deciding what comes first and what happened when. 7k is one case that needs all of it, and 7l checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 7a | [Taking a link apart](7a_links/README.md) | reading who owns a link, five tricks, writing links safely | 30–45 min |
| 7b | [What an email doesn't show you](7b_email_headers/README.md) | headers, spf, dkim and dmarc, dangerous attachments | 35–50 min |
| 7c | [How strong is a password?](7c_passwords/README.md) | length against signs, reuse, rules that work | 30–45 min |
| 7d | [Reading a certificate](7d_certificates/README.md) | names, dates, issuers, and what a warning means | 25–40 min |
| 7e | [Did this file change?](7e_did_it_change/README.md) | a baseline of hashes: changed, new, gone | 35–50 min |
| 7f | [Who can open what?](7f_permissions/README.md) | groups, rights, deny, and 401 against 403 | 35–50 min |
| 7g | [A week of logins](7g_login_log/README.md) | 248 lines, four patterns, one stolen account | 45–70 min |
| 7h | [Watching the network](7h_dns_and_http/README.md) | the Network tab, DNS questions, beacons | 40–60 min |
| 7i | [Which update first?](7i_updates/README.md) | CVE numbers, scores, and what to do first | 30–45 min |
| 7j | [One timeline from three clocks](7j_timeline/README.md) | time zones, wrong clocks, facts and guesses | 35–50 min |
| 7k | [Project: the wrong bank account](7k_project/README.md) | a whole case, from a mail to a report | 75–120 min |
| 7l | [The assessment](7l_assessment/README.md) | a case with new logs, and 17 questions, in two versions | 50–80 min |

## How it works

* Every company, person, mail and log is made up. Never open a link from the exercises.
* You'll use what's already on your PC: a browser, a spreadsheet, and the terminal. There's also a small tool, [`desk.py`](desk.py), that works offline. Type `py desk.py` in this folder to see what it can do.
* Each lesson has a **Try it** part on your *own* computer and accounts. Stay there: looking around on somebody else's needs permission (3l).
* Check a lesson from the main course folder with `py check.py 7a` (change `7a` to the lesson).

**Next course:** [course6: Git](../course6-git/README.md), if you haven't done it yet. After both comes [course8: Linux](../course8-linux/README.md). Or an optional track: [trackE](../trackE-crypto/README.md) shows how encryption works, with a pencil. See the [course list](../README.md).

## Connects to

* **[course3](../course3-securityFoundations/README.md):** the ideas behind everything here. 3f's hashes are a tool in 7e, 3e's two questions are in 7f, and 3k's six steps in 7k.
* **[course2](../course2-networks/README.md):** names (2d) in 7a and 7h, HTTP (2f) in 7h, certificates (2g) in 7d.
* **[trackF (PowerShell)](../trackF-powershell/README.md)** and **[trackG (SQL)](../trackG-sql/README.md):** F6 and G10 find 7g's patterns with a script and with queries. G11 is 7i, in a database.
* **[course904](../course904-pythonExcel/README.md):** p4d reads a login log, p4e compares passwords, and p4l sorts phishing mails, all in Python.
* **[trackE (cryptography)](../trackE-crypto/README.md):** 7c's counting is back in E9.
* **[course6](../course6-git/README.md):** 6l is the crime of 7k again, but with a history that remembers everything.
* **[course8](../course8-linux/README.md)** does 7f and 7g on a Linux server, and **course9** (🚧) lets a program write 7k's report.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
