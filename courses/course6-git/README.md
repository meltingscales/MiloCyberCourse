# course6: Git and GitHub

[README](../../README.md) › [Courses](../README.md) › **course6: Git and GitHub**

Since setup day you've clicked **Commit** and **Push** without knowing exactly what they do. Now you find out: first with buttons, then by typing. At the end you investigate a webshop with nothing but its history.

**Before you start:** [course3](../course3-securityFoundations/README.md). You don't need to know how to program, so you can do this course before, after or next to course4, [course5](../course5-pythonFromZero/README.md) and [course7](../course7-practicalSecurity/README.md).
**Total time:** about 9–14 hours, spread over several sessions.
**Mentor checkpoint:** at the end. For 6k (your own key), it's nice to have your mentor next to you.

```mermaid
flowchart LR
    A["6a, 6b<br>history and commits,<br>with buttons"] --> B["6c, 6d, 6e<br>typing, reading,<br>undoing"] --> C["6f, 6g<br>branches and<br>conflicts"] --> D["6h, 6i<br>servers<br>and GitHub"] --> E["6j, 6k<br>secrets<br>and keys"] --> F["6l<br>an investigation"] --> G["6m<br>assessment"]
```

In words: first what a history is, with buttons. Then the same by typing, and how to undo things. Then two lines of work at once. Then other people. Then keeping secrets out, and proving who you are. 6l needs all of it, and 6m checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 6a | [Why version control](6a_history/README.md) | what a history can tell you; reading one in GitHub Desktop | 25–40 min |
| 6b | [Commits with buttons](6b_commits/README.md) | choosing what goes in, good messages, the three places | 35–50 min |
| 6c | [Commits by typing](6c_command_line/README.md) | `git status`, `add`, `commit`, `log`, and your name in a commit | 40–60 min |
| 6d | [Reading a diff](6d_diff/README.md) | minus and plus, staged and unstaged, the last look | 30–45 min |
| 6e | [Undoing things](6e_undo/README.md) | `restore`, `revert`, and what can't be undone | 35–50 min |
| 6f | [Branches and merging](6f_branches/README.md) | a second line of work, `switch` and `merge` | 40–60 min |
| 6g | [Merge conflicts](6g_conflicts/README.md) | reading the signs, and solving it without losing work | 35–50 min |
| 6h | [Working with a server](6h_remotes/README.md) | `clone`, `fetch`, `pull`, `push`, and a rejected push | 40–60 min |
| 6i | [GitHub: forks and pull requests](6i_github/README.md) | upstream, pull requests, Actions; getting new lessons by typing | 45–70 min |
| 6j | [Secrets don't belong in Git](6j_secrets/README.md) | a "deleted" password, `.gitignore`, what to do after a leak | 35–50 min |
| 6k | [SSH keys](6k_ssh_keys/README.md) | a key pair, a passphrase, a fingerprint; your key on GitHub | 45–75 min |
| 6l | [Project: who changed the payment page?](6l_project/README.md) | an investigation in a webshop's history, a repair, a report | 60–100 min |
| 6m | [The assessment](6m_assessment/README.md) | 18 questions and a repository to repair, in two versions | 60–100 min |

## How it works

* You practise in small repositories that you can break without breaking anything. The program [`git_lab.py`](git_lab.py) makes them, in a folder `git-practice` **next to** your course folder. It works offline.
  ```powershell
  cd courses\course6-git
  py git_lab.py start 6c     # make the practice folder of a lesson
  py git_lab.py again 6c     # start over. Your old folder is kept
  ```
* In a practice folder, `py ..\check.py` looks at what you did, and says what's still missing. When it's right, you get a code for the lesson's `answers.txt`. That way GitHub can grade it too.
* **Always look where you are** (`pwd`) before you type a Git command. The course itself is a repository too.
* Check a lesson from the main course folder with `py check.py 6a` (change `6a` to the lesson).
* Finished with the course? You can delete the folder `git-practice`.

**Next course:** [course7: practical security](../course7-practicalSecurity/README.md), if you haven't done it yet. After both comes [course8: Linux](../course8-linux/README.md).

## Connects to

* **[course1](../course1-terminal/README.md):** folders and paths are everywhere in 6c to 6i. "Not a git repository" is 1e's problem again.
* **[course3](../course3-securityFoundations/README.md):** commit ids are hashes (3f), a pull request is a second layer (3d), and 6l follows the steps of 3k.
* **[course7](../course7-practicalSecurity/README.md):** 7e finds *that* a file changed, and 6d shows *what*. 7k is 6l's crime, without a history.
* **[trackE (cryptography)](../trackE-crypto/README.md):** E5 makes a public and a private key with a pencil, like the pair in 6k.
* **[course8](../course8-linux/README.md)** logs in to a Linux machine with 6k's key.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
