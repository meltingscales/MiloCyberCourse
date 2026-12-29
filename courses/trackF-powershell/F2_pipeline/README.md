# F2: Objects and the pipeline

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F2: objects and the pipeline**

**Time:** 30–45 min · **Before you start:** [F1: your first script](../F1_first_script/README.md)

**Ready?** Can you run a `.ps1` script from its own folder? If not, reread [F1](../F1_first_script/README.md) first.

## Remember?
1. In F1, what was `$ProjectName`, and why put the project name in it?
   <details><summary>Answer</summary>A variable. You write the name once, and every line that uses <code>$ProjectName</code> follows when you change it.</details>
2. Which course1 command lists the files in the current folder?
   <details><summary>Answer</summary><code>ls</code>. In PowerShell it's a short name for <code>Get-ChildItem</code>, which this lesson uses.</details>
3. From 0b: can you trust a file's extension to tell you what's inside?
   <details><summary>Answer</summary>No. It's only part of the name. <code>invoice.pdf.exe</code> is a program dressed up as a PDF.</details>

## Why it matters
"The disk is full. What's taking all the space?" With objects and a pipeline, that's one line instead of an hour of clicking.

## You will be able to
- treat a command's output as objects with properties, not just text
- chain commands with `|` to sort, pick and add up

## New words
- **[object](../../course0-computerFoundations/GLOSSARY.md#object)** and **[property](../../course0-computerFoundations/GLOSSARY.md#property)**: a bundle of facts about one thing, and one of those facts (`$file.Length`).
- **[pipeline](../../course0-computerFoundations/GLOSSARY.md#pipeline)**: commands joined with `|`, each handing its output to the next.
- **[cmdlet](../../course0-computerFoundations/GLOSSARY.md#cmdlet)**: a PowerShell command, named verb-noun.

## The idea

**1. PowerShell commands hand over objects.** `Get-ChildItem` doesn't just print names: it gives you one *object* per file,
and each object carries *properties*: `Name`, `Length` (the size in bytes), `Extension`, `LastWriteTime` and more.
Think of a spreadsheet: each file is a row, each property a column.

**2. The pipeline `|` passes those objects along**, like an assembly line:
```powershell
Get-ChildItem -Path files -File | Sort-Object Length -Descending | Select-Object -First 3
```
lists the files, sorts them by size (biggest first), and keeps the first three. Each station only does one job.

![Four files go through Sort-Object, which puts the biggest on top, and then through Select-Object -First 2, which keeps two](pipeline.svg)

In words: `Get-ChildItem` puts four files on the belt. `Sort-Object` changes their order. Here `Select-Object` keeps the first two, `song.mp3` and `film.mp4`. All the way, they're objects with a `Name` and a `Length`.

**3. Doing something with each object.** `ForEach-Object { ... }` runs the part in `{ }` once per object, and inside it `$_` means
"the object we're on now". `"$($_.Name) $($_.Length)"` builds a line of text from two properties. (The extra `$( )` is
needed inside quotes whenever you use a dot.)

**4. Adding up.** `Measure-Object -Property Length -Sum` gives one object with `.Count` (how many) and `.Sum` (the total).

## More examples

Extra practice, if you want it. These examples need no files: they send words and numbers through the pipeline. A comma between them makes a list.

**1. Words have properties too.** `Length` of a file is its size in bytes. `Length` of a text is its number of characters.

```powershell
"mop", "printer", "desk" | Sort-Object Length | ForEach-Object { "$_ has $($_.Length) letters" }
```

```text
mop has 3 letters
desk has 4 letters
printer has 7 letters
```

`$_` alone is the whole object, here the word. With a dot you ask for one property, and then the `$( )` is needed.

**2. The order of the stations matters.** You want the two highest numbers of printed pages. Both lines use the same two cmdlets:

```powershell
$pages = 40, 7, 95, 12
Write-Output "Pick first, then sort:"
$pages | Select-Object -First 2 | Sort-Object -Descending
Write-Output "Sort first, then pick:"
$pages | Sort-Object -Descending | Select-Object -First 2
```

```text
Pick first, then sort:
40
7
Sort first, then pick:
95
40
```

The first one took 40 and 7, because they stood in front, and only then sorted them. No error, just a wrong answer. (Plain numbers have no columns, so `Sort-Object` needs no property name.)

**3. A practice list of bad passwords.** Which three are the longest?

```powershell
"sunshine", "qwerty", "welcome2026", "letmein", "iloveyou12" |
    Sort-Object Length -Descending |
    Select-Object -First 3 |
    ForEach-Object { "$($_.Length) characters: $_" }
```

```text
11 characters: welcome2026
10 characters: iloveyou12
8 characters: sunshine
```

A line may end with `|`: PowerShell knows that more is coming. By the way, long isn't enough: `welcome2026` is the longest here, and one of the first that an attacker tries.

**4. Now you.** What does this print? Follow the numbers from station to station.

```powershell
$result = 30, 8, 19, 45 | Sort-Object -Descending | Select-Object -First 3 | Measure-Object -Sum
Write-Output "$($result.Count) numbers, $($result.Sum) in total"
```

<details><summary>Answer</summary>

```text
3 numbers, 94 in total
```

After sorting: 45, 30, 19, 8. The first three go on, and the 8 stays behind. So `Measure-Object` only ever sees three numbers: 45 + 30 + 19 = 94.

</details>

## Try it
```powershell
cd courses\trackF-powershell\F2_pipeline
Get-ChildItem files | Select-Object Name, Length, Extension
Get-ChildItem files | Sort-Object Length
(Get-ChildItem files | Measure-Object -Property Length -Sum).Sum
```

## Your turn
Finish [`biggest.ps1`](biggest.ps1): the comment at the top gives the exact output. Run it with `.\biggest.ps1`, then check:
`py check.py F2`. The grader also tries folders full of different files.

## Common errors
| You see | It means | Fix |
|---|---|---|
| a line like `@{Name=song.mp3; Length=58543}` | you printed the whole object | build the text yourself: `"$($_.Name) $($_.Length)"` |
| `song.mp3.Length` instead of a number | the dot was outside `$( )` | write `$($_.Length)`, not `$_.Length`, inside quotes |
| smallest files first | sorting goes small → big by default | add `-Descending` |
| `Cannot find path ...\files` | wrong folder (1e) | `cd` into the lesson folder first |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F2`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What's the difference between a list of file names as text, and what `Get-ChildItem` gives you?

<details><summary>One good answer</summary>Text is only letters. Get-ChildItem gives objects, and each one knows its name, size and date. So the next command can sort or add up without searching in the text.</details>

## Stop point
✅ Good place to stop, or carry on with F3.

## Optional challenge
List the files *modified most recently* instead: which property holds the date? (`Get-ChildItem files | Get-Member` lists them all.)

---
← [F1: your first script](../F1_first_script/README.md) · Next: **[F3: tidy a downloads folder →](../F3_tidy_downloads/README.md)**
