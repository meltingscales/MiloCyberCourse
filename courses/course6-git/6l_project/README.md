# 6l: Project: who changed the payment page?

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6l: project: who changed the payment page?**

**Time:** 60–100 min · **Before you start:** [6k: SSH keys](../6k_ssh_keys/README.md)

**Ready?** Can you undo one commit, and solve a conflict? If not, reread [6e](../6e_undo/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6c: where does the name in a commit come from?
   <details><summary>Answer</summary>From <code>git config</code>: you type it yourself, and Git believes it.</details>
2. From 6f: how do you get the work of a branch into main?
   <details><summary>Answer</summary>Go to main, and merge the branch.</details>
3. From 3k: what comes first, containing or removing the cause?
   <details><summary>Answer</summary>Containing: stop it from getting worse.</details>

## Why it matters
A changed bank account on a payment page is a real and expensive attack. In 7k you see it from the side of the mail and the logs. Here you have something better: a history that remembers everything.

## You will be able to
- investigate a change in a repository
- repair it without losing the work of others, or the evidence
- write a report about it

## The idea

> 🎫 **From Pia, finance, 19 November, 09:10:** "Three customers say that they paid, and we got nothing. The webshop is in Git. Can you look?"

You know every command that you need. This is the way to work:

```mermaid
flowchart LR
    A["<b>1. which file?</b><br>where would you<br>change this?"] --> B["<b>2. which commit?</b><br>git log -- file<br>git show"] --> C["<b>3. what else?</b><br>all files of<br>that commit"] --> D["<b>4. repair</b><br>on a branch,<br>then merge"] --> E["<b>5. report</b><br>facts, and what<br>you don't know"]
```

In words: think of the file that matters, find the commit that changed it, look what *else* that commit did, repair it on a branch, and write down what you know.

Some commands from earlier lessons, now for an investigation:

| Question | Command |
|---|---|
| Which commits touched this file? | `git log --oneline -- menu.txt` |
| What did this commit do, and to which files? | `git show 9f2c41a` and `git show --stat 9f2c41a` |
| All commits by one name | `git log --author=Kim` |
| Who wrote each line? (new) | `git blame menu.txt` |

`git blame` shows, for every line, the last commit that changed it. In spite of its name, it doesn't tell you who's guilty.

**A name isn't proof.** A commit says "Kim" because somebody typed `Kim` in Git's settings (6c). To be sure who made a commit, it needs a signature with a key (6k). GitHub shows **Verified** next to those.

## More examples

A warm-up with another small repository, if you'd like one before the webshop. It has one file, `heating.txt`, and one question: "The server room is far too warm. Since when is it set to 28 degrees?"

**1. From the file to its commits.** `git log --oneline -- heating.txt`:

```
9d150b2 Begin each line with a capital
c67a2de Add the cellar
f86fd6a Write down the temperatures
```

Three candidates, and not one message about the server room. So the messages don't help. You have to look into the commits.

**2. What does blame say?** `git blame heating.txt`:

```
9d150b2 (Lin 2026-05-20 09:30:00 +0200 1) Server room: 28 degrees
9d150b2 (Lin 2026-05-20 09:30:00 +0200 2) Offices: 21 degrees
9d150b2 (Lin 2026-05-20 09:30:00 +0200 3) Cellar: 15 degrees
```

From left to right: the commit, who, when, the line number, the line. So it was Lin? Look at that commit with `git show 9d150b2`:

```diff
-server room: 28 degrees
-offices: 21 degrees
-cellar: 15 degrees
+Server room: 28 degrees
+Offices: 21 degrees
+Cellar: 15 degrees
```

The 28 was there *before*. Lin only made the first letters big. Blame names the **last** person who touched a line, not the one who put the number in.

**3. Facts and guesses.** Before you write a report, sort your sentences:

| Sentence | Fact or guess? |
|---|---|
| "Commit 9d150b2 changed three lines." | fact: `git show` shows it |
| "Its author is given as Lin." | fact, and worded with care |
| "Lin was careless." | a guess about a person. It doesn't belong in a report |

**4. Now you.** Here's `git show c67a2de`, a little shortened. Answer the question about the server room, in one or two sentences for a report.

```diff
Author: Theo <theo@example.com>
Date:   Tue May 12 14:05:00 2026 +0200

    Add the cellar

-server room: 18 degrees
+server room: 28 degrees
 offices: 21 degrees
+cellar: 15 degrees
```

<details><summary>Answer</summary>

"Since 12 May, 14:05. Commit c67a2de, with Theo given as the author, added the cellar and also changed the server room from 18 to 28 degrees. The message doesn't mention that second change, so we don't know yet whether it was a typing mistake." Then you ask Theo.

</details>

## Try it

From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6l`, and go there with the `cd` line that you see. Then get an overview, before you look for anything:

```powershell
git log --oneline
ls
git log --stat
```

**You should see** nine commits by five people, or so it seems. (`q` to leave a long list.)

## Your turn

**Part 1: investigate.** Answer q1 to q9 in [`answers.txt`](answers.txt). Don't change anything yet.

**Part 2: repair.**

1. Make a branch for it, for example `repair-payment`.
2. Undo the bad commit: `git revert --no-edit` and its id. Omar changed the same page later, so you'll get a conflict. Solve it (6g): the right account, *and* Omar's new name. Then `git add` the files, and `git commit -m "..."`. (The revert also brings back the old spelling on the size page. That's fine: you can correct it in a commit of its own.)
3. Go back to main, and merge your branch: `git merge --no-ff --no-edit repair-payment`. (`--no-ff` always makes a merge commit, so everybody can see later that this was a repair.)

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

**Part 3: think.** The last questions. Save, then check from the main course folder: `py check.py 6l`.

**For your portfolio (not graded).** Make a repository of your own on github.com (**New repository**, public, with a README). Clone it, and write a report of one page as `webshop-investigation.md`:

> * **What happened,** in three sentences that Pia understands
> * **Timeline:** time, fact, and which commit shows it
> * **What we did,** and what customers have to know
> * **What we don't know:** who really made the commit, and how they could push
> * **What has to change:** for example, no push to main without a second reader

Harbor Bikes doesn't exist, so you can show it to anybody. Commit it in a few steps, with messages that you're proud of: the history is part of your portfolio too. **Bring it to your mentor.**

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the revert says `CONFLICT` | Omar changed the line next to it | that's expected: part 2, step 2 |
| `help.txt` is still there | you repaired only `pay.txt` by hand | `git rm help.txt`, and commit it on your branch |
| Omar's new name is gone | you took one whole side of the conflict | keep his line, and correct the account |

## Explain it back
A colleague says: "Sam did it, it's in the log." What do you answer?

<details><summary>One good answer</summary>The log says that somebody used Sam's name. Everybody can type that. The mail address is different from Sam's other commits, and it was three in the morning. So first we ask Sam, in person, and look who was logged in when it was pushed.</details>

## Stop point
✅ Good place to stop, or carry on with [6m: the assessment](../6m_assessment/README.md).

## Optional challenge
Do [7k](../../course7-practicalSecurity/7k_project/README.md) too, if you haven't yet: the same crime, but without a history that helps you. What was harder? (Not graded.)

---
← [6k: SSH keys](../6k_ssh_keys/README.md) · Next: **[6m: the assessment →](../6m_assessment/README.md)**
