# 8e: Users, groups and sudo

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8e: users, groups and sudo**

**Time:** 35–50 min · **Before you start:** [8d: who may do what with a file](../8d_permissions/README.md)

**Ready?** Can you say what `chmod 750` does? If not, reread [8d](../8d_permissions/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8d: what does <code>rw-r-----</code> mean?
   <details><summary>Answer</summary>The owner may read and change, the group may read, others nothing.</details>
2. From 3e: what's the difference between authentication and authorization?
   <details><summary>Answer</summary>Who are you, and what may you do.</details>
3. From 8b: in which folder are the settings of the system?
   <details><summary>Answer</summary>In <code>/etc</code>.</details>

## Why it matters
On a server, ten people and thirty programs live together. Who's who, who belongs together, and who may become root: that's the first thing you look at on a system you don't know. An attacker looks at it too.

## You will be able to
- read the list of users and groups
- make a user, and give a group a shared folder
- say what sudo does, and why not everybody has it

## New words
- **[sudo](../../course0-computerFoundations/GLOSSARY.md#sudo)**: runs one command as root, if you're allowed to.
- **[service account](../../course0-computerFoundations/GLOSSARY.md#service-account)**: an account for a program. Nobody logs in with it.

## The idea

**1. Users are lines in a file.** `/etc/passwd` has one line for each account, with `:` between the pieces:

```
alex:x:1004:1004:Alex:/home/alex:/bin/bash
```

That's: the name, an `x` (the password isn't here any more), the **user number** (UID), the number of the main group, a description, the home folder, and the **shell** that starts at login.

For Linux, only the *number* counts. **Number 0 is root**, whatever the name is. People usually start at 1000. The password's salted hash (3g) is in `/etc/shadow`, and only root can read that.

Groups are in `/etc/group`: `sales:x:1100:alex,kim` means that Alex and Kim are in the group sales.

**2. sudo.** Working as root all day is dangerous: one typing mistake, and nobody stops you. So you work as yourself, and put `sudo` in front of the *one* command that needs it. It asks for *your* password, looks if you're allowed (on Ubuntu: are you in the group `sudo`?), runs it, and writes a line in the log.

```mermaid
flowchart LR
    Y["kim types<br>sudo apt update"] --> P{"right<br>password?"} -->|"yes"| G{"in the group<br>sudo?"} -->|"yes"| R["runs as root,<br>and is logged"]
    P -->|"no"| N["no"]
    G -->|"no"| N
```

In words: first *who are you* (the password), then *may you do this* (the group). Only when both are right, the command runs as root, and the log says who did it.

**3. Accounts for programs.** `www-data` is no person: a web server runs under it. Such a **service account** has no password, and its shell is `/usr/sbin/nologin`, so nobody can log in. If somebody breaks into the web server, they're only `www-data`, and not root.

**The commands:**

```bash
id                               # who am I, and in which groups?
sudo adduser alex                # make a user (it asks for a password)
sudo addgroup sales              # make a group
sudo usermod -aG sales alex      # put alex in it. -a is "add": never forget it
sudo chgrp sales /srv/sales      # give a folder to the group
```

## More examples

Extra examples, from a made-up office. You only have to read here, and not to type anything.

**1. Read what `id` says.**

```
uid=1006(rosa) gid=1006(rosa) groups=1006(rosa),1102(kitchen)
```

Rosa has the number 1006. Every person on Ubuntu gets a group with their own name, that's the second one. And she's in `kitchen`. The group `sudo` isn't in the list, so `sudo apt update` will refuse, although her password is right.

**2. Folder and group, together.** Can Rosa put a file into this folder?

```
drwxrwx--- 2 root kitchen 4096 Mar 10 09:12 /srv/recipes
```

1. Is she the owner? No, that's root.
2. Is she in the group? Yes: `kitchen` is in her list.
3. So the middle three letters count: `rwx`. She may go in, look, and make files.

Her colleague Tim isn't in the group. For him the last three count: `---`. He can't even look.

**3. A number in place of a name.** Tim leaves, and his account is deleted. A month later, `ls -l` shows this:

```
-rw-r--r-- 1 1009 kitchen 812 Feb 2 16:40 order-list.txt
```

Linux only ever saved the *number* 1009 with the file. The name came from `/etc/passwd`, and that line is gone. The file isn't damaged. But somebody should decide who gets it: if a new account is given the number 1009 one day, that person owns Tim's old files.

**4. Now you.** Rosa should also get into the group `events`. A colleague types `sudo usermod -G events rosa`. In the afternoon, she can't open `/srv/recipes` any more. What will `id rosa` show, and which command repairs it?

<details><summary>Answer</summary>

`groups=1006(rosa),1103(events)`, or another number for `events`. `kitchen` is gone: without `-a`, the new list replaced the old one. `sudo usermod -aG kitchen rosa` puts it back, and `events` stays. Then Rosa has to log in again. Always `-aG`, and look with `id` afterwards.

</details>

## Try it

```bash
id
cat /etc/shadow
sudo cat /etc/shadow
grep nologin /etc/passwd | wc -l
```

**You should see** your groups (`sudo` is one of them), then `Permission denied`, then the same file with root's rights, and then how many service accounts your Ubuntu has.

## Your turn

**A new colleague.** Kim starts in the workshop today, and needs a shared folder with the others there. This time, you do it for real, in your own Ubuntu:

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8e`, and go there with the `cd` line that you see.
2. Make a user `kim` (any password), and a group `repairs`. Put Kim in that group.
3. Make the folder `/srv/repairs` with `sudo mkdir`. It should belong to the group `repairs`: owner and group may do everything, others nothing.
4. Try it as Kim: `sudo -u kim touch /srv/repairs/test.txt`. And as yourself: `ls /srv/repairs`. What's the difference, and why?
5. Kim repairs bikes, and doesn't manage servers. So no `sudo` for Kim.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

In the same folder are copies of the user and group lists of the shop's server, for some of the questions. Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8e`.

Afterwards you can clean up: `sudo deluser kim`, `sudo delgroup repairs`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| somebody lost all their other groups | `usermod -G` without the `-a` *replaces* the list | always `-aG` |
| you're in a new group, and it doesn't work | groups are read at login | log out and in again, or `newgrp` and the name |
| `kim is not in the sudoers file` | Kim isn't in the group sudo | that's right! Only give it to somebody who manages the system |

## Explain it back
Why don't you give everybody sudo? "It's only in our own company."

<details><summary>One good answer</summary>Every account with sudo is a master key. If one of them is stolen, everything is. And mistakes get bigger too. So only those who need it, and only for as long as they need it.</details>

## Stop point
✅ Good place to stop, or carry on with [8f: installing programs](../8f_packages/README.md).

## Optional challenge
`sudo grep sudo /var/log/auth.log | tail -3` (or `journalctl -t sudo`): can you find your own commands? (Not graded.)

---
← [8d: who may do what with a file](../8d_permissions/README.md) · Next: **[8f: installing programs →](../8f_packages/README.md)**
