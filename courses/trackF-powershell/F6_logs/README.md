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

## More examples

Optional: three traps of `-match`, and a night to judge. All the lines are made up.

**1. Two pieces from one line.** Each successful `-match` fills `$Matches` again, so the first catch is lost. Put it in a variable at once:

```powershell
$line = "2026-12-02 10:14:09 Printer=P3 Pages=120 Paper=A4"

if ($line -match "Printer=(\S+)") { $printer = $Matches[1] }
if ($line -match "Pages=(\S+)") { $pages = $Matches[1] }

Write-Output "$printer printed $pages pages"
Write-Output "Now in Matches: $($Matches[1])"
```

```text
P3 printed 120 pages
Now in Matches: 120
```

**2. The old catch that's still there.** The second line has no `Printer=`. What does the script say about it?

```powershell
foreach ($line in "Printer=P3 Pages=120", "Paper is empty", "Printer=P5 Pages=2") {
    $found = $line -match "Printer=(\S+)"
    Write-Output "$found $($Matches[1])"
}
```

```text
True P3
False P3
True P5
```

A `-match` that fails doesn't empty `$Matches`. So the line about the paper seems to belong to P3. That's why `$Matches[1]` belongs inside the `if`, where you know that the match worked.

**3. A pattern finds more than you meant.** Only connections to port 22 are asked for (that's how people manage a Linux server from far away).

```powershell
$log = "To=192.0.2.10 Port=22 Result=blocked", "To=192.0.2.10 Port=2222 Result=allowed", "To=192.0.2.11 Port=22 Result=allowed"

Write-Output "Without a space: $(@($log | Where-Object { $_ -match "Port=22" }).Count)"
Write-Output "With a space:    $(@($log | Where-Object { $_ -match "Port=22 " }).Count)"
```

```text
Without a space: 3
With a space:    2
```

`Port=2222` contains `Port=22` too. With the space behind it, the number has to end there. When you count something in a log, look at a few of the lines that you counted.

**4. Now you.** This goes on the whole night, always on the same account and from the same server in your own building. Would you call it brute force?

```
2026-12-05 01:00:03 EventID=4625 Account=svc-scan Source=10.0.0.40
2026-12-05 01:15:03 EventID=4625 Account=svc-scan Source=10.0.0.40
2026-12-05 01:30:03 EventID=4625 Account=svc-scan Source=10.0.0.40
2026-12-05 01:45:03 EventID=4625 Account=svc-scan Source=10.0.0.40
```

<details><summary>Answer</summary>

Probably not. There are many failures, but they aren't fast: exactly one every 15 minutes, to the second. That looks like a program with a timer that still has an old password saved. Somebody guessing would try much faster, and wouldn't be so regular.

It's still worth a message: "Did anybody change the password of `svc-scan` this week?" If nobody did, somebody has to look at that server.

</details>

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
