# D11: The assessment

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D11: the assessment**

**Time:** 90–150 min, in one or two sessions · **Before you start:** all the lessons from [D1](../D1_first_app/README.md) to [D10](../D10_shop/README.md), and ideally a day or more after the last one

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D10: which question do you ask about every input, when you look for holes?
   <details><summary>Answer</summary>Where does it come from, where does it go, and does that place trust it?</details>
2. From D7: what does a CSRF token prove?
   <details><summary>Answer</summary>That the form came from our own page, and was made for this session.</details>
3. From 3l: what do you need before you test somebody else's system?
   <details><summary>Answer</summary>Permission in writing, with a scope that says what's allowed.</details>

## Why it matters
In D10, you had a list of the holes. In real life, nobody gives you one. Here you get an app that you've never seen, and only one hint: there are four.

## You will be able to
- find and repair holes in an app that you don't know
- know which lessons to look at again

## How it works

There are two parts: an app with four holes, and 19 questions about everything from D1 to D9, plus one from an earlier course. There's no time limit, and nothing to lose: a wrong answer only tells you what to reread.

**The rules**
* Try it without the lessons first. Looking something up is fine afterwards; that's what people do at work.
* Test like an honest visitor too. An app that refuses everybody is secure, and useless.
* The targets are the two apps in this folder, on your own computer. Nothing else ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

**Two versions.** Do the files that start with **`a`**, and `quiz_a.txt`. If something doesn't work out, reread the lessons that the grader names, and take the **`b`** version of that part, a day later if you can: another app, same ideas.
Each part counts as passed when either version is right, so you never have to do both.

```mermaid
flowchart LR
    A["version A"] --> Q{"right?"}
    Q -->|"yes"| D["part passed"]
    Q -->|"no"| R["reread the lessons<br>the grader names"] --> V["fix A, or do<br>version B"] --> Q
```

In words: do version A. If a part isn't right, reread the lessons that the grader names, then fix it or do version B of that part.

## Your turn

| | Version A | Version B (for a retake) |
|---|---|---|
| **1. Repair it** (four holes) | [`a_lending.py`](a_lending.py): neighbors share their tools | [`b_rooms.py`](b_rooms.py): a small guest house |
| **2. The questions** | [`quiz_a.txt`](quiz_a.txt) | [`quiz_b.txt`](quiz_b.txt) |

The rules of each app are at the top of its file. Start it in the folder `courses\trackD-webSecurity`:

```powershell
py web_lab.py D11 a_lending --show
```

Repair the file itself. (If you want to look at the original again: `git` has it, or your fork on GitHub.) When you're done, delete the line with `FILLMEIN`. Then check from the main course folder: `py check.py D11`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| "I only find three of the four" | one kind of hole is missing on your list | go through the table in [D10, part 2](../D10_shop/README.md#the-idea), and ask each question for each function |
| the grader says `the app crashed` | an honest visit doesn't work any more | open that page in the browser, and read the terminal |
| the grader names lessons | that part isn't right yet | reread their "The idea", then try again |
| the `b` files still say `FILLMEIN` | nothing is wrong | they're only for a retake |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You repaired four holes. The owner asks: "So now it's secure?" What's an honest answer?

<details><summary>One good answer</summary>These four are closed, and I tested them. I can't promise that there's no fifth: I looked for what I know, for a certain time. So keep the program updated, keep a good log, and have it looked at again when something changes.</details>

## Stop point
🎉 **That's the whole web track.** Show your mentor the report from D10, and the hole that you found the hardest.

## Optional challenge
Write a small app of your own with `web_lab.py`, plant two holes in it, and let your mentor find them. (Not graded.)

---
← [D10: project: a shop with seven holes](../D10_shop/README.md) · Back to **[trackD](../README.md)**
