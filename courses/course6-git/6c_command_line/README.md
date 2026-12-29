# 6c: Commits by typing

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6c: commits by typing**

**Time:** 40–60 min · **Before you start:** [6b: commits with buttons](../6b_commits/README.md)

**Ready?** Can you make a commit with GitHub Desktop? If not, reread [6b](../6b_commits/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6b: what are the three places in Git?
   <details><summary>Answer</summary>Your folder, the staging area and the history.</details>
2. From 1b: which command shows which folder you're in?
   <details><summary>Answer</summary><code>pwd</code></details>
3. From 1e: why can a command work in one folder, and fail in another?
   <details><summary>Answer</summary>It looks in the current folder.</details>

## Why it matters
A server has no GitHub Desktop. Scripts, tutorials and colleagues all speak in Git commands. You already know what the buttons do, so now you only learn their names.

## You will be able to
- make a repository and commits in the terminal
- read `git status`
- get out of a long log

## New words
- **[untracked file](../../course0-computerFoundations/GLOSSARY.md#untracked-file)**: a file that Git sees, but that was never in a commit.

## The idea

**1. The buttons have names.** This is 6b again, typed:

| In GitHub Desktop | In the terminal |
|---|---|
| look at the tab Changes | `git status` |
| check the box of a file | `git add prices.txt` |
| write a summary, click Commit | `git commit -m "Raise the lock price"` |
| look at the tab History | `git log` |

```mermaid
flowchart LR
    E["change<br>and save"] --> S1["git status<br><i>what's new?</i>"] --> A["git add<br><i>choose</i>"] --> S2["git status<br><i>is it right?</i>"] --> C["git commit<br><i>save the step</i>"] --> E
```

In words: change something, ask for the status, add what belongs in the commit, ask for the status again, commit. Then the round starts again.

Two forms that you'll see everywhere: `git add .` adds *everything* in this folder (the dot is 1c's "this folder"), and `git init` turns an ordinary folder into a repository.

**2. Read what Git says.** `git status` is always safe, and it even tells you the next command. It has three headings: *Changes to be committed* (in the box), *Changes not staged for commit* (changed, not in the box) and *Untracked files* (Git has never followed them).

`git log --oneline` gives the history with one line per commit. If it's long, it opens a **reader** and the prompt doesn't come back. Press `q` to leave.

**3. Who are you?** Every commit has a name and an email address in it, and on GitHub everybody can read them. GitHub gives you an address for this that hides your real one: on github.com, open **Settings → Emails**, and look for the address that ends in `users.noreply.github.com`. Tell Git once:

```powershell
git config --global user.name "your name"
git config --global user.email "the-noreply-address"
```

Git believes whatever you type there. Remember that: it becomes important in 6l.

## More examples

These are optional. They show what Git really answers, so that you recognize it in your own terminal.

**1. All three headings at once.** A canteen. `git status` says:

```
On branch main
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   menu.txt

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   drinks.txt

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	staff.txt
```

If you commit now, only `menu.txt` goes in. `drinks.txt` is changed, but it isn't in the box. `staff.txt` is new to Git.

**2. The message without quotes.** You type `git commit -m Add the cake`, and get:

```
error: pathspec 'the' did not match any file(s) known to git
error: pathspec 'cake' did not match any file(s) known to git
```

The shell splits at spaces (1e). So Git took `Add` as the whole message, and thinks that `the` and `cake` are files. Nothing was committed. With quotes it works:

```
[main bcf93f0] Add the cake
 1 file changed, 1 insertion(+)
```

That's what success looks like: the branch, the new id, your message, and how much changed.

**3. `git add .` takes really everything.** Go on in example 1 after that commit, and type `git add .`. Now `git status` says:

```
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   drinks.txt
	new file:   staff.txt
```

`staff.txt` is a list of private phone numbers, and it's in the box. You noticed because you asked for the status *before* the commit. The line in brackets even tells you how to take it out: `git restore --staged staff.txt`. (More about that in 6e.)

**4. Now you.** You changed `a.txt` and `b.txt`. You type `git add a.txt`, then `git commit -m "Correct both lists"`. What's in the commit, and what does `git status` show afterwards?

<details><summary>Answer</summary>

Only `a.txt`, whatever the message says. Afterwards, `b.txt` is still there under *Changes not staged for commit*. Git commits what's in the box and doesn't read your message.

</details>

## Try it

First, look at a repository that you know. In the main course folder:

```powershell
git status
git log --oneline
```

**You should see** your branch, and then your own commits. Press `q` if the list fills the window. Both commands only look, so nothing changes.

Then do part 3 above: your name, and the noreply address. `git config --global user.name` without anything behind it shows what's set now.

## Your turn

**Make a journal.** This time there's no repository yet: you make it.

1. From the main course folder: `cd courses\course6-git`, then `py git_lab.py start 6c`, and go to the empty folder `journal` with the `cd` line that you see.
2. `git init -b main` makes the repository. (`-b main` gives the first branch its name.)
3. Make `monday.txt` with one line: type `code monday.txt`, write something, and save. Then `git status`, `git add monday.txt`, `git status`, and `git commit -m "..."` with your own message.
4. The same with `tuesday.txt`: a second commit.
5. Add a line to `monday.txt`, and commit that as well. Look at the result with `git log --oneline`.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Then answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 6c`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `fatal: not a git repository` | your terminal isn't in the repository | `pwd`, and `cd` to the right folder |
| `Please tell me who you are` | Git doesn't know your name yet | part 3: the two `git config` commands |
| a strange screen opens after `git commit` | you forgot `-m`, and Git opened an editor for the message | in Vim: press `Esc`, type `:q!` and Enter. Then again, with `-m` |
| `warning: LF will be replaced by CRLF` | Windows and Linux end their lines in different ways, and Git translates | nothing: it's fine |
| `nothing added to commit` | the staging area is empty | `git add` first |

## Explain it back
What's the difference between `git add` and `git commit`?

<details><summary>One good answer</summary>Add puts something in the box. Commit closes the box, writes the reason on it, and puts it in the history.</details>

## Stop point
✅ Good place to stop, or carry on with [6d: reading a diff](../6d_diff/README.md).

## Optional challenge
Run `git log --stat` in your journal. What does it show that `--oneline` doesn't? (Not graded.)

---
← [6b: commits with buttons](../6b_commits/README.md) · Next: **[6d: reading a diff →](../6d_diff/README.md)**
