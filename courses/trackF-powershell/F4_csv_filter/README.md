# F4: CSV in, CSV out

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F4: CSV in, CSV out**

**Time:** 40–60 min · **Before you start:** [F3: tidy a downloads folder](../F3_tidy_downloads/README.md)

**Ready?** Can you write an `if` with `-in` or `-ne`? If not, reread [F3](../F3_tidy_downloads/README.md) first.

## Remember?
1. In F3, what does `foreach ($file in $files) { ... }` do?
   <details><summary>Answer</summary>It runs the code in <code>{ }</code> once for each item, with <code>$file</code> being the current one.</details>
2. In F2, inside `ForEach-Object { }`, how do you read the `Name` property of the current object?
   <details><summary>Answer</summary><code>$_.Name</code></details>
3. From 1c: is `assets.csv` a relative or an absolute path, and where will PowerShell look for it?
   <details><summary>Answer</summary>Relative: PowerShell looks in the current folder.</details>

## Why it matters
Computers that didn't get updates are the first ones an attacker tries. The list of all computers has 400 rows, and you need the 12 that matter.

## You will be able to
- read a spreadsheet saved as CSV, filter its rows, and save a new one
- explain why "100" can sort before "31", and fix it

## New words
- **[CSV](../../course0-computerFoundations/GLOSSARY.md#csv)**: a spreadsheet saved as plain text, columns split by commas.

## The idea

**1. A CSV row becomes an object.** `Import-Csv assets.csv` gives one object per row, and each column is a property:
`$_.owner`, `$_.days_since_patch`. Everything you learned in F2 works on spreadsheets too.

**2. Keep the rows you want** with `Where-Object { <condition> }`:
```powershell
Import-Csv assets.csv | Where-Object { $_.os -eq "Windows 10" }
```
Join conditions with `-or` ("either") and `-and` ("both").

![Four computers. Only the two rows with Windows 10 are left after Where-Object](where.svg)

In words: `Where-Object` asks the question for each row. If the answer is yes, the whole row goes on, with all its columns. If not, it's left out. The file `assets.csv` itself doesn't change.

**3. Everything in a CSV is text.** So `"100"` and `"31"` are compared like words, letter by letter, and `"100"` comes first because
`1` is less than `3`. Put `[int]` in front to turn the text into a number: `[int]$_.days_since_patch -gt 30`.
To sort by the number: `Sort-Object { [int]$_.days_since_patch } -Descending`.

![The same four values, biggest first. As text: 6, 44, 31, 100. As numbers: 100, 44, 31, 6](text-or-number.svg)

In words: as text, 6 is on top and 100 at the bottom, because text is compared from the first character on, and 1 comes before 6. As numbers, 100 is on top.

**4. Save it:** `Select-Object computer, owner, ...` keeps those columns in that order, and
`Export-Csv -Path needs_attention.csv -NoTypeInformation` writes the file. (Without `-NoTypeInformation`, Windows PowerShell
adds a strange first line, `#TYPE ...`, that Excel shows as a row.)

This is the job behind every "which machines are behind on updates?" report in an IT team.

## More examples

Optional, with other spreadsheets. Each script first makes its own small CSV file, so you can see all of its rows.

**1. The same list, without the private column.** You may share the phone list, but not the home addresses.

```powershell
Set-Content -Path phones.csv -Value "name,address,phone", "Noor,Mill Lane 4,555-0101", "Sam,Dock Road 9,555-0102"

Import-Csv phones.csv |
    Select-Object phone, name |
    Export-Csv -Path phones-to-share.csv -NoTypeInformation
```

Now `cat phones-to-share.csv` shows:

```
"phone","name"
"555-0101","Noor"
"555-0102","Sam"
```

The address isn't hidden, it's really not in the new file. `Export-Csv` puts quotes around everything. Excel understands them and doesn't show them.

**2. "9 is more than 10."** As text, it is:

```powershell
"9" -gt "10"
[int]"9" -gt [int]"10"
```

```text
True
False
```

`-gt` looks at what stands on its left. If that's text, it compares text. No error tells you, so with a CSV, think of `[int]` at every `-gt` and `-lt`.

**3. The empty cell.** Which servers had no backup for more than 7 days? Nobody knows it for `web`, so its cell is empty.

```powershell
Set-Content -Path backups.csv -Value "server,days_since_backup", "mail,2", "web,", "files,11"

Import-Csv backups.csv |
    Where-Object { [int]$_.days_since_backup -gt 7 } |
    ForEach-Object { "Late: $($_.server)" }

Import-Csv backups.csv |
    Where-Object { $_.days_since_backup -eq "" } |
    ForEach-Object { "Unknown: $($_.server)" }
```

```text
Late: files
Unknown: web
```

`[int]""` is 0, so `web` looks as if it was saved today. The first question alone would have missed it. "We don't know" deserves its own line in a report.

**4. Now you.** Four visitors. Who is in the result?

```powershell
Set-Content -Path visitors.csv -Value "name,floor,hours", "Ada,2,1", "Bo,3,9", "Cem,2,10", "Dee,1,8"

Import-Csv visitors.csv |
    Where-Object { $_.floor -eq "2" -or [int]$_.hours -gt 8 } |
    ForEach-Object { $_.name }
```

<details><summary>Answer</summary>

```text
Ada
Bo
Cem
```

Ada is on floor 2, and for `-or` that's enough. Bo stayed for 9 hours. Cem fits both, and is still there only once. Dee isn't on floor 2, and 8 isn't more than 8.

</details>

## Try it
```powershell
cd courses\trackF-powershell\F4_csv_filter
Import-Csv assets.csv | Format-Table
Import-Csv assets.csv | Where-Object { [int]$_.disk_free_gb -lt 20 }
```

## Your turn
Finish [`patch-report.ps1`](patch-report.ps1), run `.\patch-report.ps1`, and open `needs_attention.csv` in Excel or VS Code.
Then check: `py check.py F4`.

## Common errors
| You see | It means | Fix |
|---|---|---|
| a computer with 6 days listed above one with 44 | sorted as text | sort by `{ [int]$_.days_since_patch }` |
| a yellow warning that `NoTypeInformation` is obsolete | you have a newer PowerShell 7, which doesn't need it any more | nothing: the file is right. Keep it, because Windows PowerShell 5.1 still needs it |
| a first line `#TYPE System.Management.Automation.PSCustomObject` | Windows PowerShell's extra line | add `-NoTypeInformation` to `Export-Csv` |
| the columns are in a different order, or `os` is still there | `Select-Object` decides the columns | `Select-Object computer, owner, days_since_patch, disk_free_gb` |
| `Export-Csv : The process cannot access the file` | the CSV is open in Excel | close it in Excel, run again |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F4`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A colleague sorts a CSV by days, and says: "The longest is 9 days." But you saw a 120 in the file. What happened?

<details><summary>One good answer</summary>The days were sorted as text, and 9 comes after 1. With [int] in front, they're compared as numbers, and 120 is on top.</details>

## Stop point
✅ Good place to stop.

## Optional challenge
Also list each computer's `os` in the report, then try `Import-Csv assets.csv | Group-Object os` and see what it gives (that's F5's idea).

---
← [F3: tidy a downloads folder](../F3_tidy_downloads/README.md) · Next: **[F5: a summary spreadsheet →](../F5_report/README.md)**
