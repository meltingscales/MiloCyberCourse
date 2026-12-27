# 0b: Files, folders and extensions

[README](../../../README.md) › [Courses](../../README.md) › [course0](../README.md) › **0b: files and extensions**

**Time:** 20–30 min · **Before you start:** [0a: operating systems](../0a_operating_system/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0a: what's the difference between a program and a file?
   <details><summary>Answer</summary>A program can be <em>run</em>: it does things. A file holds things: a document, a photo, a song. (A program is stored in a file too.)</details>
2. From 0a: why does a program have to ask the operating system before it uses the disk or the camera?
   <details><summary>Answer</summary>The operating system shares the computer between all programs and decides what each one may do.</details>

## You will be able to
- turn on file extensions in File Explorer
- tell what kind of file something is from its extension
- spot a program pretending to be a document, a classic attacker trick

## New words
- **[folder](../GLOSSARY.md#folder)**: a container for files and other folders. Programmers usually say **directory**.
- **[file extension](../GLOSSARY.md#file-extension)**: the end of a file name after the **last** dot, like `.txt` or `.exe`.

## The idea

**1. The extension says what kind of file it is.** Windows uses the extension to decide which program opens a file:

| Extension | What it is | Usually opened by |
|---|---|---|
| `.txt` | plain text | Notepad |
| `.docx` | Word document | Word |
| `.xlsx`, `.csv` | spreadsheet / table | Excel |
| `.jpg`, `.png` | picture | Photos |
| `.mp3` | music | a media player |
| `.pdf` | document | a PDF reader or the browser |
| `.exe`, `.msi`, `.bat`, `.cmd`, `.ps1` | **programs and scripts**: these *run* | Windows itself |

Some files have no extension at all (like `README`). That's allowed; Windows just doesn't know what to open them with.

**2. Windows hides extensions by default, and that's dangerous.** With extensions hidden, Windows shows
`invoice.pdf.exe` as `invoice.pdf`. It *looks* like a PDF, but the real extension is the **last** one, `.exe`,
so it's a program. Double-clicking it runs whatever the attacker wrote. This trick is common in phishing emails.

```mermaid
flowchart TD
    D["You double-click a file"] --> E{"What comes after<br>the LAST dot?"}
    E -->|".docx, .jpg, .mp3"| O["Windows starts the matching<br>program, which opens the file"]
    E -->|".exe, .msi, .bat"| R["The file itself RUNS<br>as a program"]
    E -->|"no dot at all"| A["Windows asks which<br>program to use"]
```

In words: Windows only looks at what comes after the last dot. For a document, picture or song it starts the matching program.
For `.exe`, `.msi` or `.bat` it runs the file itself. With no extension, it asks you.

**Turn extensions on now (do it once, keep it forever):** open File Explorer → **View** → **Show** → tick
**File name extensions** (Windows 11). On Windows 10: **View** tab → tick **File name extensions**.

## Example

In File Explorer with extensions *hidden*, a folder might seem to hold `photo`, `notes` and `invoice.pdf`.
With extensions *shown*, it really holds `photo.jpg`, `notes.txt` and `invoice.pdf.exe`. Only the last one is a program.

## Your turn

1. In File Explorer, open your course folder, then `courses\course0-computerFoundations\0b_files_and_extensions\sample_downloads`.
   (Or open it in VS Code's file explorer.) These are harmless practice files: they only contain a line of text.
   **Don't double-click `invoice.pdf.exe`**: it wouldn't do anything, but not double-clicking things like that is the habit to build.
2. Open [`answers.txt`](answers.txt), answer every question, and save.
3. Check: `py check.py 0b`

## Common mistakes
| Mistake | Fix |
|---|---|
| counting folders as files | the question asks about files only |
| answering `.pdf` for `invoice.pdf.exe` | the extension is only what comes after the **last** dot |
| File Explorer shows no extensions | do step "Turn extensions on" in The idea, part 2 |

## Stop point
✅ Good place to stop, or carry on with [0c: local and remote, downloading and installing](../0c_local_and_remote/README.md).

## Optional challenge
Look in your own **Downloads** folder with extensions turned on. Anything you didn't expect? (Not graded. Don't open anything you don't recognise.)

---
← [0a: operating systems](../0a_operating_system/README.md) · Next: **[0c: local and remote →](../0c_local_and_remote/README.md)**
