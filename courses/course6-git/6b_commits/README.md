# 6b: Commits with buttons

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6b: commits with buttons**

**Time:** 35–50 min · **Before you start:** [6a: why version control](../6a_history/README.md)

**Ready?** Can you find a commit in the History tab of GitHub Desktop? If not, reread [6a](../6a_history/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6a: what three things does a commit tell you, besides what changed?
   <details><summary>Answer</summary>Who, when, and why (the message).</details>
2. From 3i: what's the 3-2-1 rule?
   <details><summary>Answer</summary>Three copies, on two kinds of storage, one of them somewhere else.</details>
3. From 0c: is a file that you just saved local or remote?
   <details><summary>Answer</summary>Local: it's on your own disk.</details>

## Why it matters
A year from now, a commit called "update" helps nobody. Two minutes of care now saves an afternoon of searching later, and that somebody searching is usually you.

## You will be able to
- choose what goes into a commit, and what doesn't
- write a message that helps
- say what saving, committing and pushing each do

## New words
- **[staging area](../../course0-computerFoundations/GLOSSARY.md#staging-area)**: the list of what will be in the next commit.
- **[push](../../course0-computerFoundations/GLOSSARY.md#push)**: sending your commits to the server.

## The idea

**1. Saving isn't committing.** `Ctrl+S` puts a file on your disk, over the old version. A commit puts a step in the history. What you saved but never committed, Git can't bring back.

**2. Three places.** There's a place in between, and that's what confuses most people at first:

![Three boxes: your folder, the staging area, and the history. A checkbox brings a file from the first to the second, and the button Commit brings it to the third](three-places.svg)

In words: you change files in your **folder**. You choose what belongs in the next commit: the **staging area**. In GitHub Desktop that's the checkbox next to each file. Then you commit, and it's in the **history**.

It's like sending a parcel. Your desk is full of things (folder). You put some of them in a box (staging area). Then you close the box and write on it what's inside (commit).

**3. A good commit** is one change that you can explain in one sentence. Three files that belong together: one commit. Two different things: two commits. Then you can undo one of them later without the other.

The message says what, and if it isn't obvious, why:

| Not helpful | Helpful |
|---|---|
| `update` | `Correct the phone number of the workshop` |
| `changes 2` | `Close at 16:00 in winter, it gets dark early` |

**4. Two buttons to know.** **Push origin** sends your commits to GitHub. Before that, they're only on this PC. **Discard changes** (right-click a file) throws away what you did since the last commit. Git never saw that work, so it's really gone.

## More examples

If you're still unsure what belongs in one commit, these cases help.

**1. Four changed files, how many commits?** A small museum. You worked for an hour, and the tab Changes shows:

| File | What you did |
|---|---|
| `tickets.txt` | groups pay less |
| `poster.txt` | "groups pay less" is on the poster too |
| `cafe.txt` | corrected a spelling mistake |
| `ideas.txt` | half a sentence, not finished |

Two commits. First check `tickets.txt` and `poster.txt`: *Groups of 10 pay less, schools asked for it*. Then `cafe.txt` alone: *Correct the spelling of cappuccino*. `ideas.txt` stays unchecked until it's something. It isn't lost: it's still in your folder.

**2. Which versions does Git know?** One file, one morning:

| Time | What you do | Known to Git |
|---|---|---|
| 9:00 | write, save, commit | yes |
| 9:30 | change, save | no |
| 10:00 | change, save | no |
| 10:30 | change, save, commit | yes |

There are two versions in the history: 9:00 and 10:30. What you had at 9:30 and at 10:00 was on the disk, and each save wrote over it.

**3. Look at the list, and not only at your own file.** You changed `price-list.txt`, and the tab Changes shows *two* files: that one, and `customers.csv`. You exported it this morning for something else and forgot it. GitHub Desktop checks new files by itself. One click on **Commit** and **Push** would send your customer list to a server. That's why the look at the checkboxes comes first, every time.

**4. Now you.** A colleague's commit has the message `Correct the phone number and start the page about autumn and new prices`. Which word tells you that something is wrong, and what will be hard later?

<details><summary>Answer</summary>

The word *and*, twice. These are three changes in one commit. If the new prices turn out to be wrong, you can't undo them without losing the right phone number and the autumn page. It should have been three commits.

</details>

## Try it

Make the practice folder. From the main course folder:

```powershell
cd courses\course6-git
py git_lab.py start 6b
```

The last lines tell you where it is. Go there with the `cd` line that you see, and add the folder `shop` in GitHub Desktop (**File → Add local repository…**).

Open the tab **Changes**. **You should see** `private.txt` with a checkbox. It's there because the file is in the folder and Git doesn't know it yet.

Click the checkbox off and on again. That's all that staging is.

## Your turn

Mia asks for two things. Make **two commits**, one for each:

1. The helmet costs `42` now. Open `prices.txt` (right-click it in GitHub Desktop, or open the folder in VS Code), change the line to `helmet 42`, and save. Commit it.
2. Customers ask how to return things. Make a new file `returns.txt` in the folder `shop`, with one sentence in it. Commit it.

`private.txt` is about a birthday present, and it must not be in any commit. **Look at the checkboxes before you click Commit to main.** There's no server here, so you don't push.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code. Your terminal has to be in the folder `shop` for that.

Then answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 6b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `private.txt` is in your commit | the checkbox was still on | start over: `py git_lab.py again 6b` (in `courses\course6-git`). Your old folder is kept |
| the button Commit is grey | there's no summary yet, or nothing is checked | write a message, and check a file |
| GitHub Desktop offers **Publish repository** | this practice repo isn't on GitHub | don't: it's only for practice |

## Explain it back
Why is there a staging area at all? Why doesn't Git just commit everything?

<details><summary>One good answer</summary>Because your folder is often a mess: two half-finished things and a private note. The staging area lets you pick what belongs together, and leave out the rest.</details>

## Stop point
✅ Good place to stop, or carry on with [6c: commits by typing](../6c_command_line/README.md).

## Optional challenge
Look at your last five commits in this course. Would you understand the messages in a year? (Not graded.)

---
← [6a: why version control](../6a_history/README.md) · Next: **[6c: commits by typing →](../6c_command_line/README.md)**
