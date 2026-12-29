# D8: Files: paths and uploads

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D8: files: paths and uploads**

**Time:** 60–90 min · **Before you start:** [D7: a click you didn't mean](../D7_csrf/README.md)

**Ready?** You're in `C:\site\pages`. Where is `..\old\list.txt`? If you don't know, reread [1c](../../course1-terminal/1c_paths/README.md).

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D7: why can't another website send the right CSRF token?
   <details><summary>Answer</summary>It stands in our page, and the other website can't read that page.</details>
2. From D2: a list of what's allowed, or a list of what's forbidden: which one is safer, and why?
   <details><summary>Answer</summary>What's allowed. A list of forbidden things always misses one.</details>
3. From 1c: what does <code>..</code> mean in a path?
   <details><summary>Answer</summary>The folder above this one.</details>

## Why it matters
In 2021, the web server Apache, one of the most used in the world, got an update with a mistake in it. With a few dots and slashes in the address, strangers could read files outside of the website's folder. It was used by attackers within days.

## You will be able to
- leave a folder with a file name
- check where a path really leads
- accept a file from a stranger without trusting its name

## New words
- **[path traversal](../../course0-computerFoundations/GLOSSARY.md#path-traversal)**: a file name with `..` in it that leaves the folder it was meant for.

## The idea

**1. A file name can climb.** Many apps open a file whose name comes from the visitor: `/poster?name=concert.txt`. The app adds the name to a folder. But a name can also be a path ([1c](../../course1-terminal/1c_paths/README.md)), and `..` goes one folder up:

![From posters, .. goes up to demo_site, and from there the path goes down to office and alarm.txt](climb.svg)

In words: the app starts in `posters`. With `../office/alarm.txt`, it first goes up, and then down into another folder. This is [path traversal](../../course0-computerFoundations/GLOSSARY.md#path-traversal). A whole path, like `C:\Users\...`, is even shorter: Python then forgets the folder completely.

**2. First find out where it leads, then ask.** People try to remove `../` from the name. But if you cut it out of `..././`, a new `../` is left. (Try it on paper: cross out the characters 2 to 4.) Don't look at the text of the name. Look at the place where it ends up:

```python
path = (POSTERS / name).resolve()
if not path.is_relative_to(POSTERS) or not path.is_file():
    return error(404, "No such poster")
```

`resolve()` walks the whole way, with every `..`, and gives the real path. `is_relative_to()` asks if that's inside the folder. A comparison of texts, like `startswith`, isn't the same: `posters-old` also starts with `posters`.

**3. Files that visitors send.** When somebody uploads a file, you get a name and some bytes. Both come from the visitor:

| Check | Why |
|---|---|
| the ending is on your [allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist) | `.html` would be a page with a script (D6), and `.exe` a program |
| the size has a limit | otherwise somebody fills your disk |
| the first bytes fit the ending | a picture begins with certain bytes, its *signature*. Then a renamed `.html` is refused |
| the app makes a **new name** | the visitor's name could climb out of the folder, or replace a file that's there |

Only the *last* ending counts: `photo.png.html` is a page. That's [0b](../../course0-computerFoundations/0b_files_and_extensions/README.md) and its `invoice.pdf.exe` again. In Python, `Path(name).suffix` gives you the last ending.

Bytes look like this in Python: `b"\x89PNG"`. The `b` says that these are bytes and not a text, and `\x89` is one byte, written in hex. With `content.startswith(...)`, you compare the beginning.

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** climb out of a folder, and see the path. [`demo.py`](demo.py) shows posters, and the path of each one.

```powershell
py web_lab.py D8 demo
```

Open <http://localhost:8080>, and click on the first link ("without a check"). Then change the end of the address to `name=../office/alarm.txt`. **You should see** the alarm code of the office, and two paths: the one that the app put together, with `..` in the middle, and where it really is.

Do the same with the second link. **You should see** `No such poster`.

## More examples

Optional. These programs use the posters of the demo. Save one in the folder `D8_files`, and start it there.

**1. Three names, one file.**

```python
from pathlib import Path

POSTERS = Path("demo_site/posters").resolve()

for name in ("concert.txt", "./concert.txt", "old/../concert.txt"):
    path = (POSTERS / name).resolve()
    print(name, "->", path.relative_to(POSTERS))
```

```text
concert.txt -> concert.txt
./concert.txt -> concert.txt
old/../concert.txt -> concert.txt
```

`relative_to()` shows the way from the folder to the file. There isn't even a folder `old`, and it still works. So the *text* of a name tells you little. Only the place where it ends up counts.

**2. The right question, too early.** Here somebody forgot `resolve()`:

```python
from pathlib import Path

POSTERS = Path("demo_site/posters").resolve()

path = POSTERS / "../office/alarm.txt"
print(path.is_relative_to(POSTERS))
print(path.resolve().is_relative_to(POSTERS))
```

```text
True
False
```

The first line says "yes, it's inside", and that's wrong. `is_relative_to()` only compares the parts of the path, and this path does begin with the folder of the posters. The `..` comes later. First walk the way, then ask.

**3. Three job applications.** A company takes PDF files, up to 5 MB. A real PDF begins with the bytes `%PDF`. Judge each upload:

| Name | Size | First bytes | Verdict |
|---|---|---|---|
| `cv-ada.PDF` | 0.3 MB | `%PDF-1.7` | fine. Compare the ending in small letters |
| `letter.pdf` | 0.1 MB | `<html><b` | refuse: it's a web page with another name |
| `cv.pdf` | 700 MB | `%PDF-1.4` | refuse: too big, and nobody has to look any further |

And the first one is saved as something like `9c41f0.pdf`. If the next applicant also sends `cv-ada.PDF`, nothing is lost.

**4. Now you.** What does this print? Guess all three lines before you run it.

```python
from pathlib import Path

for name in ("backup.tar.gz", "README", "report.pdf "):
    print(repr(Path(name).suffix))
```

<details><summary>Answer</summary>

```text
'.gz'
''
'.pdf '
```

Only the last ending counts, a name without a dot has none, and in the third one there's a space at the end. That's not <code>.pdf</code>, so an allowlist refuses it. A list of forbidden endings would have let <code>.exe</code> with a space through, and Windows drops such a space when it saves a file. That's one more reason to name what's allowed.

</details>

## Your turn

[`vulnerable.py`](vulnerable.py) is the handbook of a company, and people can send pictures. The app works in a copy of the folder [`site`](site/handbook/welcome.txt), so you can't break anything.

1. **Attack.** [`attack.py`](attack.py) shows the folders. Which name gives you the salaries? And which name does a "picture" need, so that it replaces the welcome page? Draw the way through the folders, then try `py web_lab.py D8 attack`.
2. **Repair the pages.** In [`fixed.py`](fixed.py), the first task is `page()`. The form in `forms/` still has to work.
3. **Repair the uploads.** Three checks, and a new name. You can try it in the browser with a picture of your own.

Check from the main course folder: `py check.py D8`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| the menu doesn't open any more | the folder and the path aren't written in the same way | call `.resolve()` on the path. `HANDBOOK` is a real path already |
| `plans.txt` of `handbook-draft` still opens | `startswith` compares texts | `is_relative_to()` |
| `CAT.PNG` is refused | capitals | `.suffix.lower()` |
| `KeyError: '.txt'` | you look up the signature before you check the ending | check the ending first |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 180 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py D8`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why does the app give an uploaded file a new name, and not simply check the old one?

<details><summary>One good answer</summary>The name isn't needed for anything, and it can do harm: it can lead to another folder, or replace a file. If I make the name myself, I don't have to think of every trick.</details>

## Stop point
✅ Good place to stop, or carry on with [D9: secrets, error pages and passwords](../D9_secrets_and_errors/README.md).

## Optional challenge
Ask Python what happens with a whole path: `py -c "from pathlib import Path; print(Path('posters') / 'C:/Windows/win.ini')"`. (On macOS or Linux, take `/etc/hosts`.) Where did `posters` go? (Not graded.)

---
← [D7: a click you didn't mean](../D7_csrf/README.md) · Next: **[D9: secrets, error pages and passwords →](../D9_secrets_and_errors/README.md)**
