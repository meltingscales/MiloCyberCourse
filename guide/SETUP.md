# Setup

[README](../README.md) › [Start here](START-HERE.md) › **Setup**

**Do this page together with your mentor.** This is mentor checkpoint 0. You'll click buttons and type commands
that won't fully make sense yet. That's fine: course1 (the terminal), [course4 (your editor)](../courses/course4-devEnvironment/README.md) and [course6 (Git)](../courses/course6-git/README.md) explain all of them.
For now the goal is a working setup, not understanding every step.

**Time:** 1–2 hours, once. **Needs:** a Windows 10/11 PC where you can approve "make changes to this device" prompts ([administrator](../courses/course0-computerFoundations/GLOSSARY.md#administrator) rights).

## What you're installing, and why

| Tool | What it's for |
|------|---------------|
| **GitHub account** | Stores your copy of the course online and checks your work every time you upload it |
| **GitHub Desktop** | Buttons for downloading the course and uploading your work |
| **Python** | The programming language you'll write in, and what runs the grader |
| **VS Code** | The [code editor](../courses/course0-computerFoundations/GLOSSARY.md#code-editor) where you read lessons, write code and run it |
| **Git** | The program GitHub Desktop uses behind the scenes. You'll use it directly in course6 |
| **Java, Logisim, LC3Tools** | Only for the later track `trackA-architecture`. Not installed now: that track's page says how to add them |

## Steps

### 1. Make a GitHub account

Go to <https://github.com/signup>. Pick a username you're happy to show an employer: your work will live there.

### 2. Make your own copy of the course (a "fork")

1. Sign in to GitHub and open <https://github.com/meltingscales/MiloCyberCourse>.
2. Click **Fork** (top right), then **Create fork**. You now have your own copy at `github.com/<your-username>/MiloCyberCourse`.
3. In your copy, open the **Actions** tab and click **"I understand my workflows, go ahead and enable them"**.
   This turns on the automatic grading that runs every time you upload your work.

### 3. Install GitHub Desktop and download your copy

1. Install GitHub Desktop from <https://desktop.github.com/> and sign in with your GitHub account.
2. **File → Clone repository…**, pick **your-username/MiloCyberCourse**, and note the **Local path** it shows
   (usually `Documents\GitHub\MiloCyberCourse`). Click **Clone**.
3. Do the same for **meltingscales/MiloCyberCourse-solutions**, in the **same parent folder** (usually `Documents\GitHub\`).
   The grader on your PC needs it to compare your answers with. **Don't open it**: it contains the answers.

You should now have two folders side by side:

```
Documents\GitHub\
    MiloCyberCourse\              <- your work goes here
    MiloCyberCourse-solutions\    <- the grader uses this; you don't open it
```

### 4. Install the tools

1. Open the Start menu, type **PowerShell**, right-click **Windows PowerShell** and choose **Run as administrator**. Say **Yes** to the prompt.
2. Type these lines one at a time, pressing Enter after each. Change the path if GitHub Desktop showed a different one:
   ```powershell
   cd $HOME\Documents\GitHub\MiloCyberCourse
   Set-ExecutionPolicy -Scope Process Bypass
   .\scripts\bootstrap-windows.ps1
   ```
   The first line moves into the course folder. The second allows scripts to run in this one window only.
   The third runs the setup script, which installs everything in the table above.
   Anything you already have is skipped ("already installed"), so it's safe to run again if something went wrong.
3. Wait. It takes a while, and installer windows may pop up: accept them. When it prints **Done!**, close PowerShell.

### 5. Check it worked

1. Open VS Code, then **File → Open Folder…** and pick your `MiloCyberCourse` folder.
   If VS Code asks whether you trust the authors, say yes. If it suggests installing extensions, accept.
2. Open the terminal inside VS Code with **Ctrl+\`** (the backtick key, left of `1`). Type:
   ```powershell
   py scripts\check_setup.py
   ```
   This **setup check** tests each tool one at a time. For each one it says what the tool is for, then `OK` or `FIX`,
   and for a `FIX` the one next step to take. Fix them top first and run it again until it says **All set**.
3. Then run the grader on the first lesson:
   ```powershell
   py check.py 0a
   ```
   It should end with a results table showing **TODO** for `0a`. That's right: the grader works, and the lesson isn't done yet.

If something won't turn `OK`, that's a setup problem, not you: see [When you're stuck → setup problems](WHEN-YOU-ARE-STUCK.md#1-is-it-a-setup-problem).
You can run the setup check again any time something seems broken.

## Using a Mac or Linux instead?

Use `bash scripts/bootstrap-linux.sh` instead of step 4 (Ubuntu, Debian, CachyOS and Arch; it asks for your password), then run `source .venv/bin/activate`
in each new terminal. Type `pytest` wherever these pages say `py -m pytest`, and `python3` where they say `py`
(so the setup check is `python3 scripts/check_setup.py`).

---

← [Start here](START-HERE.md) · Next: **[Your editor →](EDITOR.md)**
