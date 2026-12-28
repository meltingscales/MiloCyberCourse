# F8: Project: convert a folder of Word files

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F8: convert a folder of Word files**

**Time:** 60–90 min · **Before you start:** [F7: Word to text](../F7_docx_to_text/README.md) (and everything before it)

## Remember?
1. From F7: what is a `.docx` file really, and where is its text?
   <details><summary>Answer</summary>A zip file of XML files. The text is in <code>word/document.xml</code>, one <code>&lt;w:p&gt;</code> per paragraph.</details>
2. From F4: which cmdlet writes rows to a CSV, and which switch stops Windows PowerShell adding an extra first line?
   <details><summary>Answer</summary><code>Export-Csv</code> with <code>-NoTypeInformation</code>.</details>
3. From F3: how do you count how many times something happened inside a loop?
   <details><summary>Answer</summary>Set a variable to 0 before the loop, and add one inside it: <code>$n = $n + 1</code>.</details>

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

**2. Headings have a style.** A heading paragraph has a `<w:pStyle w:val="Heading1"/>` element inside it. Find it with
`$paragraph.GetElementsByTagName("w:pStyle")`, and read its value with `.GetAttribute("w:val")`.

**3. Markdown** marks headings with `#`: `# Title` for Heading1, `## Section` for Heading2, and an empty line between paragraphs.
VS Code shows a preview of a `.md` file (Ctrl+Shift+V), and so does GitHub: this course's README pages are Markdown too.

**4. The plan**, all from earlier lessons: make the `converted` folder (F1), loop over the `.docx` files sorted by name (F2, F3),
use `if` on each paragraph's style (F3), count headings, paragraphs and words (F3), write each `.md` (F1), and collect one row
per document for `index.csv` (F4, F5).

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

## Stop point
🎉 That was the last new topic of trackF. Show your mentor `converted` and `index.csv`, made from your own documents.
Take a break, ideally a day, and then do [F9: the assessment](../F9_assessment/README.md).

## Optional challenge
Make the folder names parameters: start the script with `param($Inbox = "inbox", $Out = "converted")` and use `$Inbox` and `$Out`
everywhere. Then `.\convert-all.ps1 -Inbox C:\Users\you\Documents\Letters` converts any folder.

---
← [F7: Word to text](../F7_docx_to_text/README.md) · Next: **[F9: the assessment →](../F9_assessment/README.md)**
