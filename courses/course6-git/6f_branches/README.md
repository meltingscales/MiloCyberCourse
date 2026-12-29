# 6f: Branches and merging

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6f: branches and merging**

**Time:** 40–60 min · **Before you start:** [6e: undoing things](../6e_undo/README.md)

**Ready?** Can you make a commit in the terminal? If not, reread [6c](../6c_command_line/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6e: what does <code>git revert</code> do?
   <details><summary>Answer</summary>It makes a new commit that does the opposite of an old one.</details>
2. From 6c: which command shows which branch you're on?
   <details><summary>Answer</summary><code>git status</code>, in its first line.</details>
3. From 3d: why do you want several layers of protection?
   <details><summary>Answer</summary>If one fails, the next one still holds.</details>

## Why it matters
You want to try something, and the website has to keep working meanwhile. A branch gives you your own copy of the project in one second, and throwing it away costs nothing.

## You will be able to
- make a branch and switch between branches
- merge a branch into main
- read a picture of a history with branches

## New words
- **[branch](../../course0-computerFoundations/GLOSSARY.md#branch)**: a line of commits with a name. The usual first one is called main.
- **[merge](../../course0-computerFoundations/GLOSSARY.md#merge)**: bringing the work of one branch into another.
- **[HEAD](../../course0-computerFoundations/GLOSSARY.md#head)**: where you are now in the history.

## The idea

**1. A second line.** Until now, your history was one row of commits. A **branch** is a second row that starts at one of them:

```mermaid
gitGraph
    commit id: "Start"
    commit id: "Add a menu"
    branch new-colors
    commit id: "Try blue"
    commit id: "Try green"
    checkout main
    commit id: "Fix the date"
    merge new-colors
```

In words: after "Add a menu", the branch `new-colors` gets two commits of its own. Meanwhile, main gets "Fix the date". At the end, both lines come together again.

`main` is only the name of the first branch. It's what everybody uses, so it should always work. You try things on a branch. If it's nothing, you delete the branch, and main never knew.

**HEAD** is "you are here" on the map: the commit that your folder shows now.

**2. Make one, and switch.**

```powershell
git switch -c new-colors     # make it (-c is "create"), and go there
git switch main              # back to main
git branch                   # which branches are there? The * is yours
```

When you switch, **the files in your folder change.** On main there's no blue; on `new-colors` there is. Nothing is lost: Git puts the right version there. Commit before you switch, so nothing half-finished comes along.

(In older texts you'll see `git checkout -b new-colors`. It does the same.)

**3. Merge: bring it home.** Go to the branch that should *get* the work, and name the other one:

```powershell
git switch main
git merge new-colors
git branch -d new-colors     # clean up: the commits are in main now
```

Two things can happen:

* Main has nothing new. Then Git only moves the name `main` forward: a **fast-forward**. There's no extra commit.
* Both sides have new commits. Then Git makes a **merge commit** with *two* parents. For its message it opens an editor; `git merge --no-edit new-colors` skips that.

## More examples

Some optional pictures from a practice repository, with what Git really printed.

**1. A file that comes and goes.** On the branch `map`, you commit a new file `map.txt`. Then you type `git switch main` and look in the folder: `map.txt` isn't there. `git switch map`: there it is again. Nobody deleted anything. The folder shows the branch that you're on, and main has never heard of this file.

**2. Read the picture.** Later, `git log --oneline --graph --all` shows:

```
* 4d48a9a Correct the address
| * 6f33d46 Add a map
|/
* 6b81d48 Start
```

Read it from the bottom. Both lines start at `6b81d48`. On the right, somebody added a map. On the left, somebody corrected the address. Each `*` is one commit, and it belongs to the line in which it stands.

**3. Git protects a branch that isn't merged.** You think that you're done, and type `git branch -d map`:

```
error: the branch 'map' is not fully merged
```

Main doesn't have "Add a map" yet. If the name `map` were gone, nobody would find that commit easily. So this isn't a problem to get around: it's a reminder. Merge first (or decide that you really don't want that work). After the merge, the same command answers `Deleted branch map (was 6f33d46).`

**4. Now you.** Look at the picture in example 2 again. You're on main, and main is the left line. You type `git merge map`. Will it be a fast-forward? And how would the picture have to look for the other answer?

<details><summary>Answer</summary>

No. Main has a commit of its own ("Correct the address"), so both sides have something new, and Git makes a merge commit with two parents. It would be a fast-forward if "Correct the address" weren't there: then main would still be at "Start", and Git could just move the name forward to "Add a map".

</details>

## Try it

Make the practice folder. From the main course folder:

```powershell
cd courses\course6-git
py git_lab.py start 6f
```

The last lines tell you where it is. Go there with the `cd` line that you see.

Look around before you change anything:

```powershell
git branch
git log --oneline --graph --all
```

**You should see** two branches, and a picture of the history made of `*`, `|` and `/`. With `--all` you see every branch, and not only yours.

## Your turn

In the folder `website`:

1. Make a branch `summer-sale` and switch to it. Change the text in `banner.txt` to something with the word `sale` in it. Save, add, commit.
2. Go back to main. Look at `cat banner.txt`: where's your sale? Now merge `summer-sale`, look again, and delete the branch.
3. Lena made a branch `new-footer` some time ago. Merge that one into main too. Which of the two merges was a fast-forward?

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Then answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 6f`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| your change is gone after a switch | it's in a commit on the other branch | `git switch` back, and look |
| `Already up to date` | you merged a branch into itself, or it has nothing new | are you on main? `git branch` |
| Git doesn't let you switch: `Your local changes ... would be overwritten` | there's uncommitted work | commit it first |

## Explain it back
Explain a branch to somebody who writes recipes.

<details><summary>One good answer</summary>You have a recipe that works, and you want to try it with less sugar. You copy the page and experiment there. If it's better, you change the real recipe. If not, you throw the page away, and the good recipe was never in danger.</details>

## Stop point
✅ Good place to stop, or carry on with [6g: merge conflicts](../6g_conflicts/README.md).

## Optional challenge
Play the first levels of [Learn Git Branching](https://learngitbranching.js.org/), or of the game [Oh My Git!](https://ohmygit.org/). Both draw the branches while you type. (Not graded.)

---
← [6e: undoing things](../6e_undo/README.md) · Next: **[6g: merge conflicts →](../6g_conflicts/README.md)**
