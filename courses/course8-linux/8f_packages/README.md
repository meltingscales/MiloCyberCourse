# 8f: Installing programs

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8f: installing programs**

**Time:** 25–40 min · **Before you start:** [8e: users, groups and sudo](../8e_users_and_sudo/README.md)

**Ready?** Can you say what `sudo` does? If not, reread [8e](../8e_users_and_sudo/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8e: which user number does root have?
   <details><summary>Answer</summary>0. The number counts, not the name.</details>
2. From 3f: how can you notice that a file was changed on the way?
   <details><summary>Answer</summary>Its hash is different.</details>
3. From 7i: which update goes first: the highest score, or the one that attackers use already?
   <details><summary>Answer</summary>The one that's being used, on a system that they can reach.</details>

## Why it matters
On Windows you search for a website, and hope that it's the right one. On Linux, one command installs a program from a place that your distribution looks after, and another one updates *everything*. That's one of the best security features there is.

## You will be able to
- install, update and remove programs
- find the security updates in a list
- say why `curl ... | sudo bash` is risky

## New words
- **[repository (packages)](../../course0-computerFoundations/GLOSSARY.md#repository-packages)**: the place that a distribution gets its programs from.

## The idea

**1. One trusted place.** A **package** is a program with everything that belongs to it. Ubuntu keeps tens of thousands of them in its **repository**. (The same word as in Git, but another thing.) The tool that gets them is `apt`:

```mermaid
flowchart LR
    U["Ubuntu's<br>repository"] -->|"a list of all packages,<br>with hashes, signed"| A["apt<br>on your PC"]
    U -->|"the package"| A
    A --> C{"signature right?<br>hash right?"}
    C -->|"yes"| I["installed"]
    C -->|"no"| S["stop"]
```

In words: apt gets a list with the hash of every package. The list has a digital signature, and your Ubuntu has the public key for it (3f, 6k). If somebody changes a package on the way, the hash is wrong, and apt stops.

**2. The commands.**

```bash
sudo apt update              # get the newest LIST. Installs nothing
apt list --upgradable        # what's newer than what I have?
sudo apt upgrade             # install the newer versions
apt search bicycle           # look for something
sudo apt install cowsay      # install
sudo apt remove cowsay       # remove
```

`update` is like getting the new catalogue, `upgrade` is ordering from it. So always the first one first.

In the list of upgradable packages, `-security` marks an update that closes a hole. Those don't wait. Ubuntu can install them by itself every day (*unattended-upgrades*). For a server, that's a good default.

**3. Other places.** Many websites say: `curl https://.../install.sh | sudo bash`. You can read that now: get a text from the internet, and let bash run it as root, unseen. Sometimes it's the official way. Then get the file first, read it, and check that you're on the right website (2d). Everything that comes from outside the repository, *you* have to update.

## More examples

A few optional cases about lists and sources. The package lines are made up, in the real format.

**1. One line, taken apart.** From `apt list --upgradable`:

```
curl/noble-updates,noble-security 8.5.0-2ubuntu10.9 amd64 [upgradable from: 8.5.0-2ubuntu10.6]
```

| Piece | Means |
|---|---|
| `curl` | the package |
| `noble-updates,noble-security` | where it comes from. `noble` is the name of this Ubuntu. `-security`: it closes a hole |
| `8.5.0-2ubuntu10.9` | the new version |
| `amd64` | the kind of processor |
| `upgradable from: ...10.6` | what you have now |

The program itself stays at 8.5.0. Only the part behind the `-` goes up: Ubuntu repairs the hole, and leaves the rest as it was. So "8.5.0 is old, it must have the hole" can be wrong. Look at the whole version.

**2. "Everything is up to date", and it wasn't.** Tim types only `sudo apt upgrade`, and there's nothing to do. Rosa types `sudo apt update` first, and then there are 14 packages. On both servers the same ones were missing. Tim's list was three weeks old, and compared with an old list, everything looks new. First the list, then the upgrade.

**3. Who takes care of it?** Two programs on one server:

| Installed | A hole is found. What happens? |
|---|---|
| `nginx`, with apt | the next `apt upgrade` brings the repaired version |
| a chat program, from a file on the maker's website | nothing. apt doesn't know it. Somebody has to read the news of that maker |

So write down everything that didn't come from the repository. That's the inventory from 7i again.

**4. Now you.** A guide says that this line installs a font. (Made up.) Read it from left to right, and say what you'd do instead.

```
curl https://fonts.example.net/get.sh | sudo bash
```

<details><summary>Answer</summary>

It gets a text from that website, and bash runs it at once, as root. Nobody has seen what's in it, and root may do everything. A font doesn't need that.

First look if Ubuntu has the font: `apt search` and its name. If not, get the file without running it, read it with `less`, and then decide. If you don't understand what it does, don't run it with `sudo`.

</details>

## Try it

```bash
sudo apt update
apt list --upgradable
apt show tree
```

**You should see** apt getting its lists, then what's newer (perhaps nothing), and then a description of a small program that you'll install now.

## Your turn

1. In Ubuntu: `cd ~/course/courses/course8-linux`, `python3 linux_lab.py start 8f`, and go there with the `cd` line that you see.
2. Install `tree`. It draws folders. Let it write to a file: `tree -L 1 / > folders.txt`, and look at that file with `cat`.
3. For fun: install `sl`, and type `sl`. (It's for people who type `ls` too fast.) Then remove it again. A program that nobody needs doesn't belong on a system.
4. In the folder is a list from the shop's server, `upgradable.txt`, for q3 and q4.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8f`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Unable to locate package` | a typing mistake, or your list is old | `sudo apt update`, then again |
| `Could not get lock` | another apt is running, often an automatic update | wait a few minutes. Don't delete the lock |
| `Permission denied ... are you root?` | installing changes the whole system | `sudo` in front |

## Explain it back
What's the difference between `apt update` and `apt upgrade`?

<details><summary>One good answer</summary>Update gets the newest list, and changes no program. Upgrade installs the newer versions from that list.</details>

## Stop point
✅ Good place to stop, or carry on with [8g: processes, and how to stop them](../8g_processes/README.md).

## Optional challenge
`less /var/log/apt/history.log` shows everything that apt ever did. When was `sl` on your system? (Not graded.)

---
← [8e: users, groups and sudo](../8e_users_and_sudo/README.md) · Next: **[8g: processes, and how to stop them →](../8g_processes/README.md)**
