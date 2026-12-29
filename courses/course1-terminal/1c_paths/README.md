# 1c: Paths: absolute and relative

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1c: paths**

**Time:** 20–35 min · **Before you start:** [1b: looking around](../1b_look_around/README.md)

**Ready?** Can you go into the folder `courses` and back out, by typing? If not, reread [1b](../1b_look_around/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1b: which command tells you which folder the shell is in?
   <details><summary>Answer</summary><code>pwd</code></details>
2. From 0e: where does Windows keep each user's own files?
   <details><summary>Answer</summary>In <code>C:\Users\&lt;name&gt;</code>. This lesson calls it the home folder.</details>

## Why it matters
"Which file do you mean?" A path is the exact answer. In a log, it's often the only clue to where something happened: `C:\Users\kim\Downloads\label.pdf.exe`.

## You will be able to
- write the absolute path of a file
- write a relative path from one folder to another, using `..`
- know what `.` and `~` mean

## New words
- **[path](../../course0-computerFoundations/GLOSSARY.md#path)**: the address of a file or folder.
- **[home folder](../../course0-computerFoundations/GLOSSARY.md#home-folder)**: your own folder, like `C:\Users\milo`. Written `~` for short.

## The idea

Here is part of a computer's folders. Indented things are inside the folder above them:

```
C:\
└── Users\
    └── milo\                    <- milo's home folder (~)
        ├── Documents\
        │   ├── budget.xlsx
        │   └── letters\
        │       └── mom.txt
        └── Downloads\
            └── setup.exe
```

**1. Absolute paths start from the top.** They begin with the drive (`C:\`) and list every folder on the way down:
`C:\Users\milo\Documents\letters\mom.txt`. An absolute path works from anywhere.

**2. Relative paths start from where you are.** If you're in `C:\Users\milo\Documents`, then `letters\mom.txt` means
"the `letters` folder here, then `mom.txt` inside it". Shorter, but it only works from that folder.

**3. Two special names.**
| Name | Means | Example (from `C:\Users\milo\Documents\letters`) |
|---|---|---|
| `..` | the folder **above** | `..\budget.xlsx` is `C:\Users\milo\Documents\budget.xlsx` |
| `.` | **this** folder | `.\mom.txt` is `mom.txt` here |

You can chain them: from `Documents`, the path `..\Downloads\setup.exe` goes up to `milo`, then down into `Downloads`.

From `letters` it takes two steps up. Follow the orange arrows:

![Folder diagram: from letters, go up to Documents, up again to milo, then down into Downloads](relative-path.svg)

In words: `..` goes up from `letters` to `Documents`, the second `..` goes up to `milo`, and `Downloads` goes down into that folder.
Together: `..\..\Downloads`.

**4. Home is `~`.** In PowerShell, Git Bash and Linux, `~` means your home folder: `cd ~` takes you there from anywhere.

**5. Slashes.** Windows writes `\`; macOS, Linux and web addresses write `/`. PowerShell accepts both. (This grader does too.)

## Demo

This demo uses the folders from the diagram, so **read it, and don't type it**: your PC doesn't have a `letters` folder. After each line, say where you are before you read the comment.

```powershell
cd ~                        # go home
pwd                         # C:\Users\milo
cd Documents\letters        # relative: from home, down two folders
cd ..\..\Downloads          # up two, then into Downloads
cd C:\Users\milo\Documents  # absolute: works from anywhere
```

**Try the same thing in the course,** from the main course folder. **You should see** `guide` at the end of the last line:

```powershell
cd courses\course1-terminal   # down two folders
cd ..\..\guide                # up two, then into guide
pwd                           # ...\MiloCyberCourse\guide
cd ..                         # back to the main course folder
```

## More examples

Paths get easier with every one you do. Skip these if they're easy already. Another made-up disk:

```text
D:\
└── club\
    ├── members\
    │   └── list.xlsx
    └── posters\
        ├── logo.png
        └── summer\
            └── front.png
```

**1. One file, four starting points.** The absolute path of the logo is always `D:\club\posters\logo.png`. The relative one depends on where you stand:

| You're in | Relative path to the logo | Read it as |
|---|---|---|
| `D:\club` | `posters\logo.png` | down |
| `D:\club\posters` | `logo.png` | it's right here |
| `D:\club\posters\summer` | `..\logo.png` | up one |
| `D:\club\members` | `..\posters\logo.png` | up one, then down |

**2. One `..` too few.** From `summer`, somebody tries `..\members\list.xlsx`. Do it step by step: start in `D:\club\posters\summer`, up one is `D:\club\posters`, and then down into `members`. But there's no `members` in `posters`.
It needs one more step up: `..\..\members\list.xlsx`.

**3. `..` in the middle.** In a log you find this path:

```text
D:\club\posters\..\members\list.xlsx
```

Walk it from left to right: into `club`, into `posters`, *back up*, into `members`. So `posters\..` cancels itself out, and the file is `D:\club\members\list.xlsx`. Always tidy up such a path before you report which file somebody opened.

**4. Now you.** You're in `D:\club\members`. What's the relative path to `front.png`? And is `.\list.xlsx` relative or absolute?

<details><summary>Answer</summary>

`..\posters\summer\front.png`: up to `club`, then down twice. `.\list.xlsx` is relative: it starts at `.`, this folder, and not at a drive.

</details>

## Your turn

Open [`answers.txt`](answers.txt). The questions use the folder diagram above. Answer, save, then check: `py check.py 1c`

## Common mistakes
| Mistake | Fix |
|---|---|
| starting a relative path with the folder you're already in | a relative path starts *inside* the current folder |
| one `..` too few or too many | count the levels on the diagram: each `..` climbs exactly one |
| spaces in a path break the command | put the whole path in quotes: `cd "C:\My Folder"` |

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why would you ever use an absolute path, if a relative one is shorter?

<details><summary>One good answer</summary>It means the same file wherever you are. So it's the right one for a report, a log, or a message to somebody else. A relative path only makes sense if you know the starting folder.</details>

## Stop point
✅ Good place to stop, or carry on with [1d: making, copying and moving](../1d_build/README.md).

## Optional challenge
Without looking: from `C:\Users\milo\Downloads`, what's the relative path to `mom.txt`? Check it against the diagram. (Not graded.)

---
← [1b: looking around](../1b_look_around/README.md) · Next: **[1d: making, copying and moving →](../1d_build/README.md)**
