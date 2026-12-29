# F8: Project: convert a folder of Word files

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F8: convert a folder of Word files**

**Time:** 60–90 min · **Before you start:** [F7: Word to text](../F7_docx_to_text/README.md) (and everything before it)

**Ready?** Does your script from F7 pass? If not, finish [F7](../F7_docx_to_text/README.md) first: this lesson uses its steps for every file.

## Remember?
1. From F7: what is a `.docx` file really, and where is its text?
   <details><summary>Answer</summary>A zip file of XML files. The text is in <code>word/document.xml</code>, one <code>&lt;w:p&gt;</code> per paragraph.</details>
2. From F4: which cmdlet writes rows to a CSV, and which switch stops Windows PowerShell adding an extra first line?
   <details><summary>Answer</summary><code>Export-Csv</code> with <code>-NoTypeInformation</code>.</details>
3. From F3: how do you count how many times something happened inside a loop?
   <details><summary>Answer</summary>Set a variable to 0 before the loop, and add one inside it: <code>$n = $n + 1</code>.</details>

## Why it matters
One file by hand is fine. Two hundred aren't. This is the difference between "I can do it" and "I have a tool for it".

## You will be able to
- write a function and call it
- combine everything from trackF into one tool you can really use

## New words
- **[function](../../course0-computerFoundations/GLOSSARY.md#function)**: a named, reusable piece of a script.
- **[Markdown](../../course0-computerFoundations/GLOSSARY.md#markdown)**: plain text with simple formatting marks, like `# Title`.

## The idea

**1. A function is a cmdlet you write yourself.** F7's zip-and-XML steps are needed once per document, so they're wrapped in a
function at the top of the script:
```powershell
function Get-DocxParagraphs($Path) {
    ... open the zip, read the XML ...
    foreach ($paragraph in ...) { [pscustomobject]@{ Style = $style; Text = $paragraph.InnerText } }
}
```
`$Path` is the function's input. Every object the function outputs is its result, so `foreach ($p in Get-DocxParagraphs $file.FullName)`
loops over the paragraphs of one document. (The name follows PowerShell's verb-noun pattern, like the cmdlets in F2.)

```mermaid
flowchart LR
    S["your loop:<br>next file"] -->|"$Path"| F["Get-DocxParagraphs<br>opens the zip,<br>reads the XML"]
    F -->|"one object for<br>each paragraph:<br>Style, Text"| L["your loop:<br>uses the result"]
    L -->|"next file"| S
```

In words: the loop gives the function a path. The function does the work inside, and gives back objects with a `Style` and a `Text`. The loop doesn't need to know *how* it's done.

**2. Headings have a style.** A heading paragraph has a `<w:pStyle w:val="Heading1"/>` element inside it. Find it with
`$paragraph.GetElementsByTagName("w:pStyle")`, and read its value with `.GetAttribute("w:val")`.

**3. Markdown** marks headings with `#`: `# Title` for Heading1, `## Section` for Heading2, and an empty line between paragraphs.
VS Code shows a preview of a `.md` file (Ctrl+Shift+V), and so does GitHub: this course's README pages are Markdown too.

**4. The plan**, all from earlier lessons: make the `converted` folder (F1), loop over the `.docx` files sorted by name (F2, F3),
use `if` on each paragraph's style (F3), count headings, paragraphs and words (F3), write each `.md` (F1), and collect one row
per document for `index.csv` (F4, F5).

```mermaid
flowchart LR
    I["folder<br>inbox"] --> D["each .docx"] --> P["each paragraph:<br>which style?"] --> M["its .md file"]
    P --> C["counters"] --> R["one row in<br>index.csv"]
```

In words: there are two loops, one inside the other. The outer one goes through the documents, the inner one through the paragraphs of one document. At the end of each document, you have one `.md` file and one row for the index.

## More examples

Optional: four small functions, without any Word files.

**1. Two inputs.** Put a space between the values, and nothing else. No brackets, no comma.

```powershell
function Get-Label($Room, $Number) {
    "$Room-$Number"
}

Get-Label "B2" 14
Get-Label("B2", 14)
```

```text
B2-14
B2 14-
```

The second call is the typical mistake. In a spreadsheet, functions look like that. For PowerShell, `("B2", 14)` is one list, so all of it goes into `$Room`, and `$Number` stays empty.

**2. Everything that a function prints is part of its result.** A friendly message can spoil the answer:

```powershell
function Get-Total($A, $B) {
    Write-Output "adding..."
    $A + $B
}

$total = Get-Total 2 3
Write-Output "Total: $total"
```

```text
Total: adding... 5
```

`$total` holds two things: the message and the 5. Leave out the message, and it's only `5`. A function gives back its result, and the code that calls it does the talking.

**3. Where the counter starts, in a loop inside a loop.** Two shelves with boxes. Each shelf should get its own number:

```powershell
$boxes = 0
foreach ($shelf in "left", "right") {
    foreach ($box in "cables", "mice", "screens") {
        $boxes = $boxes + 1
    }
    Write-Output "Shelf ${shelf}: $boxes boxes"
}
```

```text
Shelf left: 3 boxes
Shelf right: 6 boxes
```

The second shelf goes on counting where the first one stopped. Move `$boxes = 0` into the outer loop, above the inner one, and both say 3. (`${shelf}` is `$shelf`: before a `:`, the name needs these brackets.)

**4. Now you.** What does this print?

```powershell
function Get-Level($Days) {
    if ($Days -gt 30) { "late" } else { "fine" }
}

foreach ($d in 12, 45, 30) {
    $level = Get-Level $d
    Write-Output "$d days: $level"
}
```

<details><summary>Answer</summary>

```text
12 days: fine
45 days: late
30 days: fine
```

The function runs three times, each time with another value in `$Days`. 30 isn't more than 30, so it's still `fine`.

</details>

## Your turn
Finish [`convert-all.ps1`](convert-all.ps1), run `.\convert-all.ps1`, and open the files in `converted`
(open a `.md` and press Ctrl+Shift+V for the preview). Then check: `py check.py F8`.

Then try it on your own Word files: copy a few into `inbox` and run it again. (Files with tables or pictures work too:
their text comes out, the rest is skipped.)

## Common errors
| You see | It means | Fix |
|---|---|---|
| `The term 'Get-DocxParagraphs' is not recognized` | you call the function before the line that defines it | keep the function at the top |
| `#` missing in front of headings | the style didn't match | the style names are exactly `Heading1` and `Heading2` |
| the word counts are a little off | headings must count too | add each paragraph's words, headings included |
| `index.csv` has one row with all the files in it | you made one object for all documents | add one `[pscustomobject]` per document, inside the loop |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F8`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why is the code that opens the zip in a function, and not directly in the loop?

<details><summary>One good answer</summary>It has one job and one name, so the loop stays easy to read. If something is wrong with it, I fix it in one place. And I can use it in another script.</details>

## Stop point
🎉 That was the last new topic of trackF. Show your mentor `converted` and `index.csv`, made from your own documents.
Take a break, ideally a day, and then do [F9: the assessment](../F9_assessment/README.md).

## Optional challenge
Make the folder names parameters: start the script with `param($Inbox = "inbox", $Out = "converted")` and use `$Inbox` and `$Out`
everywhere. Then `.\convert-all.ps1 -Inbox C:\Users\you\Documents\Letters` converts any folder.

---
← [F7: Word to text](../F7_docx_to_text/README.md) · Next: **[F9: the assessment →](../F9_assessment/README.md)**
