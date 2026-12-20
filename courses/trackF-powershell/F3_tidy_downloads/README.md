# F3: Tidy a downloads folder

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F3: tidy a downloads folder**

**Time:** 40–60 min · **Before you start:** [F2: objects and the pipeline](../F2_pipeline/README.md)

## Remember?
1. In F2, what did the `|` between two commands do?
   <details><summary>Answer</summary>It passed the objects from the first command to the second, one after another.</details>
2. From 1d: what's the difference between `cp` and `mv`?
   <details><summary>Answer</summary><code>cp</code> copies and leaves the original; <code>mv</code> moves, so the original is gone.</details>
3. From 0b: which folder should a file called `invoice.pdf.exe` end up in, *Documents* or *Programs*?
   <details><summary>Answer</summary>Programs. Its real extension is the last one, <code>.exe</code>: it's a program pretending to be a PDF.</details>

## You will be able to
- repeat steps for every file with a `foreach` loop
- choose what to do with `if`, `elseif` and `else`
- count things with a variable

## New words
- **[loop](../../course0-computerFoundations/GLOSSARY.md#loop)**: code that repeats once per item.
- **[condition](../../course0-computerFoundations/GLOSSARY.md#condition)**: a yes/no question that decides which code runs.

## The idea

**1. A loop does the same steps for each item.**
```powershell
foreach ($file in Get-ChildItem -Path downloads -File) {
    Write-Output $file.Name
}
```
The part in `{ }` runs once per file, and each time `$file` is the next one. (It's `ForEach-Object` from F2, written as a block
that's easier to fill with several steps.)

**2. `if` picks one path.** Like a sorting rule at a post office:
```powershell
if ($file.Extension -in ".jpg", ".png") {
    $folder = "Images"
} elseif ($file.Extension -in ".exe", ".msi") {
    $folder = "Programs"
} else {
    $folder = ""
}
```
Only the first matching branch runs. `-in` checks whether the value is in the list, ignoring upper/lower case, so `.JPG` counts too.
`-ne` means "not equal".

**3. Counting:** start a variable at 0 before the loop, and add one inside it: `$moved = $moved + 1`.

## Try it: work on a copy
The script moves files, so you run it on a **copy** of the practice folder (the `cp` of 1d, PowerShell style):
```powershell
cd courses\trackF-powershell\F3_tidy_downloads
Copy-Item sample-downloads downloads -Recurse
```
To start again at any time: `Remove-Item downloads -Recurse`, then copy again. (`downloads` is ignored by Git, so it never gets uploaded.)

## Your turn
Finish [`tidy.ps1`](tidy.ps1) using the rules in its top comment, run `.\tidy.ps1`, and look in `downloads` to see it worked.
Then check: `py check.py F3`.

## Common errors
| You see | It means | Fix |
|---|---|---|
| `Cannot find path ...\downloads` | you haven't made the copy, or you're in the wrong folder | see "Try it" |
| `Cannot create a file when that file already exists` | the file was already moved on an earlier run | start again with a fresh copy |
| everything stays where it was | the extension needs its dot | `".pdf"`, not `"pdf"` |
| `Moved 0 files, left 0` on a second run | the files are already sorted into folders | start again with a fresh copy |

## Stop point
✅ Good place to stop. This script is genuinely useful on your real Downloads folder: try it on a *copy* first.

## Optional challenge
Add a `Music` folder for `.mp3` files. (Again, the grader expects the original rules, so try it on a copy of the script.)

---
← [F2: objects and the pipeline](../F2_pipeline/README.md) · Next: **[F4: CSV in, CSV out →](../F4_csv_filter/README.md)**
