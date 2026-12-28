# F6: Reading a security log

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F6: reading a security log**

**Time:** 40–60 min · **Before you start:** [F5: a summary spreadsheet](../F5_report/README.md)

**Ready?** Can you say what `.Name` and `.Count` of a group are? If not, reread [F5](../F5_report/README.md) first.

## Remember?
1. In F5, what three things does each group from `Group-Object` have?
   <details><summary>Answer</summary><code>.Name</code> (what the rows have in common), <code>.Count</code> (how many) and <code>.Group</code> (the rows).</details>
2. In F3, how do you write "count is at least 5" as a condition?
   <details><summary>Answer</summary><code>$count -ge 5</code> (<code>-ge</code>: greater than or equal).</details>
3. From 0e: why is a pile of failed logons on `admin` more worrying than on `guest`?
   <details><summary>Answer</summary>An administrator account can change anything on the computer, so guessing its password is the big prize.</details>

## Why it matters
Someone tries 500 passwords at night. Windows writes down every single try, but nobody reads 50,000 lines by eye.

## You will be able to
- pull one piece of information out of each line of a text file
- count events per account and raise an alert past a limit
- recognise a password-guessing attack in a log

## New words
- **[log file](../../course0-computerFoundations/GLOSSARY.md#log-file)**: a text file where a program writes down what happened, one event per line.

## The idea

**1. Windows writes down every logon.** Event **4624** means someone logged on; **4625** means a logon *failed* (wrong password,
or no such user). One or two failures are typos. Dozens on one account in a few minutes is someone guessing passwords:
a **brute-force** attack. Spotting that is everyday security work. (The real Windows log is read with `Get-WinEvent`;
here you get a text export, `security.log`, so everyone has the same events.)

```mermaid
flowchart LR
    F["failed logons<br>on one account"] --> Q{"how many,<br>how fast?"}
    Q -->|"one or two"| T["probably a typo"]
    Q -->|"dozens, in<br>a few minutes"| B["a program is guessing:<br>brute force"]
```

In words: a failed logon alone means nothing. The number, and how fast they come, make the difference.

**2. Read a file line by line:** `Get-Content security.log` gives one line at a time, so `foreach ($line in Get-Content security.log)` works.

**3. `-match` asks "does this line contain this pattern?"** and can *capture* a piece of it:
```powershell
$line = "2026-12-01 08:15:02 EventID=4625 Account=jsmith Source=10.0.0.15"
$line -match "Account=(\S+)"      # True
$Matches[1]                        # jsmith
```
In the pattern, `\S+` means "one or more characters that aren't spaces", and the brackets mark the part to capture.
After a successful `-match`, `$Matches[1]` holds it. (That's all the pattern language you need here; course7 goes further.)

![The pattern lies under the line. Account= fits Account=, the brackets fit jsmith, and jsmith goes into $Matches[1]](capture.svg)

In words: `Account=` has to be in the line exactly like that. The part in brackets takes everything after it up to the next space, so `$Matches[1]` is `jsmith`.

**4. Then count:** a list of account names piped into `Group-Object` gives one group per name with its `.Count`, as in F5.

## Try it
```powershell
cd courses\trackF-powershell\F6_logs
Get-Content security.log | Select-Object -First 5
Get-Content security.log | Where-Object { $_ -match "EventID=4625" } | Measure-Object
```

## Your turn
Finish [`failed-logons.ps1`](failed-logons.ps1), run `.\failed-logons.ps1`, then check: `py check.py F6`.

## Common errors
| You see | It means | Fix |
|---|---|---|
| every account appears, with more events than you expected | you counted successful logons (4624) too | also require `$line -match "EventID=4625"` |
| `Cannot index into a null array` | `$Matches` is empty: the `-match` before it was false | use `$Matches[1]` only inside the `if` where `-match` succeeded |
| accounts in the wrong order | sort the groups | `Sort-Object Count -Descending` |
| an account with exactly 5 has no ALERT | "5 or more" | use `-ge 5`, not `-gt 5` |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F6`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague sees three failed logons for `kim` at 8:59 on a Monday, and wants to raise an alarm. What do you say?

<details><summary>One good answer</summary>Three are probably typos, after a weekend. I'd look at how many there are, how fast they came, and from which computer. Dozens in a few minutes would be an attack.</details>

## Stop point
✅ Good place to stop. You just did a small piece of a security analyst's job.

## Optional challenge
Also count failures per **Source** address: an attacker usually guesses from one address, a forgetful user from their own PC.

---
← [F5: a summary spreadsheet](../F5_report/README.md) · Next: **[F7: Word to text →](../F7_docx_to_text/README.md)**
