# 1c: Paths: absolute and relative

[README](../../../README.md) › [Courses](../../README.md) › [course1](../README.md) › **1c: paths**

**Time:** 20–35 min · **Before you start:** [1b: looking around](../1b_look_around/README.md)

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 1b: which command tells you which folder the shell is in?
   <details><summary>Answer</summary><code>pwd</code></details>
2. From 0e: where does Windows keep each user's own files?
   <details><summary>Answer</summary>In <code>C:\Users\&lt;name&gt;</code>. This lesson calls it the home folder.</details>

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

```powershell
cd ~                        # go home
pwd                         # C:\Users\milo
cd Documents\letters        # relative: from home, down two folders
cd ..\..\Downloads          # up two, then into Downloads
cd C:\Users\milo\Documents  # absolute: works from anywhere
```

## Your turn

Open [`answers.txt`](answers.txt). The questions use the folder diagram above. Answer, save, then check: `py check.py 1c`

## Common mistakes
| Mistake | Fix |
|---|---|
| starting a relative path with the folder you're already in | a relative path starts *inside* the current folder |
| one `..` too few or too many | count the levels on the diagram: each `..` climbs exactly one |
| spaces in a path break the command | put the whole path in quotes: `cd "C:\My Folder"` |

## Stop point
✅ Good place to stop, or carry on with [1d: making, copying and moving](../1d_build/README.md).

## Optional challenge
Without looking: from `C:\Users\milo\Downloads`, what's the relative path to `mom.txt`? Check it against the diagram. (Not graded.)

---
← [1b: looking around](../1b_look_around/README.md) · Next: **[1d: making, copying and moving →](../1d_build/README.md)**
