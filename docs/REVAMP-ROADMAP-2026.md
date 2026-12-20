# Revamp roadmap 2026: a beginner staircase

**Audience:** AI agents (and Henry) working on MiloCyberCourse and MiloCyberCourse-solutions.
**Source:** Milo's feedback, [`Milo_Cyber_Course_Curriculum_Feedback.md`](Milo_Cyber_Course_Curriculum_Feedback.md)
(text extracted from the `.docx` next to it). Read that first. This file turns it into work.
**Status:** started 2026-12-17. Tick the checkboxes as phases land, and record decisions in the [decision log](#decision-log).

## The problem in one paragraph

The course was written for someone who is already a junior programmer. Milo starts from **everyday computer literacy**.
Before the first real lesson, Milo has to deal with forks, clones, SSH, VS Code, interpreters, pip, venvs, pytest and
sudo, and Course 0 (Git) needs Git to be done. Python jumps from "type `2+2` in the REPL" (1a) to dicts, exceptions,
truthiness and tuples all at once (1b). The grader says *that* something failed but not *what kind* of problem it is.
**Fix: keep the rigor and the destination, and build a staircase under it.** Teach first, then practice, then grade.

## Ground rules for agents doing this work

1. **Don't lower the ceiling.** LC-3, C, exploitation and data structures stay. They move to *later tracks*; nothing gets deleted without an entry in the decision log.
2. **One or two new concepts per exercise**, and only concepts an earlier lesson has *taught* (not linked to). If an exercise needs a concept nothing earlier teaches, add a lesson or cut the exercise.
3. **Teach in the README itself.** External links are "further reading", never the main explanation.
4. **Every lesson uses the [lesson template](#lesson-template).** No exceptions for new material; old material gets it when it is moved.
5. **The default path is explicit.** Stop telling beginners "items mostly don't need to be done in order". The README and the progress map name *the* next lesson. Optional items are labeled optional.
6. **Both repos move together.** `grader/conftest.py::_check_whole_tree` wants every file under the solutions repo's `courses/` to exist in the learner repo, so any rename or move lands in both repos with matching paths, and the solutions CI (strict mode) must be green after each push.
7. **Write for Milo, not for a CS student.** Re-read the [learner profile](#learner-profile) before writing any lesson. If a sentence needs a word the glossary hasn't defined yet, define it or rewrite it.
8. **Pronouns:** none are stated for Milo, so write "Milo" or "the learner" (or they/them).
9. **Spaced recall and linked concepts.** Every lesson opens with "Remember?" questions from earlier lessons at growing intervals,
   and every course links its ideas to the others ([concept map](CONCEPT-MAP.md); rules in CLAUDE.md; enforced by `check_curriculum.py`).

### Exception to the "don't rename skeletons" rule (revamp only)

CLAUDE.md says not to rename released skeletons, to avoid merge conflicts in learners' forks. The revamp **does** rename
(the parking step below), once, on purpose: the only active learner is Milo, Milo hasn't got far into the current
material, and the new path is worth one disruptive sync. Rules for doing it:

* Use `git mv` so git's rename detection carries any of Milo's solved work across the merge.
* Do all the renames for a phase in **one commit per repo**, and push both repos together.
* Tell Milo before syncing (`guide/GETTING-UPDATES.md`, plus a note in the commit message).
* After the revamp, the normal "new files only" rule applies again.

## Learner profile

*(Milo's priority 1. Agents: treat this as the spec for "who is reading this".)*

* **Can:** use a PC day to day: browser, email, office apps, installing an app from a website or store, downloading files.
  Has real **process, operations, spreadsheet and automation** experience at work, so spreadsheets, procedures,
  checklists and "if this then that" thinking are familiar. Use those as bridges and analogies.
* **Cannot yet (assume zero):** programming in any language, the terminal/shell, files and paths beyond File Explorer,
  Git and GitHub, Linux, networking, how an OS works, developer tools (editors, interpreters, package managers, venvs, test runners).
* **Wants:** difficult material eventually, cyber-focused wins early, a clear "you are here / do this next", and a clear stop point per session.
* **Gets stuck on:** unstated prerequisites, setup problems that look like code problems, and exercises that require research to learn the concept.
* **Has a mentor (Henry)** at agreed checkpoints. Lessons should say when to stop and review with the mentor, and should never assume the mentor will fill a gap silently.

## Target structure

Milo's sequence numbers start at **Course −1**. A `course-1` folder is awkward in paths and in `pytest -k`, so the repo
numbers are **shifted by +1**. Always use this table when matching the feedback doc to the repo:

| Repo folder (new)                 | Feedback doc  | Focus                                      | Sources of existing material              |
|-----------------------------------|---------------|--------------------------------------------|-------------------------------------------|
| `course0-computerFoundations`     | Course −1     | OS, files, programs, processes, users, errors, glossary | new                              |
| `course1-terminal`                | Course 0      | shell, prompt, cwd, paths, PATH, shells compared | new                                 |
| `course2-networks`                | Course 1      | clients/servers, IP, DNS, ports, TCP/UDP, HTTP(S) | new                                |
| `course3-securityFoundations`     | Course 2      | CIA, threat/vuln/risk, authn vs authz, hashing vs encryption vs encoding, IR, ethics | new |
| `course4-devEnvironment`          | Course 3      | VS Code, source files, interpreters, running, reading errors, debugger, **setup check** | `guide/EDITOR.md`, 1d |
| `course5-pythonFromZero`          | Course 4      | Python one concept at a time               | 1a, 1b (split up), 1c, 1d, 1e, 1f, 1g, 1h as milestones |
| `course6-git`                     | Course 5      | version control, GUI first, then CLI, SSH last | course0-git (0a, 0b) as the final assessment |
| `course7-practicalSecurity`       | Course 6      | early cyber wins, mostly no or light code  | ideas from 4d, 4e, 4l (light versions)    |
| `course8-linux`                   | Course 7      | users, perms, processes, services, logs, SSH, hardening | 0b (SSH), bootstrap scripts as examples |
| `course9-dataAutomation`          | Course 8      | CSV, logs, reports, charts, Excel, timelines | course4-pythonExcel (4a–4l)             |
| `trackX-*` (lettered)             | Later tracks  | architecture, C, data structures, web, crypto, ... | course2, course3, course6 (old)     |

### Later tracks (`trackX-*`, decision 5)

Tracks are **optional branches after the core path**, not further steps, so they get letters instead of numbers. A letter
says "pick what interests you", so `trackA` doesn't have to come before `trackC`. Letters also keep `pytest -k` unambiguous
(`-k course1` would also match a `course10`, but `-k trackA` matches only track A), and the summary table sorts
them after `course0`–`course9`.

| Track folder                  | From (old)                 | Status                                          |
|-------------------------------|----------------------------|-------------------------------------------------|
| `trackA-architecture`         | `course2-LC3-and-logisim`  | Moved in Phase 0, kept whole                    |
| `trackB-C`                    | `course3-C`                | Moved in Phase 0, kept whole (C, memory, exploitation) |
| `trackC-dataStructures`       | `course6-dataStructures`   | Moved in Phase 0, kept whole                    |
| `trackD-webSecurity`          | README ideas: DjangoGirls, bWAPP | 🚧 stub                                   |
| `trackE-crypto`               | README ideas: cryptopals, TLS/SSL basics | 🚧 stub                           |
| `trackF-powershell`           | new (owner request 2026-12-19)  | ✅ F1–F8. Opens after course1, not course5: it needs no Python |
| `trackG+`                     | `courses/README.md` "ideas for future tracks": Docker, VMs, Android, CWE classification, HTB, local LLMs, ... | 🚧 assign letters as each one is started |

**Track item IDs:** the track letter + the old ID: `2g` → `A2g`, `3e` → `B3e`, `6h` → `C6h`. Use them in the
`@pytest.mark.item(...)` marker, in test function names (`test_A2g_add`), and as the course name `trackA-architecture`.
Item *folders* keep their names (`2g_add/`), so each move is one folder rename per course. New items in a track continue
the old letters (`A2m`, ...); brand-new tracks use letter + number (`D1`, `D2`, ...).
Test files: `grader/test_trackA_architecture.py`, `test_trackB_c.py`, `test_trackC_data_structures.py`.

### Parking the current courses that get split up (course9NN)

The current courses that are being **split up and moved into the new path** move out of the way into `course9NN-*`, where `NN` is
the old number. That frees the numbers 0–9 for the new path and makes the old → new mapping obvious. Nothing in `course9NN` is on
the default path; `courses/README.md` lists them under "Parked: being reorganised". Each parked folder is deleted once its phase has moved
everything out. (Old course2, course3 and course6 are kept whole, so they skip parking and go straight to their track, above.)

| Old folder                      | Phase 0 destination                | Fate                                                                        |
|---------------------------------|------------------------------------|-----------------------------------------------------------------------------|
| `course0-git`                   | `course900-git` (parked)           | Becomes the final assessment of `course6-git` (Phase 4).                    |
| `course1-programmingBasics`     | `course901-programmingBasics` (parked) | Split into `course5-pythonFromZero` lessons + milestones (Phase 2).     |
| `course2-LC3-and-logisim`       | `trackA-architecture`              | Later track. Kept whole.                                                    |
| `course3-C`                     | `trackB-C`                         | Later track. Kept whole.                                                    |
| `course4-pythonExcel`           | `course904-pythonExcel` (parked)   | Becomes most of `course9-dataAutomation`; light versions seed `course7` (Phases 3, 5). |
| `course6-dataStructures`        | `trackC-dataStructures`            | Later track. Kept whole.                                                    |

**Item IDs while parked:** prefix the old ID with `p` (`1e` → `p1e`) in the `@pytest.mark.item(...)` marker and in test
function names (`test_p1e_addition`). Item
*folders* keep their names (`1e_addition/`) to keep the rename small. Rename the test files to match (`test_course901_programming_basics.py`).

**`pytest -k` caveat (applies to `p` and track IDs alike):** `-k` matches **substrings, ignoring case**. So `-k p1e`
and `-k A2g` select exactly the parked or track item, but a bare `-k 2g` matches `test_A2g_add` *and* a future new
`test_2g_...`. To select a new core item exactly, use `-k test_2g` (`test_a2g` doesn't contain `test_2g`), or the
planned `check` command, which must select by exact item ID (see "Grader and tooling changes").

**For every Phase 0 move (parked or track):** update the `C`/`P` constants in the test file, `grader/lc3.py`'s usage text,
the docstring in `grader/logisim.py`, the course mentions in `scripts/bootstrap-*.{sh,ps1}`, the course READMEs' own
`pytest -k` examples, and `tools/gen_circuits.py` / `tools/gen_course4_data.py` output paths in the solutions repo.

## Lesson template

*(Milo's priority 8, and the "Separate instruction, practice and assessment" section.)* The template lives in
**[`docs/LESSON-TEMPLATE.md`](LESSON-TEMPLATE.md)**: the files in a lesson folder (README / demo / predict / guided / exercise),
the 12 README sections, the writing rules, and a copy-paste README skeleton.

## Learner-facing docs

*(Added 2026-12-17, on the owner's request that reading be sensible for Milo.)* The root README is a short front door with a
"Map of everything". The getting-started material lives in `guide/` as a chain of linked pages, read in order:
START-HERE → SETUP → EDITOR → CHECKING-YOUR-WORK → WHEN-YOU-ARE-STUCK → GETTING-UPDATES. The full course list is in
`courses/README.md`, and the plain-language glossary is in `courses/course0-computerFoundations/GLOSSARY.md`. Every page has a breadcrumb.
`WHEN-YOU-ARE-STUCK.md` is the stopgap for "the grader can't tell me what kind of problem I have" until the grader's failure categories exist.

## Grader and tooling changes

These answer "the autograder can't tell me which kind of problem I have" and the progress-map requests.

- [x] **`curriculum.toml`** at the repo root (read with stdlib `tomllib`): courses in order (`group` core / parked / track),
      each item's `id`, `title`, `requires`, `minutes = [min, max]` and `optional`, plus `[[checkpoint]]`s that courses name in `checkpoint_after`.
      This is the single source for the default path. The field reference is at the top of the file.
      `scripts/check_curriculum.py` checks it against the grader's item markers (both ways), the folders, unknown ids and `requires` cycles.
      It runs in the solutions CI (step 0), together with `scripts/check_links.py`, which checks every relative Markdown link and `#anchor`.
      Parked/track `requires`, reviewed 2026-12-17:
      *certain*, from the course text or code: 2c→2d→2e, 2g→2h→2k, 4b→4g, 4b+4c→4h (charts.py reads their data), 0a→0b (0b's check reads whoami.txt);
      *concept order*, nothing in the code depends on it: A2a→A2b/A2c, A2f→A2g/A2j, A2g→A2i, A2h+A2j→A2l, B3a→B3b/B3d/B3f, B3b→B3c→B3e, C6c→C6d, C6e→C6f.
      Course-level track `requires`: trackA/B/C←course5 (trackB with a one-time WSL setup in its README; owner decision), trackD/E←course9 (judgment call; revisit in Phase 6).
      These matter once the grader reads `requires` ("TOO EARLY"): a wrong one blocks Milo, while a missing one only loses a hint.
- [ ] The README course list is generated from `curriculum.toml`, or checked against it (today `courses/README.md` is hand-written).
- [x] **Progress map** (`grader/progress.py`, done 2026-12-17): `pytest` (and the CI step summary) ends with "You are here: 5d. Done: ... Next: 5e. Unlocks: ... Next mentor checkpoint: after 5h".
      Shown only on a full run (a `-k` run would make everything else look unfinished). Optional items are counted but never "next".
- [x] **Failure categories** (done 2026-12-19; `SETUP:` / `SYNTAX:` labels in `conftest.py`, `tip: do X first` in `progress.py`) in the Details column, worked out by the grader before it compares output:
      `SETUP` (tool missing, wrong Python version, not run from the repo root → say which and point to the setup check),
      `SYNTAX` (`py_compile` fails → show the line and the caret), `MISSING` (exists today), `TOO EARLY` (a `requires` item
      isn't PASS yet → "do 5c first"), and `WRONG` (runs, but output differs → the existing hint). Link each to the lesson's "Common errors".
      Done as: SETUP = a package from requirements.txt missing, or no solutions repo (+ a Python < 3.12 warning); SYNTAX = the item's
      `.py` files don't compile, or gcc's "does not compile". WRONG has no label (an unlabeled FAIL is a wrong answer). Not done: the link
      to the lesson's "Common errors", and SETUP for "not run from the repo root" (`check.py` changes to the repo root itself).
- [x] **Setup check** (Milo's priority 3, done 2026-12-17): `py scripts/check_setup.py` checks one thing at a time
      (Python ≥ 3.12, in the course folder, Git, the clone is a fork not upstream, pytest, the solutions repo next to it, VS Code).
      For each it says what it's *for*, then OK / FIX, and for FIX the one next step. `--tracks` adds Java + Logisim and gcc as
      optional checks. Linked from Setup step 5 and "When you're stuck". Not done: a PowerShell wrapper (not needed: `py` works),
      and running it in CI (CI's environment is always complete, so it would add noise, not information).
- [x] **Bootstrap scripts by stage** (done 2026-12-19): the default install covers the core path only (Git, Python, VS Code, pytest;
      GitHub Desktop is installed by hand in Setup step 3, before the repo exists).
      Java/Logisim, gcc and WSL are opt-in track flags (`--track architecture`, `--track c`, `--track all`; `-Track` on Windows).
      Both scripts also skip anything already installed. CI uses `--track all`. Keep `bootstrap-linux.sh` and `bootstrap-windows.ps1` in sync (CLAUDE.md rule).
- [x] **A `check` command** (done 2026-12-19): `py check.py 0a` (several ids, or a course like `course1`), a Python file at the repo
      root instead of `check.ps1` / `check.sh`: `.ps1` files are blocked by Windows' default execution policy, and one file works everywhere.
      It runs pytest with conftest's `--item=` option, which selects by the `item` marker's exact ID, not `-k`, because `-k` matches substrings.
      Unknown ids get a "did you mean". course0/1 docs and `answers.txt` headers use it.
- [x] **Reference outputs leak into the solutions folder** (fixed 2026-12-19: `run_py` deletes what a reference program creates, and the tree check uses `git ls-files`) (found in Phase 0, and it predates the rename): running the grader
      locally runs the 4h/4i/4j reference scripts, which write `attacks.png`, `grades.png`, `report.xlsx` and `signups_clean.csv`
      next to themselves in the solutions checkout. The end-of-run whole-tree check then reports them as "MISSING FILE" in the
      learner repo. CI doesn't notice because it only greps the table rows. Fix: run references in a temp copy, or make the
      tree check skip files the solutions repo's git ignores.

## Getting started without Git (no-Git onboarding route)

Git moves to course6, but grading and syncing currently need a fork and a push. The plan:

* **Mentor checkpoint 0 (setup day, done together):** Henry and Milo fork and clone with **GitHub Desktop**, run the bootstrap and the setup check.
  `guide/SETUP.md` says plainly: "you're using a few buttons you don't understand yet; course6 explains them."
* Courses 0–5 are graded **locally** (`check`), with GitHub Desktop's *Commit* + *Push* buttons as a rote "save to the cloud" step.
  CI still runs but isn't needed to make progress.
* `course6-git` then explains what those buttons were doing: concepts first, with GitHub Desktop / VS Code Source Control,
  then the CLI, then SSH keys (old 0b) last. The old `course900-git` items become its final assessment.

## Phases

Ordered by Milo's priority list. Each phase ends with a pilot (below) before the next one starts. Don't build three phases ahead of the learner.

### Phase 0: groundwork *(priorities 1, 7)*
- [x] Extract the feedback to Markdown; write this roadmap; point CLAUDE.md at it.
- [x] Owner confirms open decisions 1–4 (numbering shift, parking scheme, GitHub Desktop route, course7 in parallel).
- [x] Owner decides open decision 5: lettered tracks (`trackA-*`, ...).
- [x] In **both** repos, in one commit each: park old course0, course1 and course4 as `course9NN-*`, and move old course2, course3 and course6 to `trackA/B/C-*` (rules above); solutions CI green.
      Each moved course's README now opens with a "Parked" or "Later track" banner. (`trackC-dataStructures` has no README; old course6 never had one.)
- [x] Rewrite the README "courses" section: the new path (✅/🚧), then "Parked: being reorganised", then "Later tracks". Remove the "Stuck? Skip it / any order" paragraph, and the course5-TBD AI TODO (this roadmap replaces it).
      The DjangoGirls / bWAPP ideas are now `trackD-webSecurity`, and cryptopals / TLS are `trackE-crypto` (both 🚧).
- [x] Add `curriculum.toml` with the empty new courses, and the lesson template as `docs/LESSON-TEMPLATE.md` (moved out of this file).
- [x] Glossary started: `courses/course0-computerFoundations/GLOSSARY.md` (about 60 terms the guide pages and early courses use).
- [x] Learner-facing docs split up so they read sensibly for Milo (see [Learner-facing docs](#learner-facing-docs)): a short README with a
      "Map of everything", `guide/` pages, `courses/README.md`, breadcrumbs on every course README. The agent-only README notes moved to CLAUDE.md.
- [ ] **Pilot this with Milo**: setup day using `guide/SETUP.md`, then the guide pages in order. Log blockers (see "Continuous: pilot with Milo").

### Phase 1: computer foundations, terminal, setup check *(priorities 2, 3)*
- [x] `course0-computerFoundations` (2026-12-17): 0a operating systems, 0b files and extensions (sample folder with an
      `invoice.pdf.exe`), 0c local/remote and downloading vs installing, 0d processes (a saved `tasklist` with a lookalike
      `svch0st.exe`), 0e users and admin (UAC, least privilege), 0f reading errors (six messages sorted into setup / folder / typo / permission).
      README + plain-text `answers.txt` per lesson (`check_answers`, with per-question hints). No Python needed yet.
      The feedback's glossary topic is `GLOSSARY.md`. Not done: a lesson graded on something the learner *makes*: 0b/0d answer
      questions about provided files instead, because machine-specific facts (your own PIDs) can't be compared with a reference.
- [x] `course1-terminal` (2026-12-17): 1a prompt/commands/arguments, 1b pwd/ls/cd (a folder maze with a code word), 1c absolute and
      relative paths, 1d mkdir/cp/mv (the learner builds `my_project`; graded on the tree, in a `BUILD-HERE.md` folder instead of a
      gitignored playground, so CI can see it; GitHub Desktop's Discard changes is the reset), 1e running programs and why the folder
      matters, 1f PATH, "not recognized" and `.\`, 1g PowerShell / cmd / Git Bash / WSL / Linux compared. PowerShell first.
      Checked by hand in Windows PowerShell 5.1: 1d's commands as written (including the UTF-16 `echo >`), 1e's and 1f's programs.
- [ ] **Pilot course0 and course1 with Milo** and log blockers. Expect wording fixes; the answer keys accept common variants
      (case, `\` or `/`, `b` or `b)`), but a reasonable answer may still be missing from the alternatives in `tools/gen_course01.py`.
- [x] Setup check + progress map + "tip: do X first" (the `TOO EARLY` part of the failure categories).
- [x] The rest of the failure categories: `SETUP` and `SYNTAX` labels in the Details column (see the grader section).
- [ ] **Mentor checkpoints:** after setup (checkpoint 0) and after `course1-terminal`.

### Phase 2: editor and Python from zero *(priority 4)*
- [ ] `course4-devEnvironment`: the feedback's Course 3 list. Turn `guide/EDITOR.md` into proper lessons here. Debugger (old 1d) goes at the end.
- [ ] `course5-pythonFromZero`: one lesson per topic in the feedback's Course 4 list (about 20). Lessons are small; most have only predict + guided + exercise.
      Old items become **milestones**, each placed after the lessons it needs:
      1a → part of `print()`/numbers; 1b → split across numbers, strings, booleans, lists, dicts, tuples/sets, exceptions;
      1c → after input; 1e (addition) → after converting strings to numbers; 1d (debugger) → after functions;
      1f (slots) → after exceptions + breaking a problem into functions; 1g/1h (tkinter) → optional milestones at the end.
      Grader-side, the milestone tests can stay as they are; only paths and IDs change.
- [ ] Every course5 skeleton reviewed: does it use anything not yet taught? (type hints, `os.environ`, `random`, sets, ... in 1f must each be taught first or removed from the skeleton.)
- [ ] **Mentor checkpoint:** after the first programming module.

### Phase 3: networks, security foundations, practical security *(priority 6)*
- [ ] `course2-networks` and `course3-securityFoundations` from the feedback's Course 1 and 2 lists. Mainly concepts, so mostly
      README + quizzes, plus deterministic offline hands-on tasks: read a saved HTTP request/response and answer questions;
      read saved `nslookup`/`ping`/`tracert` output; tell private from public IPs; label encode / hash / encrypt examples.
      Allowed on CI: Python's stdlib against a local server the grader starts (never the real internet).
- [ ] `course7-practicalSecurity`: the feedback's Course 6 list, with no or very little code (it can run before or alongside course5).
      Light versions of 4d (read a login log by eye, find the repeated failures), 4e (compare passwords), 4l (phishing indicators),
      plus `Get-FileHash`/`sha256sum`, browser certificate inspection, and an incident timeline. Same safe synthetic data rules as course4.
- [ ] **Mentor checkpoints:** after networking and after the first practical security project.

### Phase 4: Git *(priority 5)*
- [ ] `course6-git`: the feedback's Course 5 list, GUI first, then CLI, SSH last. `course900-git` moved in as the final assessment; delete the parked folder.
- [ ] `guide/GETTING-UPDATES.md` becomes a course6 lesson (its CLI part especially); the guide keeps the GitHub Desktop version.
- [ ] **Mentor checkpoint:** after Git.

### Phase 5: Linux and data automation
- [ ] `course8-linux`: the feedback's Course 7 list. WSL setup becomes a lesson *here*, not part of bootstrap. trackB-C opens earlier (after course5), so its README has a one-time WSL setup as a stopgap; once this lesson exists, replace that section with a link to it.
- [ ] `course9-dataAutomation`: move `course904-pythonExcel` items in (they're already at the right level for after course5),
      add the lesson template to each, and fill the gaps the feedback lists (incident timelines, reports). Delete the parked folder.

### Phase 6: later tracks *(priority 7, finished)*
- [ ] For `trackA`, `trackB` and `trackC` (named and moved in Phase 0):
      add the lesson template's "Assumed knowledge" + "Time" + "Stop point" to each item, and state each track's prerequisites from the core path.
- [ ] Turn the remaining future-course ideas (`courses/README.md`, "ideas for future tracks") into track stubs (🚧) in `curriculum.toml`. trackD and trackE are already there.

### Continuous: spaced recall
Done 2026-12-19: "Remember?" in every lesson (spaced by lesson distance), `recalls` checked, [concept map](CONCEPT-MAP.md), "Connects to".
**On hold until Milo's feedback on "Remember?"** (owner decision 2026-12-19), the parts that make it real spaced repetition:
- [ ] `py review.py`: ~5 "Remember?" questions from passed lessons, weighted to older ones and ones missed before. Intervals in
      *days* (learned-on date from git: when the lesson first passed), results in a small local file. The progress map nudges after a few days without one.
- [ ] A short graded review lesson at each mentor checkpoint, mixing questions from every earlier course.
- [ ] "Remember?" for the parked courses and tracks A–C, as each is rewritten to the lesson template (Phases 2, 5, 6).

### Continuous: pilot with Milo *(priority 9)*
- [ ] After each phase, Henry watches Milo do the new lessons **without filling in missing steps silently**.
- [ ] Every blocker goes in [`docs/revamp/PILOT-LOG.md`](revamp/PILOT-LOG.md) (template created 2026-12-19): date, lesson, what blocked, kind (concept / setup / wording / too big / grader), the fix, and the commit.
- [ ] Agents: before starting a phase, read the pilot log and fix the open blockers first.

## Definition of done (per lesson)

* Follows the lesson template; every term used is defined here or earlier.
* Introduces at most two new concepts, both taught in the README.
* `requires`, `minutes` and `core/optional` are set in `curriculum.toml`.
* The guided lab runs with plain `py guided.py` and prints ✓/✗ with hints.
* The graded test has an `item` marker and a beginner-readable assertion message; a `SYNTAX`/`SETUP` failure shows as such, not as a wrong answer.
* The solved version is in the solutions repo at the same path; solutions CI (strict) is green.
* `courses/README.md`, the course's README and `curriculum.toml` agree; `scripts/check_curriculum.py` and `scripts/check_links.py` pass.

## Open decisions (ask the owner before Phase 0 renames)

1. ~~Shift the numbering by +1 (feedback "Course −1" = repo `course0`)?~~ **Yes** (2026-12-17).
2. ~~Park the old courses as `course9NN` with `p`-prefixed item IDs?~~ **Yes** (2026-12-17).
3. ~~Onboarding: GitHub Desktop with the mentor on setup day, local grading until course6?~~ **Yes, GitHub Desktop** (2026-12-17).
4. ~~Allow `course7-practicalSecurity` straight after course3, as an optional parallel path (its core lessons need no Python)?~~ **Yes** (2026-12-17).
   `curriculum.toml` gives course7's core lessons `requires` only up to course3, and the progress map offers it alongside course4–6.
5. ~~Final track names and numbers?~~ **Lettered tracks, `trackA-architecture`, `trackB-C`, `trackC-dataStructures`, ...** (2026-12-17).
   Rejected: `course10+` (`-k course1` matches it, sorts between course1 and course2, suggests an order), named tracks
   without letters (awkward IDs), and keeping `course9NN` for good (mixes "parked" with "finished track").
   The three kept-whole courses go straight to their tracks in Phase 0, so Milo syncs one rename instead of two.

## Decision log

| Date       | Decision | By |
|------------|----------|----|
| 2026-12-17 | Roadmap created from Milo's feedback; Milo's sequence adopted as the new core path. | Henry |
| 2026-12-17 | Open decisions 1–4 accepted as proposed: +1 numbering, `course9NN` parking with `p` IDs, GitHub Desktop onboarding, course7 allowed in parallel after course3. | Henry |
| 2026-12-17 | Decision 5: lettered tracks. Old course2/3/6 → `trackA-architecture`/`trackB-C`/`trackC-dataStructures` in Phase 0 (no parking); IDs = letter + old ID (`A2g`). Only old course0/1/4 are parked as `course9NN`. | Henry |
| 2026-12-17 | Learner docs split for readability: README front door + "Map of everything", `guide/` chain, `courses/README.md`, glossary. `curriculum.toml` + its checker and a link checker added to solutions CI. | Henry |
| 2026-12-19 | New `trackF-powershell` (F1–F8: scripts, pipeline, loops, CSV reports, security log, `.docx` → text/Markdown), opening after course1. Spaced recall: "Remember?" in every lesson + `recalls` in curriculum.toml (checked), `docs/CONCEPT-MAP.md`, "Connects to" in course READMEs. | Henry |
| 2026-12-19 | Grader: `SETUP:`/`SYNTAX:` labels, `py check.py <id>` (exact `--item=` selection), no more reference-output leak. Bootstrap scripts install the core path by default, tracks with `--track`, and skip what's installed. | Henry |
| 2026-12-17 | Setup check (`scripts/check_setup.py`), progress map and "do X first" tips (`grader/progress.py`). | Henry |
| 2026-12-17 | Phase 1 content: course0 (0a–0f) and course1 (1a–1g) written and graded; `check_answers` + `BUILD-HERE.md` added to the grader. | Henry |
| 2026-12-17 | Prerequisites reviewed: A2i←A2g, A2j←A2f, A2l←A2h+A2j. trackB-C opens after course5 (was course8), with a beginner WSL setup section in its README. | Henry |
| 2026-12-17 | Phase 0 rename done in both repos: `course900-git`, `course901-programmingBasics`, `course904-pythonExcel`, `trackA-architecture`, `trackB-C`, `trackC-dataStructures`; test files and item IDs renamed to match. | Henry |
