# F5: A summary spreadsheet

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F5: a summary spreadsheet**

**Time:** 40–60 min · **Before you start:** [F4: CSV in, CSV out](../F4_csv_filter/README.md)

**Ready?** Can you keep only some rows of a CSV with `Where-Object`? If not, reread [F4](../F4_csv_filter/README.md) first.

## Remember?
1. In F4, why did you write `[int]$_.days_since_patch` and not just `$_.days_since_patch`?
   <details><summary>Answer</summary>Everything in a CSV is text. <code>[int]</code> turns it into a number, so comparing and sorting work like numbers.</details>
2. In F2, which cmdlet adds up a column, and which property holds the total?
   <details><summary>Answer</summary><code>Measure-Object -Property Length -Sum</code>; the total is in <code>.Sum</code>.</details>
3. From 1e: your script reads `tickets.csv`. Why would it fail if you ran it from the main course folder?
   <details><summary>Answer</summary>A plain file name is looked for in the current folder, and <code>tickets.csv</code> isn't there.</details>

## Why it matters
Your manager doesn't want 300 tickets. They want five lines: which team has how much work, and where it's urgent.

## You will be able to
- group rows and add up each group, like a pivot table in Excel
- build new rows with the columns you choose
- save a report as a spreadsheet and as a web page

## New words
No new glossary words: this lesson combines F2 and F4 in a new way.

## The idea

**1. Grouping is a pivot table.** `Group-Object -Property team` puts the rows into one pile per team. Each pile has
`.Name` (the team), `.Count` (how many rows) and `.Group` (the rows themselves).

**2. Make a new row for each group** with `[pscustomobject]@{ ... }`. You name the columns, in order:
```powershell
Import-Csv tickets.csv | Group-Object -Property team | ForEach-Object {
    [pscustomobject]@{
        team    = $_.Name
        tickets = $_.Count
    }
}
```
For a total, measure the group's rows: `($_.Group | Measure-Object -Property hours -Sum).Sum`. To count only some of them,
filter first and count: `@($_.Group | Where-Object { $_.priority -eq "high" }).Count`. (The `@( )` makes sure you get 0 or 1,
not nothing, when only one or no rows match.)

![Six tickets go into three piles, one for each team. Each pile becomes one new row with the team and the number of tickets](piles.svg)

In words: `Group-Object` makes the piles: Finance has 2 tickets, Sales 3 and Support 1. The numbers in the piles are the hours, because the rows are still there, in `.Group`. Then `[pscustomobject]` makes one new row for each pile.

**3. Two outputs from the same rows:** `Export-Csv` makes the spreadsheet, and `ConvertTo-Html | Set-Content -Path summary.html`
makes a web page with the same table, ready to email or open in a browser.

## Try it
```powershell
cd courses\trackF-powershell\F5_report
Import-Csv tickets.csv | Group-Object -Property team
Import-Csv tickets.csv | Group-Object -Property team | ForEach-Object { $_.Name + " has " + $_.Count }
```

## Your turn
Finish [`summary.ps1`](summary.ps1), run `.\summary.ps1`, open `summary.csv` in Excel and `summary.html` in your browser.
Then check: `py check.py F5`.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `tickets` column says `System.Object[]` | you put `$_.Group` where you meant `$_.Count` | `.Count` is the number of rows |
| `high_priority` is empty for one team | no `@( )` around a single result | write `@(...).Count` |
| teams in a random order | sort the groups | `Group-Object ... \| Sort-Object Name` |
| the HTML page is one long line of text | you piped text, not the rows | pipe `$summary` (the objects) into `ConvertTo-Html` |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F5`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

You know pivot tables from spreadsheets. What are the three steps of the same thing in PowerShell?

<details><summary>One good answer</summary>Group-Object makes one pile for each value. Then you count or add up inside each pile. And you make one new row for each pile, with the columns that you choose.</details>

## Stop point
✅ Good place to stop.

## Optional challenge
Add an `average_hours` column: total hours divided by tickets, rounded with `[math]::Round(..., 1)`.

---
← [F4: CSV in, CSV out](../F4_csv_filter/README.md) · Next: **[F6: reading a security log →](../F6_logs/README.md)**
