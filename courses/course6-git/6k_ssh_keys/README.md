# 6k: SSH keys

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6k: SSH keys**

**Time:** 45–75 min · **Before you start:** [6j: secrets don't belong in Git](../6j_secrets/README.md)

**Ready?** Can you say what encryption does, and what a key is? If not, reread [3f](../../course3-securityFoundations/3f_encode_hash_encrypt/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6j: what do you do first when a private key was pushed?
   <details><summary>Answer</summary>Switch it off: take the public key off the server, and make a new pair.</details>
2. From 3g: what are the three kinds of proof in MFA?
   <details><summary>Answer</summary>Something you know, something you have, something you are.</details>
3. From 2g: the browser warns that the name on a certificate doesn't fit. What do you do?
   <details><summary>Answer</summary>Stop, and find out why. You may be talking to somebody else.</details>

## Why it matters
Servers don't want your password. With a key, nothing secret ever travels over the network, and there's nothing to guess for programs that try passwords all day. In course8 you'll log in to a Linux machine this way.

## You will be able to
- make a key pair, and protect it
- tell the file you may share from the one you may not
- connect to GitHub with SSH

## New words
- **[SSH](../../course0-computerFoundations/GLOSSARY.md#ssh)**: a protected way to work on another computer, or to send data to it.
- **[SSH key](../../course0-computerFoundations/GLOSSARY.md#ssh-key)**: a pair of files that proves who you are, in place of a password.

## The idea

**1. A lock and its key.** SSH keys come in pairs, and they're two files in the folder `.ssh` in your home folder:

| File | What it is | Who may have it |
|---|---|---|
| `id_ed25519.pub` | the **public** key: a lock | everybody |
| `id_ed25519` | the **private** key: what opens that lock | only you. Never in a mail, a chat or a repository |

You hang your lock on GitHub. Then it asks you to open it, and only you can:

```mermaid
sequenceDiagram
    participant P as Your PC (private key)
    participant G as GitHub (public key)
    P->>G: I'm the owner of this lock
    G-->>P: prove it: sign this random text
    P->>G: the signature
    G-->>P: it fits. Welcome!
```

In words: GitHub sends something random, your PC signs it with the private key, and GitHub checks the signature with the public key. The private key never leaves your PC. (How that's possible: [E5](../../trackE-crypto/README.md), with a pencil.)

**2. Making a pair.** `ssh-keygen -t ed25519` makes one; `ed25519` is the type, and it's a good one. It asks for a **passphrase**: that locks the key file itself. Somebody who steals your laptop has the file, but can't use it. It's MFA's idea again (3g): two proofs: something you have, and something you know.

**3. Who's at the other end?** The first time, SSH shows the **fingerprint** (a hash) of the server, and asks if you want to go on. It's asking: is this really GitHub? Compare it with [GitHub's own page](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints), and only then type `yes`. After that, SSH remembers it, and warns you if it ever changes.

**4. Two addresses for one repository:**

| | |
|---|---|
| HTTPS | `https://github.com/kim/notes.git` |
| SSH | `git@github.com:kim/notes.git` |

Look at the signs: `git@`, then the server, then a **colon**, then owner and name. `git remote set-url origin <address>` changes which one a repository uses.

## Try it

**With your mentor, or slowly.** You'll make a real key, for your real GitHub account. In a PowerShell window:

1. **Do you have one already?**
   ```powershell
   ls ~\.ssh
   ```
   An error, or no `id_ed25519` in the list? Then go on. If there **is** one, don't overwrite it: go to step 3.
2. **Make the pair.** Press Enter when it asks where to save it. Then type a passphrase of a few words, twice. (You see nothing while you type. That's normal.)
   ```powershell
   ssh-keygen -t ed25519
   ```
3. **Show the public key.** Look at the name: it must end in `.pub`.
   ```powershell
   cat ~\.ssh\id_ed25519.pub
   ```
4. **Hang the lock on GitHub:** github.com → **Settings → SSH and GPG keys → New SSH key**. Copy the whole line, paste it, and give it the name of your PC.
5. **Test it.** Compare the fingerprint first (part 3).
   ```powershell
   ssh -T git@github.com
   ```

**You should see** `Hi <your name>! You've successfully authenticated`. "GitHub does not provide shell access" belongs there: it's a door for Git only.

**To undo it:** delete the key on the same GitHub page. Then the pair opens nothing any more.

## Your turn

1. Paste your **public** key (the one line from step 3) in [`my_key.pub`](my_key.pub), in place of the text that's there. The grader checks that it's a real public key, and that it's on the GitHub account from 6i's `whoami.txt`. (GitHub shows everybody's public keys, on purpose.)
2. Before you commit: `git diff`. Does the line start with `ssh-ed25519`? If you see `PRIVATE KEY`, stop, and don't commit.
3. Answer the questions in [`answers.txt`](answers.txt). Save, and check from the main course folder: `py check.py 6k`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Permission denied (publickey)` | GitHub doesn't know this key | did you paste the `.pub` line, in the right account? |
| it hangs, or `Connection timed out` | the network blocks port 22 (2h) | try another network, or stay with https: that's fine too |
| the grader says that it's a PRIVATE key | you pasted the wrong file | don't commit. If you did: take the key off GitHub, and make a new pair |
| you forgot the passphrase | nobody can bring it back | make a new pair, and remove the old key from GitHub |

## Explain it back
Why is a key better than a password, against somebody who tries passwords all day?

<details><summary>One good answer</summary>There's nothing to guess. The proof is a signature that fits only one private key, and that key never travels. Guessing it would take longer than the universe is old.</details>

## Stop point
✅ Good place to stop, or carry on with [6l: project: who changed the payment page?](../6l_project/README.md).

## Optional challenge
Use SSH for your course too: `git remote set-url origin git@github.com:YOUR-NAME/MiloCyberCourse.git`, then `git push`. Git asks for your passphrase now. To go back, set the https address again. (Not graded.)

---
← [6j: secrets don't belong in Git](../6j_secrets/README.md) · Next: **[6l: project: who changed the payment page? →](../6l_project/README.md)**
