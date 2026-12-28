# 8o: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8o: the assessment**

**Time:** 60–100 min · **Before you start:** [8n: project: somebody was on the server](../8n_project/README.md), and ideally a day or more after it

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8n: why isn't it enough to change the password after a break-in?
   <details><summary>Answer</summary>The attacker may have built other ways back: an account, a key, a scheduled task.</details>
2. From 8h: why do you write <code>"$NAME"</code> with quotes?
   <details><summary>Answer</summary>The value could have a space in it, and then the shell would see two names.</details>
3. From 6j: what do you do first when a secret has leaked?
   <details><summary>Answer</summary>Change it, so the leaked one is worthless.</details>

## Why it matters
You started this course with a black window and a `$`. Now you find your way on a server that you've never seen. This page shows how much of it has stuck.

## You will be able to
- use everything from this course on new questions
- know which lessons to look at again

## How it works

There are 18 questions about everything from 8a to 8n (and one or two older ones), and a server with a few problems. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

* Try it without the lessons first. `man` and `--help` are allowed: that's how everybody works. Trying a command in your Ubuntu is fine too.
* There are **two versions**. Do version A: `quiz_a.txt` and `case_a.txt`. If a part doesn't work out, reread the lessons the grader names, and do version B of that part, a day later if you can.
* Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

1. **The questions:** [`quiz_a.txt`](quiz_a.txt). (For a retake: [`quiz_b.txt`](quiz_b.txt).)
2. **The case.** In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8o-a`, and go there with the `cd` line that you see. It's a copy of a server's disk, as in 8n. First answer c1 to c4 in [`case_a.txt`](case_a.txt). Then repair three things:
   * Somebody left a scheduled task that doesn't belong there. The nightly backup has to stay.
   * SSH should only accept keys.
   * There's a file that everybody can change. Afterwards, the owner may read and change it, the group may read it, and others nothing.

   The log is evidence. Check with `../check`, and write the code in `case_a.txt`. (For a retake: `start 8o-b` and [`case_b.txt`](case_b.txt).)

Save, then check in PowerShell, from the main course folder: `py check.py 8o`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the grader names a lesson | that part isn't right yet | reread that lesson's "The idea", then try again |
| the B files still say `FILLMEIN` | nothing is wrong | they're only for a retake |
| you made a mess of the server | that happens to everybody | `python3 linux_lab.py again 8o-a` |

## Explain it back
Somebody gives you a login for a Linux server that you've never seen. What are your first five commands?

<details><summary>One good answer</summary>There's no single right answer. Good ones: <code>whoami</code> and <code>id</code> (who am I here?), <code>cat /etc/os-release</code>, <code>ss -tln</code> (what's open?), <code>ps aux</code> (what runs?), and a look in <code>/var/log</code>.</details>

## Stop point
🎉 **That's course8.** Show your mentor your report from 8n, and find a file, a process and a login together on a machine that you don't know. course9 (data and automation) is being written (🚧).

## Optional challenge
Explain to somebody why `chmod 777` is a bad idea, without the word "permission". (Not graded.)

---
← [8n: project: somebody was on the server](../8n_project/README.md) · Back to **[course8](../README.md)**
