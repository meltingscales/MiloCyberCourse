# 6d: Reading a diff

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6d: reading a diff**

**Time:** 30–45 min · **Before you start:** [6c: commits by typing](../6c_command_line/README.md)

**Ready?** Can you say what `git status` shows? If not, reread [6c](../6c_command_line/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6c: which command puts a file in the staging area?
   <details><summary>Answer</summary><code>git add</code> and the name of the file.</details>
2. From 0f: where do you begin reading a long message?
   <details><summary>Answer</summary>With the part that says what happened. For an error, that's the last line.</details>
3. From 3f: two versions of a file have different hashes. What do you know, and what don't you know?
   <details><summary>Answer</summary>You know <em>that</em> something changed. You don't know <em>what</em>.</details>

## Why it matters
A hash says *that* a file changed. A diff says *what*. One wrong digit in a bank account, one line in a firewall rule: the diff is where you see it, before it does any harm.

## You will be able to
- read a diff
- tell staged from unstaged changes
- look one last time before you commit

## New words
- **[diff](../../course0-computerFoundations/GLOSSARY.md#diff)**: the difference between two versions, line by line.

## The idea

**1. Reading a diff.** Git compares two versions, line by line:

![A diff of a file bikes.txt: the name of the file, a line with position numbers, an unchanged line, a red line with a minus sign and a green line with a plus sign](read-a-diff.svg)

In words: a line with `-` was there before. A line with `+` is there now. A line without a sign didn't change, and is only shown so you know where you are. You changed one word? Then you still see two lines: the old one with `-` and the new one with `+`.

The line with `@@` says where in the file it is. The rest at the top is for programs, and you can skip it.

**2. Three questions, three commands.** A diff always compares two places. These are 6b's three places:

| Question | Command | Compares |
|---|---|---|
| What did I change, and not stage yet? | `git diff` | folder and staging area |
| What will be in the next commit? | `git diff --staged` | staging area and last commit |
| What did that commit do? | `git show 9f2c41a` | that commit and the one before |

```mermaid
flowchart LR
    F["your folder"] <-->|"git diff"| S["staging area"] <-->|"git diff --staged"| H["last commit"]
```

In words: `git diff` compares your folder with the staging area, and `git diff --staged` compares the staging area with the last commit. So after `git add`, a change moves from the first one to the second.

Can a file be in both? Yes: if you stage it, and then change it again.

**3. The last look.** Make it a habit: `git diff --staged`, then commit. It takes ten seconds. It's how people find the wrong number, the forgotten test line, and the password that should never be there (6j).

## More examples

Four more diffs, for more practice in reading them. (The lines at the top of each one are left out here, up to the one with `@@`.)

**1. Only something new.** A new line has a `+`, and there's no `-` next to it:

```diff
@@ -1,3 +1,4 @@
 monday: Ines
 tuesday: Karl
 wednesday: Ines
+thursday: Moses
```

**2. A line that moved.** Somebody put Monday below Wednesday. Git has no sign for "moved":

```diff
@@ -1,4 +1,4 @@
-monday: Ines
 tuesday: Karl
 wednesday: Ines
+monday: Ines
 thursday: Moses
```

It's gone in one place, and new in another. So before you say "somebody deleted Monday!", look whether the same line comes back with a `+`.

**3. The last look, and what it's good for.** You want to leave the lights on for an hour longer. You tried something with the alarm too, and meant to put it back. `git diff --staged` says:

```diff
@@ -1,4 +1,4 @@
 door_locks_at = 19:00
-alarm = on
+alarm = off
 alarm_calls = security desk
-lights_off = 20:00
+lights_off = 21:00
```

Check each pair against what you *wanted* to do. The lights: yes. The alarm: no! Put it back in the file, save, `git add` it again, and look once more.

**4. Now you.** What did the entry cost before, what does it cost now, and for whom did nothing change?

```diff
@@ -1,3 +1,4 @@
 adults 12
 children 6
-parking free
+students 8
+parking 2
```

<details><summary>Answer</summary>

Nothing changed for adults (12) and children (6): these lines have no sign. Parking was free, and costs 2 now. Students are new, with 8. The `+students` line stands right below `-parking free`, but the two have nothing to do with each other. A `-` and a `+` next to each other aren't always "before and after", so read the words too.

</details>

## Try it

In the main course folder, look at your own newest commit:

```powershell
git show
```

**You should see** your name, the date, your message, and then the diff. `q` brings you back. (Long? `git show --stat` only gives the names of the files.)

## Your turn

Omar was in the middle of something, and had to go home. He says: *"Please commit the discount for me. I had already staged it. After that I may have typed something by accident."*

1. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6d`, and go there with the `cd` line that you see.
2. Look with `git status`, `git diff --staged` and `git diff`. Answer q1 to q3 in [`answers.txt`](answers.txt).
3. Commit **only what Omar staged**. So don't type `git add`.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Answer the other questions too, save, go back to the main course folder, and check: `py check.py 6d`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `git diff` shows nothing | everything is staged, or nothing changed | `git diff --staged` |
| the accident is in your commit | you typed `git add` first | `py git_lab.py again 6d` in `courses\course6-git` |
| `Binary files differ` | Git thinks that the file isn't text. In old PowerShell, `echo ... > file` makes such files | make text files in VS Code |

## Explain it back
A colleague shows you a diff with one red and one green line, and they look the same to you. What could be different?

<details><summary>One good answer</summary>Something small: a space, a capital, a zero for an o. Compare them letter by letter, as you did with the names of processes (0d). A diff never shows a line without a reason.</details>

## Stop point
✅ Good place to stop, or carry on with [6e: undoing things](../6e_undo/README.md).

## Optional challenge
Try `git diff --staged --word-diff` in the practice folder before a commit. When is that easier to read? (Not graded.)

---
← [6c: commits by typing](../6c_command_line/README.md) · Next: **[6e: undoing things →](../6e_undo/README.md)**
