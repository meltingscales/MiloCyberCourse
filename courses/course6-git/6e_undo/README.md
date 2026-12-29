# 6e: Undoing things

[README](../../../README.md) › [Courses](../../README.md) › [course6](../README.md) › **6e: undoing things**

**Time:** 35–50 min · **Before you start:** [6d: reading a diff](../6d_diff/README.md)

**Ready?** Can you say which change `git diff --staged` shows? If not, reread [6d](../6d_diff/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 6d: what does a line with a minus sign mean in a diff?
   <details><summary>Answer</summary>It was there before, and it isn't there any more.</details>
2. From 1d: what's the danger of <code>rm</code>?
   <details><summary>Answer</summary>It doesn't use the Recycle Bin.</details>
3. From 3k: why don't you wipe a computer right after an incident?
   <details><summary>Answer</summary>You destroy the evidence of what happened.</details>

## Why it matters
Everybody makes mistakes. The difference is whether you can say "give me one minute". And in security, *how* you undo something matters: the proof has to stay.

## You will be able to
- bring back an old version of a file
- take something out of the staging area
- undo a commit without hiding it

## New words
- **[revert](../../course0-computerFoundations/GLOSSARY.md#revert)**: a new commit that does the opposite of an old one.

## The idea

**1. First ask: how far did it get?** The three places again. For each of them there's another command:

| How far? | Command | What happens |
|---|---|---|
| only in your folder | `git restore plan.txt` | the last staged or committed version comes back. **Your changes are gone** |
| in the staging area | `git restore --staged plan.txt` | it's out of the box. The file itself doesn't change |
| in a commit | `git revert 9f2c41a` | a new commit does the opposite |

```mermaid
flowchart TD
    Q1{"Is it in<br>a commit?"} -->|"yes"| R["git revert"]
    Q1 -->|"no"| Q2{"Is it<br>staged?"}
    Q2 -->|"yes"| S["git restore --staged"] --> Q3{"Throw the change<br>away too?"}
    Q2 -->|"no"| Q3
    Q3 -->|"yes"| W["git restore<br>(can't be undone)"]
    Q3 -->|"no"| D["done"]
```

In words: in a commit? Then revert it. Only staged? Take it out of the staging area. And if you also want to lose the change itself, restore the file, but be sure, because that can't be undone.

**2. Revert adds, it doesn't erase.** Say commit `9f2c41a` deleted a line. `git revert 9f2c41a` makes a *new* commit that puts the line back:

```mermaid
flowchart LR
    A["Write the list"] --> B["Delete a line<br><b>9f2c41a</b>"] --> C["Add a title"] --> D["Revert:<br>Delete a line"]
```

In words: the wrong commit stays in the history. After it comes a commit that undoes it. The title, which came later, isn't touched.

That's what you want. Others may already have the old commit, and after an incident you want to *see* what happened (3k). Git normally opens an editor for the message; `git revert --no-edit 9f2c41a` skips that.

**3. What Git can't bring back:** anything that was never in a commit. So commit often. And you'll find `git reset --hard` on the internet as the answer to everything. It throws away commits *and* uncommitted work. Not needed in this course, and never typed in a panic.

## More examples

More ways to undo something. Skip them if you're ready for Lena's folder.

**1. A deleted file.** You deleted `keys.txt` in the explorer, and it was committed before. `git status` says:

```
Changes not staged for commit:
  (use "git add/rm <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	deleted:    keys.txt
```

For Git, deleting is a change like any other. `git restore keys.txt` undoes it, and the file is back.

**2. Restore brings back the *last known* version.** Which one is that, if you staged something in between?

| Step | `rooms.txt` says |
|---|---|
| in the last commit | `Room A: 20 chairs` |
| you change it, and type `git add rooms.txt` | `Room A: 25 chairs` |
| you change it again, and save | `Room A: 99 chairs` |
| `git restore rooms.txt` | `Room A: 25 chairs` |

You get 25, and not 20. Git looks in the staging area first. It's only the commit's version if nothing is staged.

**3. After a revert, the history is longer.** The badge rule was a mistake, and then somebody added a map. After `git revert --no-edit 984fa96`, `git log --oneline` shows:

```
1030057 Revert "Visitors wear a badge"
af72b22 Add the parking map
984fa96 Visitors wear a badge
06f31ba Write the visitor rules
```

Git wrote the message itself. The rule is gone from the file, and the map is still there. Anybody can see that there *was* such a rule, and when it ended.

**4. Now you.** A week later, the boss says: "The badges were right after all!" What can you do, without typing the rule again?

<details><summary>Answer</summary>

Revert the revert: `git revert --no-edit 1030057`. A revert is an ordinary commit, so you can undo it too, and the rule is back. The history now has the rule, the revert, and the revert of the revert. That looks funny, but it's exactly what happened.

</details>

## Try it

A small one in the main course folder. Open any `answers.txt` that you finished *and committed*, and type some nonsense at the end. Save. Then:

```powershell
git status
git restore courses\course0-computerFoundations\0a_operating_system\answers.txt
git status
```

(Change the path to the file that you chose.) **You should see** the file under "Changes not staged", and after the restore not any more. Look in VS Code: the nonsense is gone. This is GitHub Desktop's **Discard changes**, typed.

## Your turn

Lena's folder has three problems. From the main course folder: `cd courses\course6-git`, `py git_lab.py start 6e`, and go there with the `cd` line that you see. Start with `git status` and `git log --oneline`.

1. A cat walked over the keyboard: `rota.txt` is full of nonsense. Bring it back.
2. `offer-to-supplier.txt` is secret, and somebody staged it. Take it out of the staging area. Lena still needs the file.
3. Tom removed rules that "nobody needs", but one of them was about the alarm. Undo **that commit**, and keep everything that came after it.

**Check the folder** as often as you like, from inside it: `py ..\check.py`. When everything has an `x`, you get a code.

Then answer the questions in [`answers.txt`](answers.txt), save, go back to the main course folder, and check: `py check.py 6e`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `git restore` did nothing | the change was staged | first `git restore --staged`, then `git restore` |
| Vim opens after `git revert` | Git wants a message | type `:wq` and Enter. Next time: `--no-edit` |
| the holidays are gone | you reverted the last commit, and not Tom's | `py git_lab.py again 6e`, and choose the id with `git log --oneline` |

## Explain it back
Why is a revert better than making the wrong commit disappear?

<details><summary>One good answer</summary>Others may already have it, so it would come back or confuse them. And you keep the story: what went wrong, when, and how it was repaired.</details>

## Stop point
✅ Good place to stop, or carry on with [6f: branches and merging](../6f_branches/README.md).

## Optional challenge
Revert your revert. What's in `rules.txt` now, and what does the history look like? (Not graded.)

---
← [6d: reading a diff](../6d_diff/README.md) · Next: **[6f: branches and merging →](../6f_branches/README.md)**
