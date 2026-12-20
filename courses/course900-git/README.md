# course900-git

[README](../../README.md) › [Courses](../README.md) › **course900-git**

> **Parked while the course is being reorganised** (see the [course list](../README.md)). This was course0-git. It still works and is still graded,
> but it is not on the new beginner path. Its items will move into the new Git course (course6-git) as its final assessment. Item IDs in the grader now start with `p` (e.g. `p0a`).

Git is how every software team on Earth shares code, and how this course grades you:
**every `git push` runs the auto-grader** (see the *Actions* tab of your fork on GitHub).

Run the grader locally any time from the repo root:

```bash
pip install -r requirements.txt
pytest grader/test_course900_git.py
```

---

## 0a. Hello, git (`0a_hello_git/`)

1. Play **Oh My Git!**, an open-source game that teaches git with cards and a real terminal:
   <https://ohmygit.org/>. Do at least the first few chapters.
2. Practice on a **throwaway repo of your own**: create a new repo on GitHub, clone it,
   commit a few files, push, make a branch, merge it. Break things, since nothing important is in there.
3. Other good material:
   * Pro Git book (free): <https://git-scm.com/book/en/v2>, chapters 1–3
   * Learn Git Branching (interactive, in-browser): <https://learngitbranching.js.org/>

**Exercise**

* Fill in `whoami.txt` and replace every `FILLMEIN`.
* Answer the questions in `git_quiz.py`. Try each command in a real terminal before you answer.
* `git add`, `git commit`, `git push`. Then watch the grader run under the **Actions** tab.

## 0b. SSH keys and git over SSH (`0b_ssh/`)

HTTPS + passwords/tokens works, but SSH keys are the normal way to talk to GitHub.
You get no tokens to leak into scripts and no password prompts, and the same skill lets you log into
servers. Use HTTPS only if a corporate firewall blocks port 22. (If it does, GitHub also offers SSH over port 443.)

```bash
# 1. make a key pair (press Enter to accept the default path; DO set a passphrase)
ssh-keygen -t ed25519 -C "you@example.com"

# 2. look at what you made
ls ~/.ssh
#   id_ed25519      <- PRIVATE key. Never share it, never commit it, never paste it anywhere.
#   id_ed25519.pub  <- PUBLIC key. Safe to share; this is what GitHub gets.

# 3. load it into the agent so you type the passphrase once per session
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# 4. copy the PUBLIC key and add it at GitHub -> Settings -> SSH and GPG keys -> New SSH key
cat ~/.ssh/id_ed25519.pub

# 5. test it (answer "yes" to the host fingerprint prompt the first time)
ssh -T git@github.com

# 6. switch this repo from HTTPS to SSH
git remote -v
git remote set-url origin git@github.com:YOUR_USERNAME/MiloCyberCourse.git
```

Windows: run these in **Git Bash** (installed with Git for Windows).
Official docs:
* <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent>
* <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account>

**Exercise**

* Paste your **public** key (the one-line contents of `id_ed25519.pub`) into `0b_ssh/my_key.pub`.
  The grader checks that it's a valid public key **and** that it's registered on your GitHub
  account (it reads `https://github.com/<your username>.keys`, which is public on purpose).
  If you ever paste a private key, the grader fails loudly. Then go make a new key, because that one is burned.
* Answer `ssh_quiz.py`.
* From now on, push over SSH.

## Connects to

* 0b's SSH keys connect to course0's [0c (local and remote)](../course0-computerFoundations/0c_local_and_remote/README.md) and [0e (accounts)](../course0-computerFoundations/0e_users_and_admin/README.md): a key is a way to prove who you are without a password.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
