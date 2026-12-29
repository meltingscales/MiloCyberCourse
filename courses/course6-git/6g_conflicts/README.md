# 6g: Merge conflicts

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6g: merge conflicts**

**Time:** 35–50 min · **Before you start:** [6f: branches and merging](../6f_branches/README.md)

**Ready?** Can you merge a branch into main? If not, reread [6f](../6f_branches/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6f: on which branch are you when you merge something into main?
   <details><summary>Answer</summary>On main: you bring the other branch to where you are.</details>
2. From 6d: which command shows what will be in the next commit?
   <details><summary>Answer</summary><code>git diff --staged</code></details>
3. From 3e: a system lets you in, but you can't open a file. Which of the two failed: authentication or authorization?
   <details><summary>Answer</summary>Authorization. It knows who you are, but you may not do this.</details>

## Why it matters
Sooner or later, Git asks *you* to choose. People panic at that moment, click something, and a colleague's work is gone. You'll know what the signs mean.

## You will be able to
- say why a conflict happens
- read the conflict markers
- solve one, and leave nothing behind

## New words
- **[merge conflict](../../course0-computerFoundations/GLOSSARY.md#merge-conflict)**: two branches changed the same place, and Git asks you which version is right.

## The idea

**1. When does it happen?** Two people change *different* places: Git puts them together by itself. Two people change the **same place** in different ways: Git can't know who's right. It stops, and asks you. That's a conflict. It isn't an error, and nothing is broken.

**2. The signs.** Git writes both versions in the file, with signs around them:

![A file with a conflict: between the signs for HEAD and the row of equals signs is your side, and between the equals signs and the last sign is the other side](conflict.svg)

In words: from `<<<<<<< HEAD` to `=======` is how it is on *your* branch. From `=======` to `>>>>>>> spring-menu` is how it is on the branch that you're merging. The lines outside the signs are fine already.

Now you decide what the text *should* be. That can be the upper side, the lower side, or **something from both**. In this picture, the soup changed on one side and the price on the other, so the right answer is neither half. Ask the people, if you don't know.

VS Code puts buttons above it, like *Accept Current Change*. They're quick when one side is completely right. If not, edit the text yourself.

**3. Three steps out:**

```mermaid
flowchart LR
    M["git merge<br><b>CONFLICT</b>"] --> E["edit the file:<br>right text,<br>no signs left"] --> A["git add<br><i>it's solved</i>"] --> C["git commit"]
    M -->|"I'm lost"| X["git merge --abort<br><i>back to before</i>"]
```

In words: edit the file until it's right and the three signs are gone. `git add` tells Git that it's solved. Then commit. If you're lost: `git merge --abort` puts everything back, and you can try again.

`git status` helps here too: it lists the files under *Unmerged paths*, and names the next step.

## More examples

Read these if you're nervous about your first conflict. In two of the four there's more to think about than the signs.

**1. The same file, and no conflict.** On main, somebody changed the *first* line of `trip.txt`, on the branch `rain` somebody changed the *last* one. `git merge --no-edit rain` answers:

```
Auto-merging trip.txt
Merge made by the 'ort' strategy.
```

Now both changes are in the file. Two people in one file is fine. Only the same *place* is a conflict.

**2. Both added something at the end.** Nobody changed an old line, and it's a conflict all the same:

```
gloves
tape
<<<<<<< HEAD
coffee
=======
drill bits
>>>>>>> workshop
```

Both new lines want to be the third one, and Git doesn't know the order. Here both sides are right, so keep both: remove only the three lines with signs. The file then has `gloves`, `tape`, `coffee`, `drill bits`.

**3. No conflict, and still wrong.** Ann changes the first line of a page: `The meeting is in room 5.` Bo changes the last one: `Take the stairs next to room 2, it's right there.` Git merges it without a word. But the way at the bottom no longer leads to the room at the top. Git compares lines, and doesn't understand them. After each merge, read the result once.

**4. Now you.** You merge the branch `cleanup` into main. It's a list of open doors in the firewall (2h). What do you do?

```
port 443: open
<<<<<<< HEAD
port 8443: open only for 192.0.2.40
=======
port 8443: closed
>>>>>>> cleanup
```

<details><summary>Answer</summary>

You ask. "Take both" makes no sense here, because a port can't be open and closed. And you can't see in the file who's right: perhaps 192.0.2.40 is still needed, perhaps it was switched off last week. Look at who made the two commits and why (`git log`), and ask both of them. Until you know, `git merge --abort` puts everything back. If you have to choose at once, *closed* is safer, but somebody may not be able to work then.

</details>

## Try it

A conflict without a computer. Two people edit this line in their own copy: `Lunch is at 12:00 in the garden.`

* Ann writes: `Lunch is at 12:30 in the garden.`
* Bo writes: `Lunch is at 12:00 in the kitchen.`

Both had a reason. What should the line be? **You should see** that you can't choose one of the two: `Lunch is at 12:30 in the kitchen.` Git can't know that, and you can.

## Your turn

The sign on the shop's door was changed twice. Ruth, the director, says: *"In winter we're open on Saturday from **11 to 15**. And our new phone number is **555-0142**."*

1. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6g`, and go there with the `cd` line that you see.
2. You're on main. Type `git merge winter`. Git reports a conflict. Breathe.
3. Open the file with `code sign.txt`. Answer q1 and q2 in [`answers.txt`](answers.txt) *before* you repair it.
4. Make the sign right, without the signs of Git. Save, `git add sign.txt`, and `git commit -m "..."`.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Answer the other questions too, save, go back to the main course folder, and check: `py check.py 6g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `<<<<<<<` is on the website | somebody committed without removing the signs | search for `<<<<` before you commit |
| one of the two changes is missing | you clicked a button that takes one whole side | read both sides, line by line |
| `You have not concluded your merge` | you're still in the middle of it | `git status`: it says what's next |

## Explain it back
Why can't Git just take the newest version?

<details><summary>One good answer</summary>New isn't the same as right. The two people changed different things for good reasons, and the newest version knows nothing about the other one. Taking it would silently throw work away.</details>

## Stop point
✅ Good place to stop, or carry on with [6h: working with a server](../6h_remotes/README.md).

## Optional challenge
Start over with `again 6g`, and use `git merge --abort` in the middle. What does `git log --oneline --graph --all` say? (Not graded.)

---
← [6f: branches and merging](../6f_branches/README.md) · Next: **[6h: working with a server →](../6h_remotes/README.md)**
