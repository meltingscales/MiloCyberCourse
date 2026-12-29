# 6j: Secrets don't belong in Git

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6j: secrets don't belong in Git**

**Time:** 35–50 min · **Before you start:** [6i: GitHub: forks and pull requests](../6i_github/README.md)

**Ready?** Can you look at one commit with `git show`? If not, reread [6d](../6d_diff/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6i: who can see a public repository?
   <details><summary>Answer</summary>Everybody. With its whole history.</details>
2. From 6e: does a revert remove the old commit?
   <details><summary>Answer</summary>No. It adds a new one, and the old one stays in the history.</details>
3. From 3g: a password leaked. What's the first thing to do?
   <details><summary>Answer</summary>Change it, everywhere you used it.</details>

## Why it matters
Programs search GitHub day and night for passwords and keys, and they find new ones within minutes. It's one of the most common ways in, and it needs no hacking at all: only reading.

## You will be able to
- find a secret that was "deleted"
- do the right thing after a leak
- keep files out of Git with `.gitignore`

## New words
- **[.gitignore](../../course0-computerFoundations/GLOSSARY.md#gitignore)**: a list of files that Git should leave alone.
- **[secret](../../course0-computerFoundations/GLOSSARY.md#secret)**: something that gives access, like a password or a private key.

## The idea

**1. Deleted isn't gone.** Git's job is to remember. A file that you delete today is still in every older commit:

```mermaid
flowchart LR
    A["Start"] --> B["Add settings<br><b>with a password</b>"] --> C["More work"] --> D["Remove the<br>settings file"]
    B -.->|"git show still<br>gives the password"| E(("anybody"))
```

In words: the last commit has no password, but the second one still does, and anybody who has the repository can look at it. Two ways to search:

```powershell
git log -p -- settings.txt     # every change to this file, also after it was deleted
git log --oneline -S "secret"  # commits in which this word appeared or disappeared
```

**2. After a leak: change the secret first.** Not "delete the file". Assume that it was copied. A new password makes the old one worthless, wherever it is.

1. **Change it** (or switch it off).
2. **Look** whether somebody used it: the logs (3j).
3. **Then clean up**, and find out how it could happen.

Yes, a history can be rewritten. It's a lot of work, everybody needs a new clone, and copies stay copies. So it never replaces step 1.

**3. Keep it out: `.gitignore`.** That's a file in your repository with one pattern per line:

```
passwords.txt
*.tmp
output/
```

The star means "any name", so `*.tmp` is every file that ends in `.tmp`. `output/` is a whole folder. Git then acts as if those files aren't there: they don't appear in `git status`, and `git add .` skips them.

It only works for files that Git doesn't follow **yet**. For one that's already in the repository, first type `git rm --cached passwords.txt` (it stays on your disk). And part 2 still counts: it's in the history.

**4. Where does a secret go, then?** Not in the program. The program asks for it, or reads it from a file that's in `.gitignore`. A password manager (3g) keeps the original.

## More examples

A few optional cases about what a secret is, and what a pattern catches.

**1. Is this a secret?** Ask: *what can somebody do who finds it?*

| Found in a repository | Secret? | Because |
|---|---|---|
| `wifi_code = ...` | yes | it lets you into the network |
| a link that ends in `?key=...` and opens a shared folder | yes | whoever has the link is in. It's a password in the shape of an address |
| `printer = 192.0.2.61` | no | it says where something is, and it doesn't open it |
| a list of who's ill this week | it gives no access, but it's private | it doesn't belong there either |

**2. What do two patterns catch?** The folder has `notes.txt`, `notes.txt.bak`, `plan.bak`, `backup.txt` and `scans\id-card.pdf`. The `.gitignore` says:

```
*.bak
scans/
```

`git status` now shows only three files: `.gitignore`, `backup.txt` and `notes.txt`. The name `backup.txt` has "ba" and "k" in it, but it doesn't *end* in `.bak`. And if you wonder why a file is missing in the list, ask: `git check-ignore -v plan.bak` answers with the line that did it:

```
.gitignore:1:*.bak	plan.bak
```

**3. Changed, but only in one place.** The password of the mail account was in a commit. Ines changes it at once: good. Two hours later the scanner can't send mails, and somebody finds out that the shop used the *same* password for its server. That one is still the leaked one! "Change it" means: everywhere it's used. Another reason to have a different one for each thing (3g).

**4. Now you.** Leo is about to make his first commit, and nothing has been pushed yet. In his folder are `report.txt`, `draft.tmp`, `other.tmp` and `api-key.txt`. He writes a `.gitignore` with the line `*.txt`, "because of the key". What's wrong with it, and what's better?

<details><summary>Answer</summary>

It hides too much and too little. `report.txt` is ignored too, so it never gets into the repository, and nobody warns him. And the two `.tmp` files still show up. Better are two lines: `api-key.txt` and `*.tmp`. Then `git status` shows `.gitignore` and `report.txt`, which is right. The key was in no commit and never left his PC, so he doesn't have to change it.

</details>

## Try it

Your course has a `.gitignore` too. In the main course folder:

```powershell
cat .gitignore
git check-ignore -v .milo
```

**You should see** a list of patterns with comments, and then the line that makes Git ignore `.milo`: the folder with your own review history. That's private, so it never goes to GitHub.

## Your turn

Sam wrote a backup job, and says: *"I put a password in it by accident, but I deleted it. So it's fine, right?"*

1. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6j`, and go there with the `cd` line that you see.
2. Find the password in the history. (q1 in [`answers.txt`](answers.txt).)
3. Look at `git status`. In the folder are a new `login.txt`, two logs, and `readme.txt`. The logs and the login have to stay on the disk, and never go into a commit. Make a file called `.gitignore` (with `code .gitignore`) for `login.txt` and for **all** files that end in `.log`.
4. Look at `git status` again. Is only the right thing left? Then commit `.gitignore` and `readme.txt`.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Answer the other questions too, save, go back to the main course folder, and check: `py check.py 6j`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the file is called `.gitignore.txt` | an editor added an extension, and Windows hides it (0b) | rename it: `mv .gitignore.txt .gitignore` |
| Git still follows an ignored file | it was already in the repository | `git rm --cached` and its name, then commit |
| "the repository is private, so it's fine" | people join and leave, and settings change | a secret doesn't belong in any repository |

## Explain it back
Sam asks: "I deleted the file a minute after the push. Do I really have to change the password?"

<details><summary>One good answer</summary>Yes. A minute is enough for a program that searches all day, and the history still has it. Changing it takes five minutes, and then the leaked one is worthless.</details>

## Stop point
✅ Good place to stop, or carry on with [6k: SSH keys](../6k_ssh_keys/README.md).

## Optional challenge
Search your own fork: `git log --oneline -S "password"`. What do you find, and why is it harmless here? (Not graded.)

---
← [6i: GitHub: forks and pull requests](../6i_github/README.md) · Next: **[6k: SSH keys →](../6k_ssh_keys/README.md)**
