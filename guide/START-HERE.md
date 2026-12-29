# Start here

[README](../README.md) › **Start here**

Welcome, Milo. This page tells you what to read, in what order, and what to do first.
You don't need any programming or command-line experience. If you can use a web browser and save files, you're ready.

## What this course is

A hands-on cybersecurity course that starts from everyday computer use and climbs, one step at a time,
to the level of a computer-science degree. You learn by doing: you read a short explanation, try things,
then write or fill in something, and a program called the **[grader](../courses/course0-computerFoundations/GLOSSARY.md#grader)**
tells you if it's right.

You'll see technical words you don't know yet. That's expected. The **[Glossary](../courses/course0-computerFoundations/GLOSSARY.md)**
explains them in plain language, and every lesson explains its own new words.

## Read these, in this order

| # | Page | What it's for | Time |
|---|------|---------------|------|
| 1 | **Start here** (this page) | The big picture | 5 min |
| 2 | [Setup](SETUP.md) | Installing the tools. **Do this together with your mentor.** | 1–2 hours, once |
| 3 | [Your editor](EDITOR.md) | The app you'll write and run code in | 20 min |
| 4 | [Checking your work](CHECKING-YOUR-WORK.md) | Running the grader and reading its results | 15 min |
| 5 | [When you're stuck](WHEN-YOU-ARE-STUCK.md) | Working out *what kind* of problem you have, and when to ask | 10 min |
| 6 | [Getting updates](GETTING-UPDATES.md) | Pulling in new lessons when they come out | 10 min, when needed |

Then go to the **[course list](../courses/README.md)** and start the first course that isn't finished.

## Where to read, where to work

* **Read** the lessons on the **[course website](https://meltingscales.github.io/MiloCyberCourse/)**. Point at a word with a dotted underline (or tap it) to see what it means.
  The same pages are in the course folder on your PC, so you can also read them without internet.
* **Do** the exercises on your PC, in VS Code. The website can't see or check your answers; the grader on your PC does that.
  Two shortcuts to know from day one in VS Code: **Ctrl+P** finds a file by its name, and **Ctrl+Shift+F** finds text in all files
  ([more in Your editor](EDITOR.md#3-finding-things-by-name-or-by-the-text-inside)).
  When a lesson links to a file like `answers.txt`, open the copy in your own course folder. The website's link only shows you the blank original.

## How the course is organised

* **The beginner path**, course0 to course9: do these in order. Each one assumes only the ones before it.
  course0 and course1 are ready; the rest are being written (marked 🚧).
* **Parked courses** (folders starting `course90`): older material that still works and is graded,
  and is being split into the beginner path. Only do these if your mentor suggests it.
* **Later tracks** (folders starting `track`): optional advanced topics. Each one opens after a certain beginner course
  (the first three, after course5). Pick the ones that interest you.

## How a lesson works

Every new lesson follows the same pattern, so you always know what comes next:

1. **Before you start**: what you should already know, and links to it.
2. **The idea**: the concept, explained in the lesson itself. You won't have to go and research it to do the exercise.
3. **Demo**: a finished, working example, walked through line by line.
4. **Predict**: guess what some code will do, then check.
5. **Guided practice**: a partly finished exercise that checks itself as you go.
6. **Your turn**: a small exercise of your own, checked by the grader.
7. **Common errors**: the mistakes people usually make in this lesson, and what each error message means.
8. **Time and stop point**: how long it usually takes, and whether this is a good place to stop for the day.

## A good study day

1. **Review** for 5 minutes: `py review.py` asks a few questions from lessons you've finished ([how it works](CHECKING-YOUR-WORK.md#your-daily-review-5-minutes)).
2. **One lesson**, or the rest of the one you started.
3. **Check it** (`py check.py 0a`), then save your work with GitHub Desktop.
4. **Say how it went**: `py feedback.py 0a` asks six quick questions, like how clear the lesson was and where you got stuck. It takes about a minute,
   it isn't graded, and you can skip any question ([how it works](CHECKING-YOUR-WORK.md#tell-us-how-the-lesson-went-1-minute)).

(`0a` is the lesson's short name. Use the one you're working on.)

## Three rules

1. **Stopping is fine.** Every lesson says where a good stopping point is. Use it.
2. **Being stuck is information, not failure.** If a lesson takes more than twice its estimated time, stop and tell your mentor.
   That usually means the course skipped a step, and we want to fix that. `py feedback.py` is for exactly this, even when the lesson isn't finished.
3. **Don't read the answers.** The answers are in a separate repo, `MiloCyberCourse-solutions`, so the grader can compare against them.
   Reading them skips the part where you actually learn.

---

Next: **[Setup →](SETUP.md)**
