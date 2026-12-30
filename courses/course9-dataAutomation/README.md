# course9: Data and security automation

[README](../../README.md) › [Courses](../README.md) › **course9: data and security automation**

You can write Python, and you know what an attack looks like in a log. Here the two come together. You read tables and logs, find who is attacking, clean up messy data, and write the report that somebody can act on. At the end, a program of yours does in one second what took you an evening in course7.

**Before you start:** [course5](../course5-pythonFromZero/README.md) (Python) and [course8](../course8-linux/README.md) (Linux and its logs).
**Total time:** about 17–29 hours, spread over many sessions. The long lessons say where a good place for a break is.
**Mentor checkpoint:** after the project (9n), let your mentor read your report, and ask questions like a director.

```mermaid
flowchart LR
    A["9a, 9b<br>tables,<br>groups"] --> B["9c, 9d<br>two logs,<br>two attacks"] --> C["9e, 9f<br>passwords,<br>fraud"] --> D["9g, 9h, 9i<br>pandas, charts,<br>Excel"] --> E["9j<br>messy data"] --> F["9l<br>phishing,<br>measured"] --> G["9m, 9n<br>timeline,<br>report"] --> H["9o<br>assessment"]
    E -.-> K["9k<br>your own data<br>(optional)"]
```

In words: first tables and logs with plain Python, then the tools that everybody uses for bigger ones, then cleaning. After that you measure how good a rule is, and put everything together: the timeline of an incident, and the monthly report. 9k is optional.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 9a | [Reading a CSV, and some statistics](9a_apples/README.md) | `csv`, mean and median, a loop in one line | 45–75 min |
| 9b | [Average and rank](9b_grades/README.md) | groups with a dictionary, sorting by anything | 40–70 min |
| 9p | [Patterns and times](9p_patterns_and_times/README.md) | a given pattern, and times you can sort and group | 45–70 min |
| 9c | [Who's attacking my server?](9c_access_log/README.md) | patterns, times, counting, a threshold | 90–150 min |
| 9d | [The SSH break-in detector](9d_auth_log/README.md) | what was known *before* the login? | 60–100 min |
| 9e | [Leaked passwords](9e_passwords/README.md) | bits, and why a dictionary attack doesn't care | 75–120 min |
| 9f | [Spot the fraud with Benford's law](9f_benford/README.md) | expected against counted, and what a flag means | 50–80 min |
| 9g | [pandas](9g_pandas/README.md) | whole columns at once, `groupby` | 75–120 min |
| 9h | [Charts](9h_charts/README.md) | lines or bars, and honest axes | 50–90 min |
| 9i | [Real Excel files](9i_excel/README.md) | sheets, formulas, formats | 60–100 min |
| 9j | [Cleaning up messy data](9j_cleanup/README.md) | one cleaner per column, and never guessing | 60–95 min |
| 9k | [Your own data](9k_my_data/README.md) (optional) | JSON, and what a service knows about you | 45–75 min |
| 9l | [Phishing triage](9l_phishing/README.md) | rules with points, precision and recall | 75–120 min |
| 9m | [An incident timeline from three logs](9m_timeline/README.md) | three formats, three clocks, one story | 90–150 min |
| 9n | [Project: the monthly security report](9n_monthly_report/README.md) | alarms, false alarms, and a report for a director | 120–240 min |
| 9o | [The assessment](9o_assessment/README.md) | two programs and 18 questions, in two versions | 90–150 min |

## How to work

* **Once, before you start:** the lessons from 9g on use three packages that aren't part of Python. The setup day installed them already. To be sure, run this in the main course folder:
  ```powershell
  py -m pip install -r requirements.txt
  ```
* **The demo first.** Each lesson has a `demo.py` with other data than the exercise. Open the lesson's folder in the terminal, run `py demo.py`, and change something in it.
* **Then `guided.py`,** if there is one: small warm-up functions. The file checks itself, and says `ok`, `not yet` or `todo`. The grader doesn't look at it.
* **Then the exercise.** The output that you should get is at the top of each file. Compare it with yours, then run `py check.py 9c` in the main course folder.
* **Function by function.** Write one, try it, then the next. A program that is wrong in one place is easy to repair.
* **Don't change the data files.** If one of them changed by accident: in GitHub Desktop, right-click it → **Discard changes**.
* **Everything here is made up:** the names, the mails, the passwords and the addresses. Your programs only read files on your own computer.

**Next:** the [later tracks](../README.md#later-tracks), in any order you like.

## Connects to

* **[course5](../course5-pythonFromZero/README.md):** lists, dictionaries, sets, files and `try` are in every lesson here.
* **[course7](../course7-practicalSecurity/README.md):** what you did there by hand, you automate here: 7a and 7b in 9l, 7c in 9e, 7g in 9c and 9d, 7j in 9m, and the report of 7k in 9n.
* **[course8](../course8-linux/README.md):** 9c and 9d ask the questions of 8c and 8k, with Python instead of `grep`. With 8j's cron, your report could write itself.
* **[course3](../course3-securityFoundations/README.md):** 3j's "what's normal here?" is the idea behind 9f and every threshold, and 3k's timeline is 9m.
* **[course6](../course6-git/README.md):** 9n is a piece for your portfolio, so it belongs in a commit. Your real data from 9k doesn't (6j).
* **[trackF (PowerShell)](../trackF-powershell/README.md):** the same jobs with cmdlets. F5's `Group-Object` is 9b, and F6 is 9d on Windows.
* **[trackG (SQL)](../trackG-sql/README.md):** `GROUP BY` is 9b and 9g again, and a `LEFT JOIN` finds what's missing.
* **[trackC (data structures)](../trackC-dataStructures/README.md):** what's inside the lists, sets and dictionaries that you use here, and why a set is so fast (9e).
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
