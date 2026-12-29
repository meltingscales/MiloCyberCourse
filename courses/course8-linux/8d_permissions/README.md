# 8d: Who may do what with a file

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8d: who may do what with a file**

**Time:** 40–60 min · **Before you start:** [8c: small commands, put together](../8c_pipes/README.md)

**Ready?** Can you list files with `ls -l`? If not, reread [8b](../8b_file_system/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8c: what does <code>sort | uniq -c</code> do?
   <details><summary>Answer</summary>It puts equal lines together, and counts them.</details>
2. From 7f: what do R, M and F mean in Windows' list of permissions?
   <details><summary>Answer</summary>Read, modify, and full control.</details>
3. From 0e: what is least privilege?
   <details><summary>Answer</summary>Everybody gets only the rights that they need, and no more.</details>

## Why it matters
Half of all Linux trouble is "Permission denied". The other half is somebody who made it go away with `chmod 777`. You'll read those nine letters in one look, and give exactly the right that's needed.

## You will be able to
- read `-rwxr-x---`
- change permissions with letters and with a number
- say what's dangerous about 777

## New words
- **[chmod](../../course0-computerFoundations/GLOSSARY.md#chmod)**: the command that changes the permissions of a file.

## The idea

**1. Three times three letters.** `ls -l` starts every line with something like this:

![The text -rwxr-x--- cut into four parts: the first sign says file or folder, then three letters for the owner, three for the group and three for all others](permissions.svg)

In words: the first sign is `-` for a file and `d` for a folder (directory). Then three groups of three: the **owner**, the **group**, and **all others**. In each: `r` read, `w` write (change), `x` execute (run it as a program). A `-` means: not allowed.

After it, `ls -l` shows the owner and the group by name. This is 7f again, but simpler: only one owner, one group, and the rest.

**2. As a number.** r = 4, w = 2, x = 1. Add them up, for each of the three:

| Letters | Calculation | Number |
|---|---|---|
| `rwx r-x ---` | 4+2+1, 4+0+1, 0 | `750` |
| `rw- r-- r--` | 4+2, 4, 4 | `644` |
| `rw- --- ---` | 4+2, 0, 0 | `600` |

`chmod` changes them, in two ways:

```bash
chmod 640 plan.txt      # set all nine at once
chmod u+x start.sh      # only one thing: the owner (u) gets (+) the x
chmod o-r plan.txt      # the others (o) lose (-) the r.  g is the group
```

**3. What to give.**

* **Private things** (keys, passwords, salaries): `600`. SSH even refuses a private key that others can read.
* **Something to read:** `644`. **Programs and scripts:** `755` or `700`.
* **Folders** are a little different. `x` on a folder means: you may **go in**. `r` means: you may see the list. `w` means: you may make and *delete* files in it. So folders usually have 755, 750 or 700.
* **Never `777`.** "Others" is every account on the computer, also the one that an attacker just got. If they can change your script, they decide what it does when *you* run it.

## More examples

Optional practice with other letters and numbers. The file belongs to Nina, and to the group `kitchen`.

**1. From a line to a sentence.**

```
-rw-rw-r-- 1 nina kitchen 2 Mar 10 09:12 menu.txt
```

A file (`-`). Nina may read and change it (`rw-`). So may everybody in the group `kitchen` (`rw-`). All others may only read it (`r--`). As a number: 4+2, 4+2, 4, so `664`.

**2. One letter at a time.** After `chmod o-r menu.txt`, the line starts with `-rw-rw----`, so `660`. Only the last three have changed. That's the advantage of the form with letters: you don't have to know the other six. With a number, you always set all nine.

**3. "Nobody may change this file, so it's safe."** Nina types `chmod 444 menu.txt`. Now she can't write into it herself:

```
$ echo soup >> menu.txt
bash: menu.txt: Permission denied
```

But `rm -f menu.txt` works, and the file is gone! Deleting doesn't change the *file*. It takes a name out of the *folder*, and there she still has the `w`. So if somebody mustn't delete a file, look at the permissions of the folder it's in.

**4. Now you.** You see this on a server. What may the others do with the folder, and what can't they do? And which number is it?

```
drwxr-x--x 2 nina kitchen 40 Mar 10 09:20 recipes
```

<details><summary>Answer</summary>

The others have only the `x`: they may go in, but they can't see the list of files. Somebody who already knows the name `recipes/bread.txt` can open it, if the file itself allows that. It's like a corridor without signs on the doors. So it isn't a good way to hide something: names can be guessed.

The number is `751`: 4+2+1, then 4+1, then 1.

</details>

## Try it

Make the practice folder. In Ubuntu:

```bash
cd ~/course/courses/course8-linux
python3 linux_lab.py start 8d
```

The last lines tell you where it is. Go there with the `cd` line that you see.

```bash
ls -l
ls -ld orders
cat price-list.txt
./count-bikes.sh
```

**You should see** four lines with nine letters each, and then `Permission denied`: the script has no `x`. (`ls -ld` shows the folder itself, and not what's in it.) `./` means "here", as `.\` in 1e.

## Your turn

Lena made this folder in a hurry. Give everything the right permissions:

| File | What it should be |
|---|---|
| `salaries.txt` | only the owner may read and change it. Nobody else may do anything |
| `price-list.txt` | everybody may read it, only the owner may change it |
| `count-bikes.sh` | the owner may run it. Nobody else may change it |
| `orders` (the folder) | the owner may do everything, the group may look and go in, others nothing |

**Check the folder** as often as you like, from inside it: `../check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8d`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `chmod` changes nothing | the file is under `/mnt/c`: Windows' disk doesn't know these nine letters | work in your Linux home folder |
| you can't go into a folder, although you may read it | the `x` is missing | `chmod u+x` and the folder |
| `chmod -R 777 .` "repaired" it | now everything is open for everybody, and every file is a program | find out *who* needs *what*, and give only that |

## Explain it back
Why is `w` for others on a script worse than on a holiday photo?

<details><summary>One good answer</summary>A changed photo is annoying. A changed script runs, with the rights of whoever starts it. So the person who can change it can do everything that the other one may do.</details>

## Stop point
✅ Good place to stop, or carry on with [8e: users, groups and sudo](../8e_users_and_sudo/README.md).

## Optional challenge
Type `umask`. It's the reason why new files are `644`, and not `666`. Can you find out how it calculates? (Not graded.)

---
← [8c: small commands, put together](../8c_pipes/README.md) · Next: **[8e: users, groups and sudo →](../8e_users_and_sudo/README.md)**
