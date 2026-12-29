# Checking your work

[README](../README.md) › [Start here](START-HERE.md) › **Checking your work**

The **[grader](../courses/course0-computerFoundations/GLOSSARY.md#grader)** runs your code on test inputs and compares the results with a correct
[reference solution](../courses/course0-computerFoundations/GLOSSARY.md#reference-solution).
It cares about *results*: your code can look completely different from the reference, as long as it gives the same answers.
(File names, and the function names a lesson asks for, do have to match exactly, because that's how the grader finds your work.)

**Time:** about 15 minutes.

## On your PC (fast, do this often)

In the VS Code terminal (**Ctrl+\`**), from the course folder:

```powershell
py check.py 0a         # check one lesson (here: 0a)
py check.py 0a 0b      # check several lessons
py check.py course1    # check one course
py check.py            # check everything, and see your progress map
```

Each lesson tells you its exact command. `check.py` is a short way to run the grader, which is called pytest.
You may see `py -m pytest -k test_0a` in older pages and in the `answers.txt` files: it does the same job.
(On a Mac or Linux, type `python3` instead of `py`.)

## On GitHub (automatic, every time you upload)

1. In GitHub Desktop, your changed files appear on the left. Type a short summary of what you did, click **Commit to main**, then **Push origin**.
   ("Commit" saves a snapshot; "push" uploads it. Course6 explains both properly.)
2. On GitHub, open your copy of the course → **Actions** tab → the newest run → **Summary**. The results table is there.

Your PC and GitHub run the same grader, so you normally only need GitHub to back up your work.
The exceptions are lessons marked SKIP on your PC (below): GitHub can grade those.

## Your answers as a web page

Want to reread your answers, print them, or show them to your mentor? GitHub makes a page with your XP, badges and skill tree, and every question
you've answered: your answer, and whether it was right (with a hint if it wasn't). It's updated each time you push.

1. Push your work, then wait until the newest run on the **Actions** tab is finished (a few minutes).
2. Open your copy of the course on GitHub. On the right side of its main page, click **Releases**, then **My answers**.
   (Or open the finished run: its **Summary** has a **Download your answers** link.)
3. Under **Assets**, click **my-answers.html**. Your browser downloads it.
4. Open the file from your Downloads folder. It works without internet.

```mermaid
flowchart LR
    P["You push<br>your work"] --> G["GitHub runs<br>the grader"] --> R["Release: My answers"] --> D["You download<br>my-answers.html"]
```

In words: every push makes GitHub grade your work and replace the page in the release called "My answers". You download it from there.

You can also make the page on your PC, without GitHub: `py check.py --report=my-answers.html`, then open the file from the course folder.
That one also counts the XP from your daily reviews, which GitHub can't see.

**Good to know:** your copy of the course is public, so anyone can see this page, just like the answer files themselves.
Don't write passwords or private things in your answers.

**No "My answers" release?** Look at the newest run on the **Actions** tab. If there are no runs at all, GitHub has Actions switched off for your copy:
click the green button on that tab to turn it on, then push again. If the run has a red ✗ at `publish-answers`, show it to your mentor.

## Reading the results table

The grader ends with a table like this:

```
| Course               | Item | Title         | Test                  | Status | Details / hint                         |
|----------------------|------|---------------|-----------------------|--------|----------------------------------------|
| course9-dataAutomatio| 9a   | apple stats   | test_9a_stats         | PASS   |                                        |
| course5-pythonFromZe~| 5u   | slots: payout | test_5u_payout        | FAIL   | payout(['SEVEN', ...], 1) should be 50 |
| trackB-C             | B3d  | qsort 1M ...  | test_B3d_sort         | TODO   | FILLMEIN left: sort.c does not compile |
```

Read it left to right: which course, which lesson (**Item**), what was checked (**Title**), the result (**Status**), and a hint.

| Status | What it means | What to do |
|--------|---------------|------------|
| **PASS** | Your result matches the reference. | Nothing. Well done. |
| **TODO** | The file still contains `FILLMEIN`, so you haven't finished it yet. TODO never counts as a failure. | Carry on with the lesson. |
| **FAIL** | You've finished (no `FILLMEIN` left), but a result is wrong. | Read the hint in the last column: it usually says which input gave the wrong answer. |
| **MISSING** | A file the lesson needs isn't there. The hint says what it found instead: a near-miss name, wrong capital letters, the file in another folder, or how to get a deleted file back. | Follow the hint. |
| **SKIP** | This PC can't run that check (for example, it needs a tool you don't have). | Nothing. GitHub will grade it when you push. |

A FAIL can mean several different things: a typo, a wrong folder, a setup problem, or a real misunderstanding.
When the grader can tell which, the hint starts with a label:

| Hint starts with | What it means | What to do |
|------------------|---------------|------------|
| **SETUP:** | Something is missing from your computer, such as a Python package. It isn't your work. | Do what the hint says, or run the setup check: `py scripts\check_setup.py` |
| **SYNTAX:** | Python can't read your file at all, so nothing else could be checked. The hint gives the line. | Fix that line first: look for a missing `:`, `)` or quote. Then check again. |
| **tip: do 0c first.** | This lesson builds on an earlier one you haven't finished. | Finish the earlier lesson, then come back. |

Without a label, it's a wrong answer: the hint says what was expected.
[When you're stuck](WHEN-YOU-ARE-STUCK.md) helps with the rest.

## Hints, one step at a time

Stuck on a question? Ask for a hint. The next time you ask, you get a little more:

```powershell
py check.py 0b --hint       # a hint for one answer that isn't right yet
py check.py 0b q2 --hint    # the same, for question q2
```

```mermaid
flowchart LR
    A["1. a nudge"] --> B["2. where to look<br>in the lesson"] --> C["3. a piece<br>of the answer"] --> D["4. the answer,<br>only if you type yes"]
```

In words: first a nudge, then the part of the lesson that explains it, then a piece of the answer, and at last the answer itself. That one only comes after you type `yes`.

* Try again after each hint. You remember what you worked out yourself much better.
* Using hints costs no XP. The course remembers which ones you used, only on this PC (in `.milo`), so you can try those lessons again some other day.
  They're also in the text that `py feedback.py --export` makes, because they show us which question needs a better explanation.
* An assessment stops after hint 2: its other version is there for a second try.
* Hints are for lessons with questions. For programs that you write, the last column of the table is the hint.

When something is wrong, the grader also prints **WHAT NOW**: where the usual mistakes of that lesson are explained, and how to try again.

**Start a file over:** in GitHub Desktop, right-click the file in the list on the left and choose **Discard changes**. It goes back to your last commit.
Did you already commit it? Then type over your answers, or ask your mentor.

## Your progress map

When you check **everything** (`py check.py`, with no lesson after it), the grader ends with your skill tree: the beginner path from top to bottom, and the optional branches that open along the way:

```
Your skill tree (+- is an optional branch):
  course0      #####.......  3/7     Computer foundations
  course1      ............  0/8     Terminal and filesystem foundations  (after course0)
  +- trackF    ............  0/9     PowerShell for Windows: everyday automation  (after course1)
  course2      ............  0/13    How the internet and networks work  (after course1)

You are here: 0d  Processes   (courses/course0-computerFoundations/README.md)
  usually takes 20-30 min. Check it with:  py check.py 0d
Next mentor checkpoint: at the end of course1 (After terminal foundations)
  To prepare for it:  py review.py --checkpoint terminal
```

It tells you which lesson is next, how long it usually takes, and when to meet your mentor. On GitHub it's in the run's **Summary** too.
If a lesson fails and an earlier lesson it builds on isn't done yet, the hint starts with **tip: do 0c first**.

## XP, levels and badges

After every check you also see your points:

```
+30 XP
New badge: Not fooled - Spot a disguised file (0b) and a fake process (0d)
Beginner  120 XP  ######..............  280 XP to Apprentice
```

* **XP** comes from passing a lesson (longer lessons give more) and from remembering things in the daily review after longer and longer gaps.
* **Badges** mark milestones, like your first script. The grader shows the next one to aim for; [achievements.toml](../achievements.toml) lists them all.
* There are no streaks and no points for speed. Taking a break costs nothing, and you never lose XP or a badge.
  Doing the same lesson again gives nothing extra, so there's no reason to.
* Sometimes a lesson gets a new name and new parts. Your XP and reviews stay. It's shown as "done before", and it's open again until you've done the new parts.

**Side quests** are small extras, like trying one lesson of an optional track. You see one suggestion a week, for example after your daily review. They give no XP and have no deadline: skip them if you like.

## Your daily review (5 minutes)

New ideas fade unless you bring them back. So when a lesson passes, its "Remember?" questions join your **review**.
At the start of a study day, run:

```powershell
py review.py
```

```mermaid
flowchart LR
    P["A lesson passes"] --> Q["Its questions<br>join the review"]
    Q --> R{"Did you<br>remember?"}
    R -->|"yes"| L["Wait longer:<br>1, 3, 7, 14, 30,<br>60, then 90 days"]
    R -->|"partly, or<br>with a hint"| S["Wait a bit less<br>than last time"]
    R -->|"no"| T["See it again<br>tomorrow"]
    L --> R
    S --> R
    T --> R
```

In words: it asks up to 7 questions. Answer from memory, look at the course's answer, and say honestly whether you had it.
What you remember comes back after longer and longer gaps; what you forgot comes back tomorrow. Type `h` for a hint or `q` to stop.

* **The questions grow with you.** At first you only have to remember. After a few weeks you explain it to an imaginary colleague, with your own example. After a month or more you get a quiz question about the same lesson.
* It isn't graded, and nobody else sees it. A wrong answer just means that question needs another visit.
* Missed a day, or a month? Nothing is lost, and you still get at most 7 questions a day.
* `py review.py --status` shows what's due, which lessons are worth rereading, and how far you've come with each idea (below).
* Your history is only on this PC, in the hidden folder `.milo`. To keep a copy somewhere else: `py review.py --backup D:\my-review.json`.

## Once a week: a mixed lab (10 minutes)

In a lesson, you know what the questions are about. In real work, you don't. So once you've finished a course, try this now and then:

```powershell
py review.py --mixed
```

It asks about 10 questions from all the courses you've finished, mixed up. Type the letter of your answer, `?` if you don't know, or `q` to stop.
At the end you see a result for each course, and which lessons are worth rereading. It isn't graded and changes nothing in your XP. You can do it again whenever you like: you get other questions first.

## Before you meet your mentor

After some courses there's a **checkpoint**: you and your mentor look at how it's going. Prepare for it with questions from every course up to there:

```powershell
py review.py --checkpoint             # the names of the checkpoints
py review.py --checkpoint terminal    # the review for one of them
```

Show the result to your mentor. It's no exam: it helps you both to see what to talk about. Your mentor then asks you to explain a few things, and saves a **sign-off** on your PC with `py mentor.py`.

## How far have you come?

`py review.py --status` lists the big ideas of the course by level. So does your [answers page](#your-answers-as-a-web-page), when you make it on your PC.

```mermaid
flowchart LR
    A["Recognition<br>you passed the<br>lesson's quiz"] --> B["Recall<br>you remembered it<br>on a later day"] --> C["Application<br>you used it again in<br>another lesson, without a hint"] --> D["Transfer<br>you used it in a project<br>or assessment, and your<br>mentor signed it off"]
```

In words: first you recognize an idea in a quiz. Then you remember it days later. Then you use it in another lesson without a hint. In the end you use it on a new problem, and your mentor agrees.

It's an estimate, to show you where you are. Nobody expects every idea at the last level, and you can skip a level: using an idea counts, even if you haven't reviewed it yet.

## Tell us how the lesson went (1 minute)

The course is still being improved, and you're the best person to say what doesn't work. After a lesson, or when you give up on one, run:

```powershell
py feedback.py 0a
```

It asks six questions: how clear the lesson was, how difficult, what made it challenging, where you got stuck, what would have helped, and whether you could finish on your own.
Type a number or a few words. Press Enter to skip a question, or type `q` to stop.

* It isn't graded and doesn't change your XP. "This confused me" is the most useful thing you can write.
* It's saved only on this PC, in the hidden folder `.milo`. **Nobody sees it until you send it**: run `py feedback.py --export`, then copy the text into a message to your mentor.
* Leave out passwords, work or client information, and private details.

## One more warning you might see

On your PC, the grader also warns about files that exist but that you never committed.
GitHub only sees what you commit and push, so commit them (GitHub Desktop lists them on the left).

---

← [Your editor](EDITOR.md) · Next: **[When you're stuck →](WHEN-YOU-ARE-STUCK.md)**
