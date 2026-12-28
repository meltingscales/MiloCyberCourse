# 8l: Your own SSH server

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8l: your own SSH server**

**Time:** 45–70 min · **Before you start:** [8k: reading a server's logs](../8k_logs/README.md)

**Ready?** Can you say which of your two key files is the secret one? If not, reread [6k](../../course6-git/6k_ssh_keys/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8k: what does <code>Accepted publickey</code> mean?
   <details><summary>Answer</summary>Somebody logged in with a key.</details>
2. From 8d: which permissions does a private file have?
   <details><summary>Answer</summary><code>600</code>: only the owner may read and change it.</details>
3. From 2h: what does a firewall do?
   <details><summary>Answer</summary>It decides which connections may pass, by address and port.</details>

## Why it matters
This is how administrators work: the server is in a data centre far away, and you're in it with one command. It's also the door that the whole internet knocks on. So you'll build that door yourself, and lock it well.

## You will be able to
- log in to a server with a key
- switch off passwords, without locking yourself out
- copy a file to a server

## New words
- **[SSH](../../course0-computerFoundations/GLOSSARY.md#ssh)**: a protected way to work on another computer.

## The idea

**1. Your keys, on a server.** In 6k, GitHub got your public key. For a server of your own, it's a line in a file: `~/.ssh/authorized_keys`, in the home folder of the account on the *server*. Every line there is a key that opens this account.

```mermaid
flowchart LR
    subgraph PC["your PC"]
        K["id_ed25519<br><b>private</b>"]
        P["id_ed25519.pub"]
    end
    subgraph SRV["the server"]
        A["~/.ssh/authorized_keys"]
    end
    P -->|"ssh-copy-id (once)"| A
    K -->|"ssh: proves that it fits"| A
```

In words: `ssh-copy-id` puts your public key in the server's list, once. After that, `ssh` proves with the private key that you're the owner. The private key stays at home.

```bash
ssh-copy-id alex@office-server     # bring the public key there (needs the password, one last time)
ssh alex@office-server             # log in.  exit  brings you back
scp plan.txt alex@office-server:   # copy a file. Don't forget the colon
```

**2. Lock the door.** The server's settings are in `/etc/ssh/sshd_config`, and in small files in `/etc/ssh/sshd_config.d/`. (With a `d`: `sshd` is the server, `ssh` is your side.) Two lines do most of the work:

* `PasswordAuthentication no`: only keys. Then all those guesses from 8k are useless.
* `PermitRootLogin no`: nobody comes in as root directly. You log in as yourself, and use `sudo`. So the log says *who* it was.

If a setting is there twice, the **first** one counts, and the small files are read first, in the order of their names.

**3. Don't lock yourself out.** On a server far away, there's no other door. So always:

1. Log in with the **key** first. Does it work?
2. Change the setting. `sudo sshd -t` looks for typing mistakes (it says nothing when it's fine).
3. `sudo systemctl restart ssh`.
4. Keep the old window **open**, and log in from a second one. Only when that works, close the first.

## Try it

You only have one Linux computer. No problem: it can be both sides. `localhost` is "this computer" (2b).

```bash
sudo apt install openssh-server
sudo systemctl start ssh
systemctl status ssh
ssh localhost
```

The first time, it shows a fingerprint, and asks. It's your own computer, so `yes` is fine. Then your Linux password.

**You should see** the same prompt again. But you *are* somewhere else: type `echo $SSH_CONNECTION`. Then `exit`.

## Your turn

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8l`, and go there with the `cd` line that you see. (It's empty: you work on the real thing.)
2. Do you have a key in *Ubuntu*? `ls ~/.ssh`. The one from 6k is on the Windows side, and every computer gets its own. If there's no `id_ed25519`: `ssh-keygen -t ed25519`, with a passphrase.
3. Bring it to the "server": `ssh-copy-id localhost`. Then `ssh localhost` again. What does it ask for now?
4. Make the file `/etc/ssh/sshd_config.d/10-harbor.conf` (with `sudo nano`) and write the two lines from part 2 in it. Then follow part 3.
5. Try to get in without a key. It should say `Permission denied (publickey)`:
   ```bash
   ssh -o PubkeyAuthentication=no localhost
   ```

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8l`.

**Clean up:** if you don't need the server, switch it off: `sudo systemctl disable --now ssh.socket ssh`. Fewer doors.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| it still asks for the *password*, not the passphrase | the key isn't in the list, or the permissions are too open | `ls -l ~/.ssh`: the folder 700, `authorized_keys` 600 |
| passwords still work after your change | not restarted, or another file with a smaller name says `yes` | `sudo systemctl restart ssh`, then `sudo sshd -T \| grep -i passwordauth` |
| `REMOTE HOST IDENTIFICATION HAS CHANGED!` | another computer answers under this name. Newly installed, or somebody in between | find out which, before you go on |
| `Connection refused` | no SSH server is running | `sudo systemctl start ssh` |

## Explain it back
Your colleague wants to put the *private* key on the server, "so it's there too". What do you say?

<details><summary>One good answer</summary>No. The server only needs the public one. A private key on a server can be stolen by everybody who gets in there, and then it opens all the other servers too.</details>

## Stop point
✅ Good place to stop, or carry on with [8m: making a server safer](../8m_hardening/README.md).

## Optional challenge
Make a file `~/.ssh/config` with the lines `Host shop`, `HostName localhost` and `User` with your name. What does `ssh shop` do? (Not graded.)

---
← [8k: reading a server's logs](../8k_logs/README.md) · Next: **[8m: making a server safer →](../8m_hardening/README.md)**
