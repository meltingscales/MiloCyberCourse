# 6i: GitHub: forks and pull requests

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6i: GitHub: forks and pull requests**

**Time:** 45–70 min · **Before you start:** [6h: working with a server](../6h_remotes/README.md)

**Ready?** Can you say what a remote is? If not, reread [6h](../6h_remotes/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6h: what's the difference between <code>git fetch</code> and <code>git pull</code>?
   <details><summary>Answer</summary>Fetch only gets the new commits. Pull also merges them into your files.</details>
2. From 6g: how do you get out of a merge that you don't understand?
   <details><summary>Answer</summary><code>git merge --abort</code></details>
3. From 3d: why shouldn't one person be able to change everything alone?
   <details><summary>Answer</summary>One mistake or one stolen account would be enough. Two people are two layers.</details>

## Why it matters
Nearly all the software that you use has parts that strangers made together, on GitHub. Forks and pull requests are how they do it without giving everybody the keys. It's also how a company makes sure that nobody changes a program alone.

## You will be able to
- say what a fork, a pull request and an Action are
- get new material from the original into your fork
- read what's coming before you merge it

## New words
- **[fork](../../course0-computerFoundations/GLOSSARY.md#fork)**: your own copy of somebody else's repository, on GitHub.
- **[upstream](../../course0-computerFoundations/GLOSSARY.md#upstream)**: the original that your fork was made from.
- **[pull request](../../course0-computerFoundations/GLOSSARY.md#pull-request)**: a question to the owner: will you take my change?

## The idea

**1. Three copies of this course.** You may read the original, but you can't write in it. So on setup day you made a **fork**: your own copy on GitHub.

```mermaid
flowchart TD
    U["<b>upstream</b><br>the original, on GitHub"] -->|"fork<br>(once)"| O["<b>origin</b><br>your fork, on GitHub"]
    O -->|"clone, pull"| P["<b>your PC</b>"]
    P -->|"push"| O
    U -->|"fetch: new lessons"| P
```

In words: the original is called **upstream**, like the higher part of a river. Your fork is **origin**. You push to your fork, and new lessons come down from upstream. The button **Sync fork** on GitHub does the same from upstream to origin.

**2. Get news from upstream.** Your PC only knows origin. Tell it once about the original, and then:

```powershell
git fetch upstream                          # get the news. Changes no files
git log --oneline main..upstream/main       # what's in there that I don't have?
git merge --no-edit upstream/main           # bring it in
git push                                    # and update my fork
```

`main..upstream/main` means: everything that `upstream/main` has and `main` doesn't. **Look before you merge.** It's somebody else's work, and it runs on your PC.

**3. A pull request** goes the other way. You made something better, on a branch in your fork. You may not push it to the original, so you *ask*. The owner sees your diff (6d), writes comments, and decides: merge it, or not.

Companies use it inside their own team too. Nobody pushes straight to main; a second person reads every change. That finds mistakes. And if an attacker steals one account, one account isn't enough.

**4. GitHub Actions** is a computer at GitHub that does something at every push. In your fork, it runs this course's grader: that's the tab **Actions**. At a company, it tests the program and looks for known holes.

## More examples

These extra cases are for you if you mix up origin, upstream and "who has what".

**1. Two dots, both directions.** You have a fork of a guide. After `git fetch upstream`:

```
git log --oneline main..upstream/main
b1cb510 Add a page about badges
6dd3dd7 Explain the printer
```

They have two commits that you don't. Now turn it round:

```
git log --oneline upstream/main..main
6ac54b3 My own checklist
```

You have one that they don't. Read `A..B` as "what does B have that A doesn't?"

**2. It shows nothing, but the website shows new pages.** Just before that fetch, the first command printed nothing at all. `upstream/main` on your PC is a *memory* of the original, and only `git fetch upstream` refreshes it (6h). Nothing there? Fetch, and ask again.

**3. Pushed to the wrong place.** Tom fixes a mistake in the guide and types `git push upstream main`. GitHub refuses, with a message about permission. Nothing is broken, and he doesn't need a password for it. He may read the original, and not write in it. `git push origin main` goes to his own fork, and from there he can open a pull request.

**4. Now you.** You're the owner of a project. A stranger opens a pull request with the title *Fix two typos in the readme*. The diff changes three files: `readme.txt`, `install.txt`, and `start.py`, where a new line downloads something from `files.example.net`. What do you do?

<details><summary>Answer</summary>

Don't merge it. The title talks about typos, and the diff does more: `start.py` runs on the PC of everybody who uses your project. Judge the diff and not the title. You can ask what the download is for, and ask for a pull request with only the typos. If there's no good answer, close it. This is what the second reader is for.

</details>

## Try it

On github.com, open your fork, and look for these:

* under the name: *forked from meltingscales/MiloCyberCourse*. That's upstream.
* the tab **Actions**: one line for every push.

Then, in the main course folder, tell your PC about the original. Only once:

```powershell
git remote add upstream https://github.com/meltingscales/MiloCyberCourse.git
git fetch upstream
git log --oneline main..upstream/main
```

**You should see** the new commits that you don't have yet, or nothing if you're up to date. Your files don't change. (`remote upstream already exists`? Then GitHub Desktop did it for you.)

From now on you can get new lessons this way: see [Getting updates](../../../guide/GETTING-UPDATES.md).

## Your turn

**Part 1: the same thing, in the practice folder.** `original.git` is upstream, `fork.git` is your fork, and `work` is your clone.

1. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6i`, and go there with the `cd` line that you see.
2. Add the original as a remote: `git remote add upstream ../original.git`. (On a real project, this is an https address.)
3. Fetch, look what's new, merge, and push to your fork. Your own notes have to survive.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

**Part 2: who are you?** Write your GitHub username in [`whoami.txt`](whoami.txt), and commit it in your own copy of the course. The grader checks that it's in a commit, and not only saved. On GitHub it also checks that the name fits your fork.

**Part 3:** the questions in [`answers.txt`](answers.txt). Save, go to the main course folder, and check: `py check.py 6i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `whoami.txt is not committed yet` | you saved it, but didn't commit | `git add`, `git commit`. That's 6b again |
| `remote upstream already exists` | it was added before | fine: go on with `git fetch upstream` |
| a conflict in one of the course's own files | you both changed it | [Getting updates](../../../guide/GETTING-UPDATES.md) says whose version to keep |

## Explain it back
Why do you make a fork, and not just a clone?

<details><summary>One good answer</summary>You can clone every public repository, but you can't push to it. A fork is yours, so you can push, and GitHub keeps your work and runs the grader on it.</details>

## Stop point
✅ Good place to stop, or carry on with [6j: secrets don't belong in Git](../6j_secrets/README.md).

## Optional challenge
With your mentor: make a branch in your fork, change one word in a file of your own, push the branch, and open a pull request. **Look at the top of the page**: choose your *own* fork as the "base repository", and not the original. Then review and merge it yourself. (Not graded.)

---
← [6h: working with a server](../6h_remotes/README.md) · Next: **[6j: secrets don't belong in Git →](../6j_secrets/README.md)**
