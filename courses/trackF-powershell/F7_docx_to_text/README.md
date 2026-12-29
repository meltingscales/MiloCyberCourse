# F7: Word to text

[README](../../../README.md) › [Courses](../../README.md) › [trackF](../README.md) › **F7: Word to text**

**Time:** 40–60 min · **Before you start:** [F6: reading a security log](../F6_logs/README.md)

**Ready?** Can you say where the text is after a successful `-match`? If not, reread [F6](../F6_logs/README.md) first.

## Remember?
1. In F6, after `$line -match "Account=(\S+)"` is true, where is the account name?
   <details><summary>Answer</summary>In <code>$Matches[1]</code>: the part of the pattern in brackets.</details>
2. From 0b: what really decides what kind of file something is, its extension or its contents?
   <details><summary>Answer</summary>Its contents. The extension is a label that tells Windows which program to open it with.</details>
3. From 1c: what's the difference between `letter.docx` and `C:\Users\milo\letter.docx`?
   <details><summary>Answer</summary>The first is relative (looked for in the current folder); the second is absolute (one exact place).</details>

## Why it matters
Sixty policies in Word, and one question: which of them mention passwords? Once the text is out of the Word files, a script can search all of them.

## You will be able to
- explain what's inside a `.docx` file
- read a document's text with a script, without Word

## New words
- **[zip file](../../course0-computerFoundations/GLOSSARY.md#zip-file)**: one file that packs several files together.
- **[XML](../../course0-computerFoundations/GLOSSARY.md#xml)**: a text format that nests named pieces inside tags.

## The idea

**1. A `.docx` is a zip file in disguise.** Copy `letter.docx`, rename the copy to `letter.zip`, and open it in File Explorer:
inside are folders of `.xml` files. The text of the document is in `word/document.xml`. (`.xlsx` and `.pptx` work the same way.)
That's 0b again: the extension says "Word", the contents say "zip".

```mermaid
flowchart LR
    D["letter.docx<br>(a zip file)"] --> W["folder: word"] --> X["document.xml<br><b>the text</b>"]
    W --> S["styles.xml<br>how it looks"]
    D --> C["[Content_Types].xml<br>a list of what's inside"]
```

In words: inside the zip there's a folder `word`, and in it the file `document.xml` with the text. The other files say how it looks and what's in the package. (A real Word file has a few more of them than our practice letter.)

**2. In that XML, every paragraph is a `<w:p>` element**, with the text in pieces inside it:
```xml
<w:p><w:r><w:t>Every laptop must have </w:t></w:r><w:r><w:b/><w:t>disk encryption</w:t></w:r></w:p>
```
Word splits a paragraph into pieces ("runs") wherever the formatting changes, like the bold part above. A paragraph's
`.InnerText` joins them all back together: `Every laptop must have disk encryption`.

```mermaid
flowchart LR
    P["one paragraph<br>&lt;w:p&gt;"] --> A["piece 1:<br>Every laptop must have"] --> T[".InnerText:<br>Every laptop must have disk encryption"]
    P --> B["piece 2, bold:<br>disk encryption"] --> T
```

In words: one paragraph, two pieces, because the second one is bold. `.InnerText` gives you the whole sentence again.

**3. The script's first lines open the zip and read the XML for you.** Line by line:
* `Add-Type ...` loads the part of Windows that reads zip files.
* `(Resolve-Path -Path letter.docx).Path` turns `letter.docx` into the full path. This is 1c's relative vs absolute, and 1e's
  "the current folder matters": the zip reader doesn't know PowerShell's current folder, so it needs the full path.
* `[xml]$document = ...` reads the text as XML, so you can ask it for elements: `$document.GetElementsByTagName("w:p")`.

**Converting to PDF instead (optional, needs Word):** Word itself can be driven from PowerShell:
```powershell
$word = New-Object -ComObject Word.Application
$doc = $word.Documents.Open((Resolve-Path letter.docx).Path)
$doc.SaveAs([ref]((Join-Path (Get-Location) "letter.pdf")), [ref]17)   # 17 = PDF
$doc.Close(); $word.Quit()
```
That only works on a PC with Word installed, so it isn't graded. The zip-and-XML way works anywhere, even on a server.

## More examples

Optional. The first two use short pieces of XML with made-up tags, so that you can see everything at once.

**1. XML isn't only for Word.** The same two steps work for any XML: read it with `[xml]`, and ask for the elements by their name.

```powershell
[xml]$shop = "<shop><item>broom</item><note>closed on Monday</note><item>lamp</item></shop>"

foreach ($item in $shop.GetElementsByTagName("item")) {
    Write-Output $item.InnerText
}
```

```text
broom
lamp
```

The note isn't an `<item>`, so it's left out. In a Word document the elements have another name, that's all.

**2. Why not just search in the XML?** You look for policies about passwords, and one document has this paragraph. Only the first half of the word is bold.

```powershell
$text = "<doc><p><t>Never share a pass</t><t>word by mail.</t></p></doc>"
[xml]$document = $text

$paragraph = $document.GetElementsByTagName("p") | Select-Object -First 1

Write-Output "In the raw XML: $($text -match "password")"
Write-Output "In the paragraph: $($paragraph.InnerText -match "password")"
```

```text
In the raw XML: False
In the paragraph: True
```

In the raw text, `</t><t>` stands in the middle of the word, so the search misses it. `InnerText` puts the pieces together first. A search that says "nothing found" is only as good as the text it looked in.

**3. Four files, and what's inside.** You unpack a copy of each one, like `letter.docx` above.

| File | What happens with the copy called `.zip` | So it is |
|---|---|---|
| `budget.xlsx` | opens, with a folder `xl` in it | a real Excel file |
| `minutes.docx` | opens, with a folder `word` in it | a real Word file |
| `offer.docx` | opens, but there's only `offer.exe` in it | a zip with a program: don't touch it, report it |
| `list.docx` | Windows says that the zip isn't valid | not a normal Word file, whatever its name says |

The name was right only twice. Looking at a list of what's in a zip doesn't run anything. Double-clicking a file in it does.

**4. Now you.** Somebody renamed `letter.docx` to `letter.txt`. You change the name in your script to `letter.txt`, too. Does it still print the letter? And what does Notepad show when you double-click the file?

<details><summary>Answer</summary>

The script still prints the letter. It opens the file as a zip, and the contents didn't change, only the label (0b). Notepad shows mostly strange characters: it does what the extension says, and tries to show a zip file as text.

</details>

## Try it
```powershell
cd courses\trackF-powershell\F7_docx_to_text
Copy-Item letter.docx letter-copy.zip
Expand-Archive letter-copy.zip letter-unzipped
Get-ChildItem letter-unzipped -Recurse
```
Open `letter-unzipped\word\document.xml` in VS Code and find the words of the letter. Delete the two copies when you're done.

## Your turn
Finish the second half of [`docx2txt.ps1`](docx2txt.ps1), run `.\docx2txt.ps1`, and compare `letter.txt` with the letter in Word.
Then check: `py check.py F7`.

## Common errors
| You see | It means | Fix |
|---|---|---|
| empty lines in the output | empty paragraphs (Word's blank lines) | keep only paragraphs whose `.InnerText` isn't `""` |
| `Exception calling "OpenRead" ... Could not find file` | `letter.docx` isn't in the current folder | `cd` into the lesson folder |
| `The process cannot access the file` | the letter is open in Word | close it in Word |
| words glued together, like `havedisk` | you joined the pieces yourself | use the paragraph's `.InnerText` |

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py F7`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

How can a script read a Word document on a computer that doesn't have Word?

<details><summary>One good answer</summary>A .docx is a zip file with XML in it. The script opens the zip, reads word/document.xml, and takes the text of each paragraph.</details>

## Stop point
✅ Good place to stop.

## Optional challenge
Print how many paragraphs and how many words the letter has. You'll need both counts in F8.

---
← [F6: reading a security log](../F6_logs/README.md) · Next: **[F8: convert a folder of Word files →](../F8_convert_all/README.md)**
