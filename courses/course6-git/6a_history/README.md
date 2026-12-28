# 6a: Why version control

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6a: why version control**

**Time:** 25–40 min · **Before you start:** [course3: security foundations](../../course3-securityFoundations/README.md)

**Ready?** Can you rename and copy a file from the terminal? If not, reread [1d](../../course1-terminal/1d_build/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1d: what's the difference between <code>cp</code> and <code>mv</code>?
   <details><summary>Answer</summary><code>cp</code> leaves the original where it was, <code>mv</code> doesn't.</details>
2. From 3k: which question does a timeline answer?
   <details><summary>Answer</summary>What happened when, with only facts.</details>
3. From 3f: what's special about a hash?
   <details><summary>Answer</summary>The same data always gives the same hash, and the smallest change gives a completely different one.</details>

## Why it matters
Who changed this, when, and why? A company asks that about its website, its firewall rules and its programs. Git can answer it for every single line. It's also how this course gets to your PC.

## You will be able to
- say which problem version control solves
- read the history of a project in GitHub Desktop
- find who changed something, and when

## New words
- **[repository](../../course0-computerFoundations/GLOSSARY.md#repository)**: a folder with its whole history. Short: repo.
- **[commit](../../course0-computerFoundations/GLOSSARY.md#commit)**: one saved step in that history, with who, when and why.
- **[Git](../../course0-computerFoundations/GLOSSARY.md#git)**: the program that keeps the history.

## The idea

**1. The problem.** You know this folder:

```
plan.docx
plan_v2.docx
plan_v2_final.docx
plan_v2_final_REALLY.docx
```

Which one is right? What's the difference between two of them? Who made it, and why? The names can't tell you. With two people in the same folder it gets worse: whoever saves last wins.

**2. The solution: a history.** With **Git** there's only one `plan.txt`. Each time something is finished, you save a step: a **commit**. It holds the state of all files, and also **who**, **when** and **why**.

```mermaid
flowchart LR
    A["<b>c1</b><br>Kim, Monday<br>Write the plan"] --> B["<b>c2</b><br>Alex, Tuesday<br>Add the costs"] --> C["<b>c3</b><br>Kim, Friday<br>Move the date, the hall is full"]
```

In words: three commits in a row. Each one knows its author, its day and its reason. You can look at the project as it was at any of them.

Real commits aren't called c1 and c2. Their **id** is a hash (3f), like `9f2c41a`: it's calculated from everything in the commit. (The full id has 40 characters, and the first 7 are nearly always enough.) So nobody can quietly change an old commit: its id would change too.

**3. Where is it?** A folder with a history is a **repository**, or repo. The history is in a hidden folder called `.git`, inside the project's own folder. No internet needed. If you delete `.git`, your files stay and the history is gone, so leave it alone.

This course is a repository too. Every lesson that you finished and committed is a step in it.

## Try it

Make the practice folder. From the main course folder:

```powershell
cd courses\course6-git
py git_lab.py start 6a
```

The last lines tell you where it is. Go there with the `cd` line that you see.

Now look at it in **GitHub Desktop**: **File → Add local repository…**, choose the folder `handbook` (inside `git-practice\6a`, next to your course folder), and click **Add repository**. Open the tab **History**.

**You should see** a list of commits, the newest at the top. Click one: in the middle you see which files changed, and on the right which lines. Red with `-` is how it was, green with `+` is how it became.

You can't break anything here: looking changes nothing.

## Your turn

Find the answers in the history of the handbook, and write them in [`answers.txt`](answers.txt). Save, then check from the main course folder: `py check.py 6a`.

When you're done, go back to your course in GitHub Desktop: click **Current repository** (top left) and choose **MiloCyberCourse**.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| GitHub Desktop says "this directory does not appear to be a Git repository" | you chose the folder around it | choose `handbook`, and not `6a` |
| your own lessons are gone from GitHub Desktop | it shows another repository now | top left, **Current repository** |
| `py git_lab.py` can't be found | your terminal is in another folder | `cd courses\course6-git` from the main course folder |

## Explain it back
A colleague says: "I make a copy of the folder every Friday, so I don't need Git." What does the copy not tell you?

<details><summary>One good answer</summary>Who changed what, on which day, and why. And everything between two Fridays is missing. A copy is a good backup (3i), but it isn't a history.</details>

## Stop point
✅ Good place to stop, or carry on with [6b: commits with buttons](../6b_commits/README.md).

## Optional challenge
Open **History** in your own copy of this course. What was your very first commit? (Not graded.)

---
← [course6](../README.md) · Next: **[6b: commits with buttons →](../6b_commits/README.md)**
