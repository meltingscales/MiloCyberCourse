# Milo Cyber Course

## AI Instructions
- repos are at ~/Git/MiloCyberCourse and ~/Git/MiloCyberCourse-solutions
- make sure to bootstrap both with AGENTS.md symlinked to CLAUDE.md
- suggest learning items from github.com/meltingscales and //drakonix.systems/pages/resumes for courseN items below

## how to use this repo

fork or clone it (and then push to a remote github repository) and start working on `./courses/`. read code for instructions. see `how to learn` for how to learn.

commit and push with `git` to trigger the auto grader.

**Where to start.** The course is being rebuilt into a beginner path, course0 to course9 (see *courses* below and
`docs/REVAMP-ROADMAP-2026.md`). Until those courses are ready, ask your mentor which item to do next. The parked courses
and the later tracks still work and are still graded, and TODO items never break the build. If you have been stuck on
something for a long time, stop and ask your mentor. That tells us what to fix in the course; it isn't failure.

> **Please do NOT read the answers if you clone the solutions repo, it defeats the purpose of learning through research and trial/error.**

Use a real code editor: [Zed](https://zed.dev/) or [VS Code](https://code.visualstudio.com/). Open the whole repo folder, not single files. The file explorer and editor tabs are ultra useful for jumping between a course README, the file you are editing, and the grader output. VS Code is also what the debugger lesson (course1, 1d) uses.

### editor mini-tutorial (VS Code / Zed)

Open the repo: **File → Open Folder…** and pick your `MiloCyberCourse` folder.
(Or, from a terminal inside the repo: `code .` for VS Code, `zed .` for Zed.)

**1. The Command Palette: the one shortcut to remember**

`Ctrl+Shift+P` (macOS: `Cmd+Shift+P`) in both editors. It's a search box for *every* command the editor has.
Can't remember a shortcut or a menu? Open the palette and type what you want: "terminal", "run python", "format", "toggle".
`Ctrl+P` (macOS: `Cmd+P`) is its sibling: type part of a file name to jump to that file.

**2. The terminal panel**

`` Ctrl+` `` (that's the backtick key, left of `1`) toggles a terminal at the bottom of the editor, in both VS Code and Zed.
It's a real shell, already in the repo folder, so this is where you run `git`, `pytest`, and your programs.
Menu way: **View → Terminal** (VS Code), or the Command Palette → "terminal panel: toggle" (Zed).
Tip: you can have several terminals open: one running your program, one for `git`.

**3. Running Python in VS Code**

1. Install the **Python** extension (Extensions icon on the left, or `Ctrl+Shift+X`, search "Python", publisher Microsoft).
   This repo also suggests it automatically when you open the folder.
2. Pick your Python: Command Palette → **Python: Select Interpreter** → choose the Python 3.12+ you installed.
3. Open any `.py` file and click the **▶ Run Python File** button in the top-right corner.
   It runs in the terminal panel, so you can type input into it (needed for `input()` in 1c, 1e and 1f).
4. Select a line or a few lines and press `Shift+Enter`: they run in a Python REPL, the same thing as 1a.
5. `F5` runs the file **under the debugger** instead (see 1d; it's worth it).
6. Run the grader in the terminal: `pytest -k p1e`. Or use the **Testing** panel (the beaker icon):
   Command Palette → **Python: Configure Tests** → pytest → root folder, and every grader test gets its own ▶ button.

**Running Python in Zed:** Zed supports Python out of the box. Run your files from the terminal panel
(`python courses/course901-programmingBasics/1e_addition/add.py`), and the grader the same way (`pytest -k p1e`).

**Vendor tutorials (official, kept up to date)**

* VS Code UI tour, including the Command Palette: <https://code.visualstudio.com/docs/getstarted/userinterface>
* VS Code keyboard shortcuts: <https://code.visualstudio.com/docs/getstarted/keybindings>
* VS Code integrated terminal: <https://code.visualstudio.com/docs/terminal/basics>
* Python in VS Code, step by step: <https://code.visualstudio.com/docs/python/python-tutorial>
* Running Python code in VS Code: <https://code.visualstudio.com/docs/python/run>
* Testing (pytest) in VS Code: <https://code.visualstudio.com/docs/python/testing>
* Debugging Python in VS Code: <https://code.visualstudio.com/docs/python/debugging>
* Zed docs: <https://zed.dev/docs/> · Zed terminal: <https://zed.dev/docs/terminal> · Zed + Python: <https://zed.dev/docs/languages/python> · Zed key bindings: <https://zed.dev/docs/key-bindings>

**Videos**

* Official VS Code YouTube channel, with short "tips" videos for most features: <https://www.youtube.com/@code>
* Searches for good walkthroughs (pick a recent, well-liked one):
  [VS Code Python setup](https://www.youtube.com/results?search_query=vscode+python+setup+tutorial) ·
  [VS Code command palette + terminal](https://www.youtube.com/results?search_query=vscode+command+palette+integrated+terminal+tutorial) ·
  [Zed editor for beginners](https://www.youtube.com/results?search_query=zed+editor+tutorial+beginners)

### quick start

1. **Fork** this repo on GitHub, then open your fork's **Actions** tab and click *"I understand my workflows, go ahead and enable them"*. Forks have Actions turned off by default.
2. Clone your fork (course900-git teaches you to do this over SSH) and install the tools.
   The bootstrap scripts install everything (Python, Java, Logisim, LC3Tools, plus gcc on Linux/WSL) and need admin / sudo:
   ```bash
   bash scripts/bootstrap-linux.sh           # Linux or WSL (uses sudo), then: source .venv/bin/activate
   .\scripts\bootstrap-windows.ps1           # Windows, in an Administrator PowerShell
   pip install -r requirements.txt           # (or just the grader, if you already have Python)
   pytest                    # grade everything
   pytest -k course901       # grade one course
   pytest -k p1e             # grade one item
   ```
   To grade locally, clone https://github.com/meltingscales/MiloCyberCourse-solutions **next to** this repo
   (or set `MILO_SOLUTIONS=/path/to/it`). CI does this for you.
3. Open a course folder, read its README, and replace every `FILLMEIN`.
4. `git add`, `git commit`, `git push`, then look at the results table in the Actions run summary.

The grader prints a table like this:

```
| Course               | Item | Title         | Test                  | Status | Details / hint                         |
|----------------------|------|---------------|-----------------------|--------|----------------------------------------|
| course901-programmin | p1e  | addition      | test_p1e_addition[..] | PASS   |                                        |
| course901-programmin | p1f  | slots: payout | test_p1f_payout       | FAIL   | payout(['SEVEN', ...], 1) should be 50 |
| trackB-C             | B3d  | qsort 1M ...  | test_B3d_sort         | TODO   | FILLMEIN left: sort.c does not compile |
```

**PASS**: matches the reference. **FAIL**: you finished it (no `FILLMEIN` left) but it's wrong.
**MISSING**: a file the item needs is gone. The grader says what it found instead: a near-miss name, wrong case, the file in another folder, or the commit that deleted it with a restore command. **TODO**: still has `FILLMEIN`. It doesn't break the build. **SKIP**: can't be graded on this machine (no gcc, no display); CI will grade it.

When you run it locally, the grader also warns about files that exist but were never `git add`-ed, because CI can only see what you push.

C items need Linux, macOS or WSL (see trackB-C's README).

### getting new course material (syncing your fork)

New courses and fixes land in the original repo, **upstream** (`meltingscales/MiloCyberCourse`).
Your fork doesn't update by itself, so pull them in every so often, and whenever you're told new material is out.
**Commit and push your own work first**, so nothing is half-saved when the merge starts.

**Easy way (GitHub website):** open your fork → **Sync fork** → **Update branch**. Then `git pull` on your computer.

**The git way (what you'll do at a job):**

```bash
# one time only: tell git where upstream is
git remote add upstream git@github.com:meltingscales/MiloCyberCourse.git
git remote -v                      # origin = your fork, upstream = the original

# every time you want new material
git status                         # must be clean: commit your work first!
git fetch upstream                 # download what's new (changes nothing yet)
git log --oneline main..upstream/main   # see what's coming
git merge upstream/main            # bring it into your branch
git push                           # update your fork on GitHub
```

**Merge conflicts.** If upstream changed a file you also changed (e.g. a hint was fixed in a skeleton you already solved),
git stops and marks the file as *conflicted*. That's normal and fixable:

1. `git status` lists the conflicted files.
2. Open each one. VS Code shows **Accept Current / Accept Incoming / Accept Both** buttons above each conflict.
   * *Current* = your version, *Incoming* = upstream's version.
   * For a course file you solved, you almost always want **your** answer, plus any upstream fixes to the comments.
   * For grader files (`grader/`, `.github/`, `scripts/`) and READMEs, take **upstream's** version: you shouldn't be editing those.
3. Make sure no `<<<<<<<`, `=======` or `>>>>>>>` lines are left, then:
   ```bash
   git add <the files you fixed>
   git commit                     # finishes the merge
   git push
   ```
4. Panicking? `git merge --abort` puts everything back the way it was before the merge.

After syncing, run `pytest` to see the new items show up as TODO.

## how to learn

- No Starch Press
- YouTube tutorials
- Free and open course material from MIT or similar
- w3schools
- Google

## what is this
intended to teach someone a bachelors then masters level cyber knowledge

every course item involves an auto-grader assisted by github actions CICD, and every course item is interactive - hands on keyboard, write, run, read results loop

auto grader prints useful tabular format with relevant columns for what learner has worked on

auto grader checks solutions from https://github.com/meltingscales/MiloCyberCourse-solutions as reference solutions - results matter more than implementations (although method names, class names, and file names may need to match where necessary)

course (this repo) has skeleton methods/classes/filenames with light hints and #FILLMEIN

encouraged to commit and push with `git` CLI as this is what industry uses

## courses

✅ = ready, with an auto-grader · 🚧 = planned · see `docs/REVAMP-ROADMAP-2026.md` for the plan

### The beginner path (being built)

Do these in order. Each one assumes only the ones before it, starting from everyday computer use.

- 🚧 **course0-computerFoundations**: what an operating system does, files and programs, processes, users and admin rights, reading errors, a glossary
- 🚧 **course1-terminal**: the shell, the prompt, folders and paths, running programs, PATH, "command not found"
- 🚧 **course2-networks**: clients and servers, IP addresses, DNS, ports, TCP/UDP, HTTP and HTTPS, what happens when you open a website
- 🚧 **course3-securityFoundations**: threats, vulnerabilities and risk, authentication vs authorization, hashing vs encryption, phishing, logs, ethics
- 🚧 **course4-devEnvironment**: VS Code, source files, running a program, choosing the Python interpreter, reading error messages, the debugger, a setup check
- 🚧 **course5-pythonFromZero**: Python one concept at a time, with the old course1 projects as milestones
- 🚧 **course6-git**: version control, GitHub Desktop first, then the command line, then SSH keys
- 🚧 **course7-practicalSecurity**: early cyber wins: suspicious URLs, passwords, certificates, login logs, hashes, an incident timeline (can start after course3)
- 🚧 **course8-linux**: users and permissions, processes and services, logs, SSH, hardening
- 🚧 **course9-dataAutomation**: logs, CSVs, Excel reports and charts with Python (the old course4)

### Parked: being reorganised

These are the old courses whose items are moving into the beginner path. They still work and are still graded.

#### ✅ course900-git (was course0; becomes the final assessment of course6-git)

- **p0a.** Play https://ohmygit.org/, then practice on your own throwaway GitHub repos
- **p0b.** How to `ssh-keygen` and use git over SSH properly. HTTPS is not recommended unless a corporate firewall demands it.

#### ✅ course901-programmingBasics (Python) (was course1; becomes milestones in course5-pythonFromZero)

- **p1a.** What is a REPL
- **p1b.** Basic data types
- **p1c.** Reading input from a user
- **p1d.** How to use a debugger (REALLY IMPORTANT). This is foundational: stepping through program execution and reading the stack and local variables. VS Code, with a few examples and video links.
- **p1e.** Basic addition program (stdin/stdout)
- **p1f.** Basic slot machine game (stdin/stdout)
- **p1g.** Basic GUI: yes/no buttons, close the window (tkinter)
- **p1h.** Basic GUI calculator (tkinter)

#### ✅ course904-pythonExcel (was course4; becomes most of course9-dataAutomation)

- **p4a.** ✅ A CSV of apple harvest yields and rainfall: a free, no-work example of reading a CSV and calculating basic statistics (stdlib, no pandas yet)
- **p4b.** ✅ A CSV of student grades over time: average grades per student, then sort by top average
- **p4c.** ✅ "Who's attacking my server?": parse a web server access log for top IPs, top URLs, 404 storms and requests per minute, then flag brute-force login attempts
- **p4d.** ✅ SSH brute-force detector: failed logins per IP/username in a Linux `auth.log`, find the attacker who got in, and build an incident timeline
- **p4e.** ✅ Leaked password analysis: most common passwords, lengths, username reuse, how many pass a 12-character rule (synthetic breach data)
- **p4f.** ✅ Spot the fraud with Benford's law: find the employee whose expense amounts are made up
- **p4g.** ✅ Pandas: redo 4b in a few lines (`groupby`, `sort_values`), then explore a video-game stats dataset
- **p4h.** ✅ Charts with matplotlib: grades over time, attacks per hour from 4c
- **p4i.** ✅ Real Excel with openpyxl: read a multi-sheet `.xlsx`, write a formatted report with formulas and colours
- **p4j.** ✅ Messy data cleanup: mixed date formats, blanks, duplicates, inconsistent names, "N/A"
- **p4k.** ✅ Your own data: analyze a Spotify / YouTube / Discord data export (graded on a sample file; your real export is the bonus)
- **p4l.** ✅ Phishing triage: score emails with simple rules from their metadata, then measure your accuracy against labels

### Later tracks

Optional advanced material for after the beginner path. Pick the ones that interest you, in any order.

#### ✅ trackA-architecture (was course2-LC3-and-logisim)

- **A2a.** Logic gates in Logisim: AND, OR, NOT, XOR, NOR, NAND
- **A2b.** Rebuild NOT, AND, OR, NOR and XOR from NAND gates only (NAND is universal)
- **A2c.** Half adder
- **A2d.** Full adder (two half adders + OR)
- **A2e.** 4-bit ripple-carry adder (four full adders, splitters)
- **A2f.** Binary, hex, two's complement, and hand-assembling LC-3 machine code
- **A2g.** LC-3: add two registers
- **A2h.** LC-3: subtract (no SUB instruction: NOT + 1)
- **A2i.** LC-3: multiply with a loop
- **A2j.** LC-3: hello world (`.STRINGZ` + `PUTS`)
- **A2k.** LC-3: largest number in an array (`LDR`, comparisons)
- **A2l.** LC-3: SHOUT (keyboard input with `GETC`, uppercase, `OUT`)
- Graded with headless Logisim-evolution (truth tables) and a small Python LC-3 assembler/simulator (`grader/lc3.py`).
- Background material: https://github.com/meltingscales/cs-350/tree/master/Logisim (Logisim circuits from IIT ARC LC-3/C tutoring)
- Ideas for later: subroutines + the stack (`JSR`/`RET`), a 4-bit ALU (ADD/AND/NOT + mux), building an LC-3 datapath in Logisim.

#### ✅ trackB-C (was course3)

- **B3a.** Hello world with `printf` examples
- **B3b.** `malloc` and `calloc`: get a few bytes and `printf` them (uninitialized memory)
- **B3c.** `memcpy` example (freebie) with `printf` before and after, showing the null byte: it's how `strcpy` and `memcpy` know when to stop
- **B3d.** Why people use C: sorting 1 million numbers, C vs Python
- **B3e.** Why C is dangerous: a buffer overflow and a `popen` command injection, each exploited and then fixed
- **B3f.** Structs, the precursor to objects (`student.id`, `student.grade`, `student.class_name`)

#### ✅ trackC-dataStructures (Python) (was course6)

Everything is built from scratch, and the grader counts operations to check Big-O, not just results.

- **C6a.** Dynamic array (how Python's `list` works): capacity doubling, amortized O(1) append
- **C6b.** Tuples: immutability, hashing, unpacking; tuples as dict keys and grid coordinates
- **C6c.** Singly linked list: O(1) push/pop at the ends, find, remove, reverse in place
- **C6d.** Doubly linked list as a deque: O(1) at both ends, O(1) removal of a node you hold
- **C6e.** Binary search tree: insert, search, remove (in-order successor), min/max, height, O(log n) search
- **C6f.** B-tree (search + insert with node splitting): how databases index data on disk
- **C6g.** Project: Snake in tkinter: a deque for the body and a set for O(1) collision checks
- **C6h.** The Iocaine Powder challenge (inspired by Saelee's IIT assignment): a rock-paper-scissors bot that reads its opponent, graded in a tournament against house bots

#### 🚧 trackD-webSecurity

- Go through the Django Girls tutorial and sites: https://tutorial.djangogirls.org/ (was the course7-DjangoGirls idea)
- bWAPP, a deliberately vulnerable web app (was the course8-bWAPP idea)

#### 🚧 trackE-crypto

- cryptopals challenges, TLS and SSL basics (see the ideas below)

#### 🚧 ideas for future tracks
- android button toggle app (simple, shows/hides a picture of a cat)
- basic android text editor app (simple to moderate)
- basic android "todo list" app (actually moderately complex)
- docker
- docker-compose
- virtualbox
- vagrant
- packer(and why we avoid it like the plague)
- htb labs
- ARTEX
- ollama/localAI
- dockerized jenkins to assemble a simple android apk and publish a release on jenkins
  - apk code is used from a previous lesson
- walkthrough of MITRE CWE
  - task: classify 20 different code snippets as either SQL injection, command injection, buffer overflow, or XML XXE
- cryptopals challenges?
- Tls and ssl basics
  - c program: init handshake to webserver
  - what are certs? self signed certs?
  - why TLS is secure
- Basic game rendering code- texture mapping to triangles on a cube
- Basic DOOM engine - small parts that render or control movement
