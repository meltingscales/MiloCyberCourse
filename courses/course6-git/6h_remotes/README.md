# 6h: Working with a server

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6h: working with a server**

**Time:** 40–60 min · **Before you start:** [6g: merge conflicts](../6g_conflicts/README.md)

**Ready?** Can you say what `git merge` does? If not, reread [6f](../6f_branches/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6g: when does Git report a conflict?
   <details><summary>Answer</summary>When two branches changed the same place in different ways.</details>
2. From 2a: what does a server do?
   <details><summary>Answer</summary>It waits for requests, and answers them.</details>
3. From 3i: when is a copy not a backup?
   <details><summary>Answer</summary>When it's always connected: a mistake or ransomware reaches it too.</details>

## Why it matters
Your commits are on one PC. That's fine, until the disk breaks or a colleague joins. A server fixes both, and brings one new situation: somebody else was first.

## You will be able to
- clone, pull and push
- say what fetch, pull and push each do
- deal with a rejected push

## New words
- **[clone](../../course0-computerFoundations/GLOSSARY.md#clone)**: a full copy of a repository, history included.
- **[remote](../../course0-computerFoundations/GLOSSARY.md#remote)**: another copy of the repository that yours knows, usually on a server.
- **[pull](../../course0-computerFoundations/GLOSSARY.md#pull)**: getting the new commits from the server, and merging them.

## The idea

**1. A clone is a complete copy.** `git clone <address>` downloads a repository: all files *and* the whole history. Your clone remembers where it came from, under the name **origin**. Such a place is called a **remote**:

```powershell
git remote -v                # which remotes does this repository know?
```

**2. Three commands for the road:**

![Your PC has a folder and a history, the server has a history. Push goes from your history to the server. Fetch comes back to your history. Pull goes on to your folder](remotes.svg)

In words: **push** sends your commits to the server. **Fetch** gets the new commits from the server, but leaves your files alone. **Pull** is fetch *and* merge: the new work is in your files at once.

Commit and push are different things: you can commit ten times in a train without internet, and push once at home.

**3. "Rejected."** You and a colleague both start from the same commit. The colleague pushes first. Now your push gets this answer:

```
 ! [rejected]        main -> main (fetch first)
```

The server has a commit that you don't have. If Git accepted your version, that commit would be gone. So first get it, and then try again:

```powershell
git pull --no-rebase --no-edit    # fetch, and merge with a merge commit
git push
```

(Git can combine the two lines of work in two ways. `--no-rebase` chooses the merge that you know from 6f.) If you both changed the same place, you get a conflict, and you know what to do (6g).

You'll also find `git push --force` on the internet. It makes the server take your version, and **throws away your colleague's commits**. Don't.

## More examples

Optional: `git status` tells you where you stand with the server, if you know its sentences.

**1. Four sentences, four situations.**

| `git status` says | It means | You type |
|---|---|---|
| `Your branch is up to date with 'origin/main'.` | both have the same commits | nothing |
| `Your branch is ahead of 'origin/main' by 1 commit.` | you have one that the server doesn't | `git push` |
| `Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.` | the server has one that you don't | `git pull` |
| `Your branch and 'origin/main' have diverged, and have 1 and 1 different commits each, respectively.` | both have something new | `git pull --no-rebase --no-edit`, then `git push` |

**2. "Up to date", and it isn't true.** Your colleague pushed an hour ago. You type `git status`, and it says `up to date`. Git doesn't call the server for that! It compares with what it knew the last time. Type `git fetch`, then `git status` again: now it says `behind`. So fetch first, then ask.

**3. The push that did nothing.** You changed `stock.txt`, saved it, and pushed:

```
Everything up-to-date
```

And the change isn't on the server. `git status` shows why: `stock.txt` stands under *Changes not staged for commit*. Push sends commits, and there was no new one. So: `git add`, `git commit`, `git push`.

**4. Now you.** On Thursday, Eva makes three commits in the train and closes her laptop. On Friday morning she only types `git fetch`. At noon the laptop falls into a river. Which of her work can she get back, and what should she have typed?

<details><summary>Answer</summary>

None of the three commits. A commit is only on her own disk until she pushes, and `git fetch` goes the other way: it brings news from the server. `git push` on Friday morning would have saved them. What she pushed before Thursday is safe: a new `git clone` brings it back.

</details>

## Try it

In the main course folder:

```powershell
git remote -v
git fetch
git status
```

**You should see** the address of your own copy on GitHub, twice (for fetch and for push). `git status` tells you whether you're ahead of it, behind it, or equal.

## Your turn

This lesson has its own server, in a folder on your PC. For Git that's the same as a server on the internet.

1. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6h`, and go to the folder `6h` with the `cd` line that you see.
2. Clone the server into a folder called desk: `git clone server.git desk`. Go in: `cd desk`.
3. A new repair came in. Add the line `103 bent wheel` at the end of `repairs.txt`. Add, commit, `git push`.
4. Now Omar gets to work. Type `py ..\check.py colleague`: he pushes a commit to the server.
5. You don't know that yet. Change the line of repair 102 to `102 new chain - done`. Commit, and push. Read the answer.
6. Do what part 3 says. Then look at `git log --oneline --graph`.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Then answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 6h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `rejected ... fetch first` | somebody was before you | `git pull --no-rebase --no-edit`, then `git push` |
| `Need to specify how to reconcile divergent branches` | Git asks how to combine the two lines | add `--no-rebase` |
| `not a git repository` in the folder `6h` | the clone is one folder deeper | `cd desk` |

## Explain it back
What's the difference between commit and push?

<details><summary>One good answer</summary>Commit saves a step in the history on your own PC. Push sends the steps that the server doesn't have yet.</details>

## Stop point
✅ Good place to stop, or carry on with [6i: GitHub: forks and pull requests](../6i_github/README.md).

## Optional challenge
Clone the server once more, as `laptop`. Commit something in `laptop`, push it, and get it into `desk`. (Not graded.)

---
← [6g: merge conflicts](../6g_conflicts/README.md) · Next: **[6i: GitHub: forks and pull requests →](../6i_github/README.md)**
