# 7i: Which update first?

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7i: which update first?**

**Time:** 30–45 min · **Before you start:** [7h: watching the network](../7h_dns_and_http/README.md)

**Ready?** Can you say what decides which update goes first? If not, reread [3i](../../course3-securityFoundations/3i_patches_and_backups/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7h: what are two signs of a beacon?
   <details><summary>Answer</summary>An exact rhythm, and names with random letters in front.</details>
2. From 3i: why do many attacks come right after an update is published?
   <details><summary>Answer</summary>The update shows where the hole is, and many people wait.</details>
3. From 3b: how do you calculate a risk?
   <details><summary>Answer</summary>Likelihood times impact.</details>

## Why it matters
Every week, hundreds of new security holes are published. No company can repair them all at once. Knowing which one comes first is worth more than knowing a hundred details.

## You will be able to
- read a warning about a hole
- find out which of your computers it's about
- put updates in a sensible order

## New words
- **[CVE](../../course0-computerFoundations/GLOSSARY.md#cve)**: the public number of one security hole, like CVE-2026-12345.
- **[CVSS score](../../course0-computerFoundations/GLOSSARY.md#cvss-score)**: how bad a hole is by itself, from 0 to 10.

## The idea

> 🎫 **From Omar, the administrator:** "Five warnings came in this morning, and I have one hour. Which ones do I do?"

**1. Every hole has a number.** When a hole is found in a program, it gets a number that the whole world uses: a **CVE**, with the year and a number. So everybody knows that they're talking about the same thing. The warning says which versions have the hole, and in which version it's fixed.

Versions are read part by part, as whole numbers. **3.10 is newer than 3.9**, because 10 is more than 9. It isn't a decimal number!

**2. The score isn't the order.** The **CVSS score** says how bad the hole is *by itself*, from 0 to 10. Above 9 is critical. But it doesn't know your company. Ask four questions, in this order:

```mermaid
flowchart TD
    A{"Do we have it,<br>in that version?"} -->|"no"| X["done: not for us"]
    A -->|"yes"| B{"Are attackers<br>using it now?"}
    B -->|"yes"| C{"Can they reach it<br>from the internet?"}
    B -->|"no"| D["plan it by score:<br>high ones this week,<br>low ones this month"]
    C -->|"yes"| E["now"]
    C -->|"no"| F["today or tomorrow"]
```

In words: first, do we have this program in that version? If not, you're done. Are attackers already using the hole, and can they reach our machine from the internet? Then do it now. All the rest can be planned, with the highest score first.

It's 3b's risk again: the score is the *impact*, and "used now" and "reachable" are the *likelihood*.

**3. You can't protect what you don't know you have.** For the first question, you need a list of all computers and programs with their versions: an **inventory**. Without it, every warning costs a day of searching.

**4. If you can't update yet**, close the door in the meantime (3c): turn the service off, take it off the internet, or let only known addresses in. And write down that it's temporary.

## More examples

Optional warnings from another office, all made up, with the numbers EX-90 to EX-93.

**1. "All versions before 5.2.10".** Are these three affected?

| Installed | Compare | Affected? |
|---|---|---|
| 5.2.9 | 5 = 5, 2 = 2, 9 is less than 10 | yes |
| 5.10.0 | 5 = 5, 10 is more than 2 | no. The last part doesn't count any more |
| 5.2.10 | the same | no: "before" doesn't include it, and it's the repaired version |

**2. One hole, two computers.** EX-90 is a hole in a print server program, score 8.1, and attackers are using it now. The office has it twice:

| Computer | Reachable from the internet? | When? |
|---|---|---|
| `PRINT-HALL` | yes, somebody opened a port for a supplier years ago | now |
| `PRINT-2` | no | today or tomorrow |

The same score, the same program, and two different answers. The score belongs to the hole. *When* belongs to the computer. And a new question comes up: does that supplier still need the open port? Closing it takes one minute.

**3. "Not for us", really?** EX-91 is about the program *QuickScan*. You search the inventory for it: no result. But the inventory is from last summer. Ask before you cross it off: when was the list last checked, and who may install programs? A short question to the ticket office, and it turns out that they installed QuickScan in autumn. An old inventory answers with confidence, and it's wrong.

**4. Now you.** You have all three programs, in versions that are affected. Which order, and why?

* **EX-91** QuickScan: score 9.4. No attacks known. On one PC that nobody can reach from outside.
* **EX-92** the museum's web shop: score 7.0. Attackers are using it now. On the internet.
* **EX-93** a drawing program: score 4.1. No attacks known. On five PCs.

<details><summary>Answer</summary>

EX-92, EX-91, EX-93. The web shop comes first, and now, although its score is lower: it's used *and* reachable. QuickScan has the highest score, but there's no attack yet and no way in from outside, so it's planned for this week. The drawing program can wait for this month's round.

</details>

## Try it

See what's waiting on your own PC:

```powershell
winget upgrade
```

This only *shows* a list, with your version and the new one. Compare one of them by hand: which part of the version changed? (Mac: **System Settings → General → Software Update**.)

The American agency CISA keeps a public list of holes that are being used *right now*. Search for "CISA known exploited vulnerabilities", and look at the newest three. Do you have any of those programs?

## Your turn

The computers of Harbor Bikes are in [`inventory.csv`](inventory.csv), and this morning's warnings are in [`advisories.txt`](advisories.txt). Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7i`.

(A spreadsheet may show version 11.10 as 11.1. Open the file in VS Code to see what's really in it.)

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "3.9 is more than 3.10" | you read it as a decimal number | compare part by part: 3 and 3, then 9 and 10 |
| starting with the highest score | maybe you don't even have that program | first the inventory |
| "no attacks known, so never mind" | they often start a few days later | plan it, and do it |

## Explain it back
Why can a hole with score 7 be more urgent than one with score 9?

<details><summary>One good answer</summary>If attackers are using the 7 right now, on a machine that they can reach, it's urgent. The 9 may be in a program that you don't have, or on a machine that nobody can reach.</details>

## Stop point
✅ Good place to stop, or carry on with [7j: one timeline from three clocks](../7j_timeline/README.md).

## Optional challenge
Make an inventory of your own things: PC, phone, router, TV. Which ones still get updates? When did the router get its last one? (Not graded.)

---
← [7h: watching the network](../7h_dns_and_http/README.md) · Next: **[7j: one timeline from three clocks →](../7j_timeline/README.md)**
