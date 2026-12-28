# 7e: Did this file change?

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7e: did this file change?**

**Time:** 35–50 min · **Before you start:** [7d: reading a certificate](../7d_certificates/README.md)

**Ready?** Can you say why the same file always has the same hash? If not, reread [3f](../../course3-securityFoundations/3f_encode_hash_encrypt/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7d: which three things do you check in a certificate?
   <details><summary>Answer</summary>The name, the dates, and who signed it.</details>
2. From 3f: what happens to the hash, if you change one letter of a file?
   <details><summary>Answer</summary>It becomes completely different.</details>
3. From 3k: why don't you delete a strange file right away?
   <details><summary>Answer</summary>It's evidence: it can show what happened and how they got in.</details>

## Why it matters
Attackers change small things in quiet places: one digit in an account number, one extra file on a web server. Nobody sees that by looking. Hashes do.

## You will be able to
- make a list of hashes of a folder
- find files that were changed, added or removed
- say where such a list has to be kept

## New words
- **[baseline](../../course0-computerFoundations/GLOSSARY.md#baseline)**: a record of how things are when all is well, to compare with later.

## The idea

> 🎫 **From Ruth, the director:** "A customer says that something is odd on our website. It looks normal to me. Can you check if somebody changed it?"

**1. Two lists.** When everything is fine, you make a list of all files with their hashes. That's the **baseline**. Later you make the list again, and compare:

![Two lists of files next to each other, the baseline and today. The hash of news.html is different: changed. The file map.svg is only in the baseline: gone. The file test.js is only in today's list: new. All other lines are equal.](compare.svg)

In words: the same name with a different hash means **changed**. A name that's only in the old list is **gone**. A name that's only in the new list is **new**. All the others are the same, and you don't have to open them.

You don't need to compare all 64 characters. The first six or eight are enough to *see* a difference by eye.

**2. Then think.** A change isn't an attack by itself. Files change when people work. So for each difference, ask: who changed it, was it planned, and when? What nobody can explain, you look at.

A new *program* on a web server that nobody knows is the most serious one. It could be a **back door**: a way in that the attacker left behind.

**3. Keep the baseline somewhere else.** It's 3j's rule about logs again: whoever can change the files, can also change a list that's lying next to them.

```mermaid
flowchart LR
    W["website"] -->|"hashes, when<br>all is well"| B["baseline<br>on another computer"]
    W -->|"hashes, today"| T["today's list"]
    B --> C{"the same?"}
    T --> C
    C -->|"yes"| O["nothing changed"]
    C -->|"no"| Q["who, why, when?"]
```

In words: make the baseline on a good day and keep it on another computer. Compare it with today's list. For every difference, ask who, why and when.

Companies let a program do this every hour. It's called *file integrity monitoring*, and it's exactly what you're about to do by hand.

## Try it

```powershell
cd courses\course7-practicalSecurity
py desk.py hashes 7e_did_it_change\website
```

Windows can do it without our tool too, one file at a time or many:

```powershell
Get-FileHash 7e_did_it_change\website\* | Format-List
```

(It writes the same hashes in capitals. That makes no difference.) On a Mac: `shasum -a 256 7e_did_it_change/website/*`, on Linux `sha256sum`.

## Your turn

1. Compare the hashes that you just made with [`baseline.txt`](baseline.txt), which was made on 1 December.
2. Open the changed file in VS Code, and next to it [`pay-original.txt`](pay-original.txt). VS Code can compare them for you: right-click the first one in the list on the left, **Select for Compare**, then right-click the other one, **Compare with Selected**.
3. Answer the questions in [`answers.txt`](answers.txt), save, go back with `cd ..\..`, and check: `py check.py 7e`.

Look at the files, but don't save them.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| all hashes are different | the files were changed on your computer | in GitHub Desktop, right-click them and choose **Discard changes** |
| "There's no folder ..." | your terminal is somewhere else | `cd courses\course7-practicalSecurity` from the main course folder |
| "the page looks normal, so it's fine" | a page looks the same with a different account number | trust the hash, then compare the text |

## Explain it back
How do you find one changed file among ten thousand, without opening them?

<details><summary>One good answer</summary>Compare a list of hashes from a good day with a list from today. Only the lines that differ need a look.</details>

## Stop point
✅ Good place to stop, or carry on with [7f: who can open what?](../7f_permissions/README.md).

## Optional challenge
Make a baseline of a folder of your own, change one letter in one file, and make the list again. Then use VS Code's compare on the two lists. (Not graded.)

---
← [7d: reading a certificate](../7d_certificates/README.md) · Next: **[7f: who can open what? →](../7f_permissions/README.md)**
