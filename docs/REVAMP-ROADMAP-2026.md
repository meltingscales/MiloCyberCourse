# Revamp roadmap 2026: a beginner staircase

**Audience:** AI agents (and Henry) working on MiloCyberCourse and MiloCyberCourse-solutions.
**Source:** Milo's feedback, [`Milo_Cyber_Course_Curriculum_Feedback.md`](Milo_Cyber_Course_Curriculum_Feedback.md)
(text extracted from the `.docx` next to it), and Milo's follow-up of 2026-12-20,
[Development Addendum 02](MiloCyberCourse_Development_Addendum_02.docx.md) ("the addendum" below). Read both first. This file turns them into work.
**Status:** started 2026-12-17. Tick the checkboxes as phases land, and record decisions in the [decision log](#decision-log).

**Where we are (2026-12-28):** the whole core path is written: course0 to course9, and the capstone (course10). Tracks A to G are ready.
The certification map, mentor sign-offs, mixed labs, side quests and the portfolio page exist too. **Nothing has been piloted yet**: Milo has been asked to try 0a–0c.

**Next, in this order:**
1. **Pilot** with Milo, from 0a on, and fix what blocks. Everything below depends on it. Expect changes in all later courses, too.
2. **After the 0a–0c pilot:** give 0a–0c the new template sections too (Ready?, Why it matters, More examples, Explain it back). They stay as they are until Milo has tried them.
3. **On a real Windows PC**, by hand: VS Code in course4, the debugger in 5t, Ubuntu (WSL) in course8 and trackB, Logisim in trackA. The tests can't see those.
4. **Planned tracks** H to K (containers, Android, code weaknesses, local AI), when somebody wants one.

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
10. **The material is the primary instructor.** A lesson is ready when a learner at its stated prerequisite level can explain the idea
    and attempt the task from the material alone. The mentor adds demonstrations, feedback and context, not missing steps.
11. **The command line is the laboratory, not the classroom.** Explain the idea in readable pages, with a picture where it helps, *before* asking for a command.
    Teach the purpose before the tool, the tool before its syntax, and the syntax before combining commands.
12. **When Milo gets stuck, suspect the lesson first.** Check the prerequisite, explanation, wording and setup before concluding that it needs more practice.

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
* **Goal:** become a capable junior cybersecurity professional at Drakonix Systems, with recognized certifications along the way
  (Network+ and Security+ first), and *keep* what was learned.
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
| `trackA-architecture`         | `course2-LC3-and-logisim`  | ✅ A2a–A2m, rewritten to the lesson template (2026-12-28) |
| `trackB-C`                    | `course3-C`                | ✅ B1a–B3g, rewritten to the lesson template (2026-12-28) |
| `trackC-dataStructures`       | `course6-dataStructures`   | ✅ C1a–C6i, rewritten to the lesson template (2026-12-28) |
| `trackD-webSecurity`          | README ideas: DjangoGirls, bWAPP | ✅ 11 lessons (D1–D11), opens after course5 |
| `trackL-gamesAndGraphics`     | README idea: texture mapping, a basic DOOM engine | ✅ 22 lessons (L1–L22), opens after course5. L18–L22 stand before L16 and prepare it (2026-12-30). L16 is a project, "MiloCraft" (2026-12-29) |
| `trackE-crypto`               | Owner idea 2026-12-28 (by hand); README ideas: cryptopals, TLS/SSL basics | ✅ by-hand part (E1–E11), opens after course3. 🚧 Python part, after course5 |
| `trackF-powershell`           | new (owner request 2026-12-19)  | ✅ F1–F9. Opens after course1, not course5: it needs no Python |
| `trackG-sql`                  | new (owner request 2026-12-27)  | ✅ ready (G1–G12): see [Phase 6b](#phase-6b-trackg-sql). Opens after course1: it needs no Python |
| `trackH+`                     | `courses/README.md` "ideas for future tracks": Docker, VMs, Android, CWE classification, HTB, local LLMs, ... | 🚧 assign letters as each one is started |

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

## Addendum 02: what it asks for and where it lands

The addendum keeps the course structure and adds to it. Each patch is worked out in the section named here; build on what exists, don't start a parallel system.
Its course numbers are already the repo's numbers (course2 = networks), so the shift table above does **not** apply to it.

| Patch | Priority | Asks for | Already there | Work |
|-------|----------|----------|---------------|------|
| 00 | P0 | Self-contained lessons, visuals, readiness check, teach-back | Lesson template, "Remember?", stop points | [Phase 1b](#phase-1b-retrofit-courses-0-and-1-addendum-patches-00-02-03-05) |
| 01 | P0 | Certification objective markers and a coverage report | Nothing | [Certification mapping](#certification-mapping-addendum-patch-01) |
| 02 | P0 | Calendar-based spaced review | `recalls`, "Remember?" by lesson distance | [Spaced recall](#continuous-spaced-recall-addendum-patch-02) |
| 03 | P0 | Tooltips, hints in layers, failure feedback | Glossary links, one-layer `#hint` lines, SETUP / SYNTAX / "do X first" | [Phase 1b](#phase-1b-retrofit-courses-0-and-1-addendum-patches-00-02-03-05) |
| 04 | P1 | Skill tree, XP, quests, achievements | Progress map | [Skill tree](#phase-7-skill-tree-and-motivation-addendum-patch-04) |
| 05 | P0 | One-minute feedback form per lesson | Pilot log | [Phase 1b](#phase-1b-retrofit-courses-0-and-1-addendum-patches-00-02-03-05) |
| 06 | P1–P2 | Cumulative assessments, capstone, portfolio, role mapping | Mentor checkpoints | [Assessment](#phase-8-assessment-capstones-and-role-readiness-addendum-patch-06) |

**Order:** Phase 1b, then Phases 2–6 with certification markers added as each lesson is written, then Phases 7 and 8. Each course's
cumulative review is written with that course, not saved for Phase 8.

**One learner state file.** Reviews, hint use, feedback and mentor sign-offs share one local, gitignored file, `.milo/state.json`, with a
`schema` number, so an old file can be upgraded. XP, levels and badges are *calculated* from it and the grader's results, never stored.
It needs a safe write (temp file, then rename), an export/import command (it isn't in git, so a new clone would lose it),
and a map from old lesson ids to new ones for renames.

## Lesson template

*(Milo's priority 8, and the "Separate instruction, practice and assessment" section.)* The template lives in
**[`docs/LESSON-TEMPLATE.md`](LESSON-TEMPLATE.md)**: the files in a lesson folder (README / demo / predict / guided / exercise),
the README sections, the writing rules, and a copy-paste README skeleton.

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
      Course-level track `requires`: trackA/B/C←course5 (trackB with a one-time WSL setup in its README; owner decision), trackD/E←course9 (judgment call; since 2026-12-28 trackD←course5, and trackE←course3 for its by-hand part).
      These matter once the grader reads `requires` ("TOO EARLY"): a wrong one blocks Milo, while a missing one only loses a hint.
- [x] (checked by `scripts/check_lists.py`, 2026-12-28) The README course list is generated from `curriculum.toml`, or checked against it (today `courses/README.md` is hand-written).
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
      Both scripts also skip anything already installed. CI uses `--track all`. The Linux script supports apt and pacman (CachyOS, Arch; 2026-12-27). Keep `bootstrap-linux.sh` and `bootstrap-windows.ps1` in sync (CLAUDE.md rule).
- [x] **A `check` command** (done 2026-12-19): `py check.py 0a` (several ids, or a course like `course1`), a Python file at the repo
      root instead of `check.ps1` / `check.sh`: `.ps1` files are blocked by Windows' default execution policy, and one file works everywhere.
      It runs pytest with conftest's `--item=` option, which selects by the `item` marker's exact ID, not `-k`, because `-k` matches substrings.
      Unknown ids get a "did you mean". course0/1 docs and `answers.txt` headers use it.
- [x] **"My answers" page** (owner request 2026-12-27): after grading, GitHub renders the learner's answered questions to `my-answers.html` and replaces it in the fork's `my-answers` release.
      Documented in `guide/CHECKING-YOUR-WORK.md`. Still to confirm in Milo's fork: the release job only runs in forks.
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

## Course website (GitHub Pages)

**https://meltingscales.github.io/MiloCyberCourse/**: the learner-facing pages (README, `guide/`, `courses/`), built from the same Markdown files. Read on the web, work on the PC.

* **mdBook**, because it reads GitHub's Markdown as it is (tables right after a paragraph, `<details>` inside lists), has search and dark mode, and is one program with no dependencies.
  Rejected: Material for MkDocs (its announced support ended in November 2026, and its parser would need many lessons reformatted).
* `scripts/build_site.py` never changes the repo's Markdown. `docs/` stays on GitHub only, since it's for maintainers.

- [x] Build script, sidebar from `curriculum.toml` (planned courses greyed out), search.
- [x] Glossary tooltips on hover, keyboard focus and tap. Links to exercise files say where the file is on the learner's PC.
- [x] Mermaid and SVG diagrams, each with a text version. `check_links.py` checks pictures too.
- [x] Links from the README, `courses/README.md`, Start here and Getting updates.
- [x] Pages turned on (source: GitHub Actions, not "deploy from a branch", which publishes GitHub's own plain version instead), live site checked, repo homepage link set (2026-12-27).
- [ ] Pilot: does Milo read on the website, on GitHub or in VS Code? Is it clear that exercises happen on the PC?
- [x] Diagrams for all of course0 and course1 (2026-12-27).
- [x] Diagrams and truth tables for all of trackA (2026-12-28).
- [x] Diagrams for all of trackF (2026-12-28).
- [x] Diagrams for all of trackB (2026-12-28).
- [x] Diagrams for all of trackC (2026-12-28).
- [x] Diagrams for the parked courses as they moved into course5 and course9 (2026-12-28). The goal is one per main idea, not only one per lesson.

## Certification mapping *(addendum patch 01)*

Objectives are a layer of metadata on top of the lessons. Lessons don't turn into a test-prep manual, and "not mapped" is a fine answer.

| Certification | Role | Courses | Gaps visible already |
|---------------|------|---------|----------------------|
| CompTIA Network+ | priority | 2, plus 1 and labs | course2 gives a taste of masks, DHCP, NAT and segmentation; calculating subnets, routing protocols, switching (VLANs) and wireless aren't covered |
| CompTIA Security+ | priority | 3, 7, 8 | governance, risk and architecture need more than course3's current list |
| ISC2 CC | optional milestone | 2, 3, 7 | access management, cloud basics |
| CompTIA A+ (both exams) | optional | 0, 1, 8 | hardware, peripherals and support procedures: no course covers them |
| CySA+ / PenTest+ | later, never required | tracks | not mapped until the core path is done |

- [x] (2026-12-28) **`certifications.toml`**: per exam, the name, code/version, source URL and date verified; per objective, its official id and a short label **in our own words** (the official outlines are copyrighted
      and this repo is public). Copy ids from the current official outline, never from memory, and check the version and retirement date again before Milo books an exam.
- [x] (2026-12-28; `scripts/cert_report.py` lists courses that still lack them in `PENDING`) **Markers** in `curriculum.toml`: an item lists objective ids with the kind of evidence (`introduction`, `practice`, `recall`, `assessment`), or is marked not mapped.
- [x] (2026-12-28) **`check_curriculum.py`** rejects unknown objective ids and items with neither markers nor "not mapped".
- [x] (2026-12-28) **Coverage report** (`scripts/cert_report.py`): every objective with its lessons and evidence: missing, outside study, planned, introduced, practiced, recalled or assessed. A 🚧 lesson never counts as coverage.
      Milo's *mastery*, from the state file, is a separate column: covered by the course doesn't mean known by Milo.
- [x] (2026-12-28) **Pick the subset** (decision 8: a taste, not full coverage). Take objectives a junior needs at work, that fit a beginner lesson and can be practiced offline. First proposal, to check against the official outlines:
      *Network+*: addressing and simple subnetting, ports and protocols, DNS and DHCP, what switches, routers and Wi-Fi do, troubleshooting step by step.
      *Security+*: CIA, threats and social engineering, authentication and access control, hashing and encryption, reading logs, incident response, basic risk.
- [x] (2026-12-28) Mark every objective outside the subset **outside study**, so the report shows a deliberate choice instead of a forgotten gap. The learner pages say plainly that this is a taste, not exam preparation.
- [x] (2026-12-28) **Readiness gate** before booking: fresh timed practice tests, performance-based tasks, review of weak domains, mentor sign-off. No leaked exam questions, ever.

## Phases

Ordered by Milo's priority list. Each phase ends with a pilot (below) before the next one starts. Don't build three phases ahead of the learner.

### Phase 0: groundwork *(priorities 1, 7)*
- [x] Extract the feedback to Markdown; write this roadmap; point CLAUDE.md at it.
- [x] Owner confirms open decisions 1–4 (numbering shift, parking scheme, GitHub Desktop route, course7 in parallel).
- [x] Owner decides open decision 5: lettered tracks (`trackA-*`, ...).
- [x] In **both** repos, in one commit each: park old course0, course1 and course4 as `course9NN-*`, and move old course2, course3 and course6 to `trackA/B/C-*` (rules above); solutions CI green.
      Each moved course's README now opens with a "Parked" or "Later track" banner. (`trackC-dataStructures` got its README on 2026-12-28.)
- [x] Rewrite the README "courses" section: the new path (✅/🚧), then "Parked: being reorganised", then "Later tracks". Remove the "Stuck? Skip it / any order" paragraph, and the course5-TBD AI TODO (this roadmap replaces it).
      The DjangoGirls / bWAPP ideas are now `trackD-webSecurity`, and cryptopals / TLS are `trackE-crypto` (both written since, 2026-12-28).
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

### Phase 1b: retrofit courses 0 and 1 *(addendum patches 00, 02, 03, 05)*
Courses 0 and 1 are the pilot for the addendum. Finish and try this with Milo before writing Phase 2 lessons in the new format. (course2 was written first anyway, so that the path doesn't stop after course1: see the decision log.)

**Lesson template** (extend `docs/LESSON-TEMPLATE.md`; most of the addendum's ten components are already in it):
- [x] Add **Why it matters** (one concrete security or everyday example) to the template (2026-12-27; course2 has it).
- [x] Add a **readiness check** (2026-12-28; course0 from 0d, course1, 2, 3 and 7 have it) under "Before you start": one or two quick
      questions, with a link to the lesson to reread if they don't go well.
- [x] Add **Picture** (2026-12-27; in every lesson of course0, 1, 2 and trackG): a labeled diagram, annotated screenshot or side-by-side comparison where it helps. Every picture has a text version, the
      lesson still works when images don't load, and simulated output is labeled as simulated. Use Mermaid for flows and SVG where the layout matters (owner decision);
      check that they show up in the VS Code preview Milo uses as well as on GitHub and the website. First two: 0a (Mermaid) and 1c (SVG).
- [x] (2026-12-28) Demo and guided practice state where to start, what each step is for, what success looks like, and how to reset.
- [x] (in the template, 2026-12-28) "Your turn" is similar to the guided task but not identical, with less help.
- [x] Add **Explain it back** to the template (2026-12-27; course2 has it): one teach-back or prediction prompt with a model answer to compare with. It isn't graded; the mentor can ask for it at a checkpoint.
- [x] Every lesson ends with the feedback command: the grader suggests it when a lesson first passes, so the lesson pages don't need it (2026-12-27).
- [x] Bring 0d–0f and 1a–1g up to the new template (2026-12-28).
- [ ] The same for 0a–0c, once Milo has piloted them. Released `answers.txt` files stay as they are, so Milo's answers survive the sync.

**Help** (patch 03):
- [x] **Hints in layers** (2026-12-28, `grader/hints.py`, for every lesson with questions): `py check.py 0b --hint` shows the next layer each time: a nudge, then the tool or lesson to look at, then a partial example, then the
      worked solution, which needs a clear confirmation. The current `#hint` line becomes the first layer. Hint use is recorded without scolding, and counts as "assisted".
- [x] (2026-12-28) Glossary entries get an acronym expansion, a short example, related terms and the lesson that teaches them. Glossary links are the Markdown
      source of the website's tooltips, so the first paragraph has to make sense on its own.
- [x] (2026-12-28, the WHAT NOW block) Failure messages link to the lesson's "Common errors" (left over from the failure categories above) and say how to retry or reset.
- [ ] Try it: a learner recovers from one setup, one concept and one syntax error using only the course's own guidance. (Simulated on 2026-12-28, and the messages lead to the fix. Still to do with Milo.)

**Feedback** (patch 05):
- [x] `py feedback.py 0b` (2026-12-27): the addendum's six questions, about a minute, every one skippable, separate from the grade, no account. Saves the lesson id,
      course version (commit) and date to the state file. Reminds Milo not to paste secrets, client data or personal details.
- [x] `py feedback.py --export` (2026-12-27) prints it as text to send to Henry. Henry or an agent moves actionable blockers to the pilot log. This repo is public, so raw feedback isn't committed.
- [x] The pilot log has the kinds the addendum adds (**missing visual**, **needs practice**) and a **Retested** column: Milo tries the fixed lesson, or an equivalent task, without help.

**Review** (patch 02): build `py review.py`; see [spaced recall](#continuous-spaced-recall-addendum-patch-02).

- [ ] **Pilot Phase 1b with Milo**, together with the open course0 and course1 pilot above.

### Phase 2: editor and Python from zero *(priority 4)*
- [x] (2026-12-28) `course4-devEnvironment`: the feedback's Course 3 list. Turn `guide/EDITOR.md` into proper lessons here. Debugger (old 1d) goes at the end.
- [x] (2026-12-28) `course5-pythonFromZero`: one lesson per topic in the feedback's Course 4 list (about 20). Lessons are small; most have only predict + guided + exercise.
      Old items become **milestones**, each placed after the lessons it needs:
      1a → part of `print()`/numbers; 1b → split across numbers, strings, booleans, lists, dicts, tuples/sets, exceptions;
      1c → after input; 1e (addition) → after converting strings to numbers; 1d (debugger) → after functions;
      1f (slots) → after exceptions + breaking a problem into functions; 1g/1h (tkinter) → optional milestones at the end.
      Grader-side, the milestone tests can stay as they are; only paths and IDs change.
- [x] (2026-12-28) Every course5 skeleton reviewed: does it use anything not yet taught? (type hints, `os.environ`, `random`, sets, ... in 1f must each be taught first or removed from the skeleton.)
- [ ] **Mentor checkpoint:** after the first programming module.

### Phase 3: networks, security foundations, practical security *(priority 6)*
- [x] `course2-networks` (2026-12-27): 2a–2k, the feedback's whole Course 1 list, a taste of Network+ (masks, DHCP, NAT, segmentation), a diagnosis project and an assessment.
- [x] `course3-securityFoundations` (2026-12-28): 3a–3n, the feedback's whole Course 2 list, a review-and-incident project and an assessment. Mainly concepts, so mostly
      README + quizzes, plus deterministic offline hands-on tasks: label encode / hash / encrypt examples, sort controls and risks, read a short log,
      put the steps of an incident in order. It builds on course2: segmentation (2c), certificates (2g), firewalls (2h). Ends with an assessment (versions A and B).
- [x] `course7-practicalSecurity` (2026-12-28): 7a–7l, a security desk where each lesson is a ticket, a whole case as the project (7k) and an assessment in two versions. Planned as: the feedback's Course 6 list, with no or very little code (it can run before or alongside course5).
      Light versions of 4d (read a login log by eye, find the repeated failures), 4e (compare passwords), 4l (phishing indicators),
      plus `Get-FileHash`/`sha256sum`, browser certificate inspection, and an incident timeline. Same safe synthetic data rules as course4.
- [ ] **Mentor checkpoints:** after networking and after the first practical security project.

### Phase 4: Git *(priority 5)*
- [x] `course6-git` (2026-12-28): 6a–6m, the feedback's whole Course 5 list, GUI first, then CLI, SSH near the end, plus secrets in a history (6j) and an investigation as the project (6l).
      `course900-git` is gone: `whoami.txt` is in 6i, the SSH key check in 6k, and its quiz questions are in 6c–6m.
- [x] (6i, 2026-12-28) `guide/GETTING-UPDATES.md` becomes a course6 lesson (its CLI part especially); the guide keeps the GitHub Desktop version.
- [x] **Mentor checkpoint:** after Git (at the end of course6; the learner brings the report from 6l).

### Phase 5: Linux and data automation
- [x] `course8-linux` (2026-12-28): 8a–8o, the feedback's whole Course 7 list, plus a break-in as the project (8n). The WSL setup is lesson 8a, and trackB-C's README links to it.
- [x] (2026-12-28) `course9-dataAutomation`: move `course904-pythonExcel` items in (they're already at the right level for after course5),
      add the lesson template to each, and fill the gaps the feedback lists (incident timelines, reports). Delete the parked folder.

### Phase 6: later tracks *(priority 7, finished)*
- [x] `trackA` (2026-12-28): a page for each lesson A2a–A2l with diagrams, a demo and a quiz, and the assessment A2m. Circuits and programs didn't change.
- [x] `trackB` (2026-12-28): a page for each lesson with diagrams, a demo and a quiz; two new lessons that lead from Python to C (B1a, B1b), and the assessment B3g. The older exercises didn't change.
- [x] `trackC` (2026-12-28): a page for each lesson with diagrams, a demo and a quiz; three new lessons (C1a classes, C1b Big-O, C1c recursion) and the assessment C6i. The older exercises didn't change.
- [x] (2026-12-28) Turn the remaining future-course ideas (`courses/README.md`, "ideas for future tracks") into track stubs (🚧) in `curriculum.toml`. trackD and trackE are already there.

### Phase 6b: trackG SQL
*(Owner request 2026-12-27.)* SQL with **SQLite**, because Python 3.12 brings it along: `py -m sqlite3 shop.db` opens a database, so there's nothing to install and no server.
It opens after course1. Each lesson has a small practice database, and the learner writes `.sql` files. The grader runs the learner's and the reference query on the shipped
database *and* on variants with other data, and compares the rows (order only when the task asks for one).

```mermaid
flowchart LR
    G1["G1–G3<br>basics"] --> G4["G4–G5<br>joins"] --> G6["G6–G7<br>text and types"] --> P["G8–G11<br>projects"] --> A["G12<br>assessment"]
```

- [x] **Helper:** `py sql.py G1` runs a lesson's queries and prints the result as a table with column names and explains common errors. (Python's own SQLite prompt shows bare rows without names.)
- [x] **Basics:** G1 tables, rows, `SELECT`, `LIMIT` (F4's spreadsheet again); G2 `WHERE` and `ORDER BY`, `NULL`; G3 `COUNT`, `SUM`, `AVG`, `GROUP BY`, `HAVING` (F5's `Group-Object` again).
- [x] **Joins:** G4 keys and `INNER JOIN`; G5 `LEFT JOIN`, and finding rows with no match. Draw both with matching rows, not only circles.
- [x] **Text and types:** G6 `||`, `UPPER`, `TRIM`, `SUBSTR`, `REPLACE`, `LIKE`; G7 `CAST`, why `'10' < '9'`, integer division, `ROUND`, and time between two dates with `julianday`.
- [x] **Projects**, each with several tables, slightly messy data, and a short written summary:
  - [x] G8 **Auto shop:** average wait from drop-off to pick-up, the slowest kinds of job, profit per job (labor and parts against price), the busiest mechanic, unpaid invoices.
  - [x] G9 **Fishery yields:** a yield table by species and season, catch per hour at sea, share of quota used, boats that didn't report, weights typed as text (`"1,250 kg"`).
  - [x] G10 **Login audit** (new pick): accounts with the most failed logins, a success right after many failures, logins by people who have left (a join with the staff list). F6 again, in SQL.
  - [x] G11 **Patch inventory** (new pick): computers missing a critical patch, days overdue, the riskiest department, devices nobody owns. F4 again, across tables.
- [x] G12 course assessment. SQL *injection* belongs to `trackD-webSecurity`, which can then assume this track.

### Phase 6c: trackE crypto
*(Owner idea 2026-12-28. The by-hand part is built: E1–E11.)* First by hand, then in Python. The by-hand part needs no programming, so it can open after course3 (3f teaches encoding, hashing and keys); the Python part after course5.

- [x] E1–E6 **By hand, on paper or in a spreadsheet:** counting with remainders (a clock), Caesar and XOR; Diffie–Hellman with small numbers; **RSA with tiny primes**: choose p and q, work out n, φ(n) and the private key d,
      encrypt a number, decrypt it, then break a classmate's key by factoring n, which shows why real primes are huge.
- [x] E7–E10 **DES rounds by hand:** one or two Feistel rounds of *simplified* DES (8-bit blocks, 10-bit key), checked step by step by the grader; then why DES itself is dead (56-bit keys), and what AES does differently.
- [x] (2026-12-28) **In Python:** [cryptopals](https://cryptopals.com/) set 1, then set 2: each lesson teaches the idea first and links to the challenge instead of copying its text. Our own test data for the grader.
- [x] The track page, E6 and E9 say it plainly: made by hand is for learning, never for real secrets.
- [x] E11: an assessment in two versions (15 calculations, 15 questions). For more practice, `py by_hand.py practice <topic>` asks a new question each time.
- [x] Real attacks scaled down, inspired by the owner's [WhyIsMyCipherVulnerableBro.rs](https://github.com/meltingscales/WhyIsMyCipherVulnerableBro.rs): letter frequencies (E2), Logjam (E4), FREAK (E6), SWEET32 (E10). In the Python part, learners could run that program next to their own code.

### Phase 7: skill tree and motivation *(addendum patch 04)*
All of it lives in the **CLI** (owner decision 2026-12-27), as part of the progress map: an XP bar, the level, today's quest and new badges after `py check.py`, and the same on the "My answers" HTML page (owner request 2026-12-27).
- [x] **TOML** (2026-12-27): XP comes from an item's `minutes` by default, with an optional `xp` in `curriculum.toml` to override it. Quests and badges go in a new `achievements.toml`: id, title, description, and a
      condition made of item ids, courses or review counts (e.g. "first script" = `F1` passed). `check_curriculum.py` rejects unknown ids. Nothing earned is stored in the TOML; it's calculated.
- [x] The bar uses only plain characters, so it works in Windows PowerShell 5.1 and in the CI log.
- [x] **Skill tree** (2026-12-27) drawn from `curriculum.toml`'s `requires`, with optional tracks as branches: done, open, locked (and what unlocks it) or being written. The grader also shows the next lesson and reviews due.
- [x] (2026-12-28) Skill level per concept (Phase 8's table) in the tree, once there is evidence beyond passed lessons and reviews.
- [x] **XP and levels** (Beginner, Apprentice, Practitioner) for first success and delayed recall (2026-12-27); cumulative assessments join as lessons of their own. Each piece of evidence counts once, so repeating it earns nothing.
- [x] **Badges and the daily recall quest** (2026-12-27). Add a badge with each new course.
- [x] Badges for network diagnosis (2j) and a simulated investigation (G10) (2026-12-27).
- [x] (2026-12-28) A weekly mixed lab (`py review.py --mixed`), optional side quests (`[[quest]]` in `achievements.toml`), and an end-of-course "boss battle", which *is* that course's assessment.
- [x] No streak loss, no penalty for a break, no speed rewards. Badges are kept for good and shown separately from *current* mastery.

### Phase 8: assessment, capstones and role readiness *(addendum patch 06)*
Skill levels, used by the review, the skill tree and the coverage report:

| Level | Means | Evidence |
|-------|-------|----------|
| Recognition | picks out the concept, or finds it in a diagram | graded quiz |
| Recall | explains it unaided in ordinary words | `review.py` without hints; the mentor confirms at checkpoints |
| Application | does a relevant task independently | graded exercise passed without hints |
| Transfer | uses it on a new problem, explains the choice, troubleshoots | cumulative lab or capstone, with mentor sign-off |

- [x] **Quiz at the end of every lesson** (owner request 2026-12-27, done 2026-12-28 for every lesson so far; new lessons bring their own): 3–5 questions on that lesson's ideas, `quiz.txt`, graded with `check_answers`. In course0 and course1 most lessons' `answers.txt`
      already is one (course2 and trackG have them everywhere); 1e's covers every main idea, and 1d and F1–F8 have a `quiz.txt`.
- [x] (2026-12-28) **Assessment at the end of every course** (owner request 2026-12-27), its own item in `curriculum.toml`, written with the course: 15–25 questions covering every lesson plus a few from earlier courses,
      and an independent hands-on task. Two or more versions, so a retake has fresh questions. The result names the lessons to reread, not only a score. The mentor talk about blockers comes after it.
      Done for course0 (0g), course1 (1h), course2 (2k), course3 (3n), course6 (6m), course7 (7l), course8 (8o), trackE (E11), trackA (A2m), trackB (B3g), trackC (C6i), trackF (F9), trackL (L17) and trackG (G12), with shared helpers (`either`, `check_assessment`). Still to do: each new course. This is also Phase 7's "boss battle".
- [x] (2026-12-28) **Mentor sign-offs** recorded in the state file against a short written rubric: reasoning, accuracy, safety, communication.
- [x] (2026-12-28, `guide/PORTFOLIO.md`) **Portfolio** (the network diagnosis report is in 2j, a one-page security review in 3m, and a log investigation with an incident timeline in 7k; the rest is open): network diagnosis report, synthetic log investigation, incident timeline, Python or PowerShell security report, and lab vulnerability remediation summary. Each belongs to the course that teaches it (course2, 7, 7, 9/trackF, 8).
- [x] (2026-12-28) **Capstone:** a fictional or authorized environment with incomplete information and a written scope. No testing of third-party systems.
- [ ] **Role map:** likely junior duties at Drakonix Systems (security operations, automation, vulnerabilities, risk/compliance) matched to lessons and evidence. On hold (decision 7). Production work stays authorized and supervised.

### Continuous: spaced recall *(addendum patch 02)*
Done 2026-12-19: "Remember?" in every lesson (spaced by lesson distance), `recalls` checked, [concept map](CONCEPT-MAP.md), "Connects to".
The rest was on hold until Milo's feedback on "Remember?". The addendum is that feedback: keep "Remember?", and build the calendar-based review too.
It's Milo's **highest-priority learning feature**, so it is part of Phase 1b.
- [x] `py review.py` (2026-12-27): up to 7 due questions a day (`--more` for another round), from passed lessons, weighted by how overdue they are, earlier misses and how many later lessons depend on them.
      Milo answers first, then sees the answer and marks it correct, partial or incorrect; using a hint makes it "assisted". Reuse the "Remember?" questions, with separate prompts only where needed.
- [x] **Schedule:** same day, then about 1, 3, 7, 14, 30, 60 and 90 days. Correct and unaided moves up a step, partial or assisted shortens the interval, incorrect restarts it and links to the lesson.
      The clock starts when the lesson first passes, recorded in the state file (this replaces the earlier idea of reading the date from git).
      After a break the queue is capped at the daily size; nothing resets.
- [x] **Data per question:** id (`0b#1`), last result ("assisted" = used the hint), last reviewed, next due, interval, misses. Backup and restore: `py review.py --backup FILE` / `--restore FILE`.
- [x] (2026-12-28) Concept ids (from the concept map) and skill level, when the skill tree needs them. A map from old lesson ids to new ones, at the first rename.
- [ ] **Harder over time** (partly done 2026-12-28: recall, then explain with an own example, then a quiz question of that lesson; still open: a diagram, a simulated problem, an unfamiliar one): later reviews ask for more (explain, then find it in a diagram, then interpret a simulated problem, then solve an unfamiliar one). Start with recall questions and add the harder kinds per concept.
- [x] Every `py check.py` says how many reviews are due; `py review.py --status` shows lessons to reread and how many questions were remembered a month on.
- [x] Tests (`tests/test_recall.py`, on Linux and Windows): the schedule, date boundaries, missed reviews, repeated failures, saving and loading, and that using a hint doesn't count as unaided.
- [x] (2026-12-28) A short graded review at each mentor checkpoint, mixing every earlier course: the same thing as Phase 8's "after each course" review.
- [x] (2026-12-28) "Remember?" for the parked courses (trackA, trackB and trackC have it), as each is rewritten to the lesson template (Phases 2, 5, 6).

### Continuous: pilot with Milo *(priority 9)*
- [ ] After each phase, Henry watches Milo do the new lessons **without filling in missing steps silently**.
- [ ] At each checkpoint, go over unresolved blockers *and* mastery results. Ask "explain it back to me" or "what do you expect to happen?", not "does that make sense?", and give the smallest useful hint.
- [ ] Every blocker goes in [`docs/revamp/PILOT-LOG.md`](revamp/PILOT-LOG.md) (template created 2026-12-19): date, lesson, what blocked, kind (concept / setup / wording / too big / grader), the fix, and the commit.
- [ ] Agents: before starting a phase, read the pilot log and fix the open blockers first.

## Definition of done (per lesson)

* Follows the lesson template; every term used is defined here or earlier.
* Introduces at most two new concepts, both taught in the README.
* `requires`, `minutes` and `core/optional` are set in `curriculum.toml`.
* Has "Why it matters", a readiness check, a picture or worked example (with a text version), layered hints, an "Explain it back" prompt and the feedback command *(from Phase 1b on)*.
* Has at least one diagram, ideally one per main idea, and ends with a quick quiz. Its course ends with an assessment.
* Has certification markers, or is marked "not mapped" *(once `certifications.toml` exists)*.
* Pilot blockers for the lesson are fixed and retested.
* The guided lab runs with plain `py guided.py` and prints ✓/✗ with hints.
* The graded test has an `item` marker and a beginner-readable assertion message; a `SYNTAX`/`SETUP` failure shows as such, not as a wrong answer.
* The solved version is in the solutions repo at the same path; solutions CI (strict) is green.
* `courses/README.md`, the course's README and `curriculum.toml` agree; `scripts/check_curriculum.py` and `scripts/check_links.py` pass.

## Open decisions (none block current work)

1. ~~Shift the numbering by +1 (feedback "Course −1" = repo `course0`)?~~ **Yes** (2026-12-17).
2. ~~Park the old courses as `course9NN` with `p`-prefixed item IDs?~~ **Yes** (2026-12-17).
3. ~~Onboarding: GitHub Desktop with the mentor on setup day, local grading until course6?~~ **Yes, GitHub Desktop** (2026-12-17).
4. ~~Allow `course7-practicalSecurity` straight after course3, as an optional parallel path (its core lessons need no Python)?~~ **Yes** (2026-12-17).
   `curriculum.toml` gives course7's core lessons `requires` only up to course3, and the progress map offers it alongside course4–6.
5. ~~Final track names and numbers?~~ **Lettered tracks, `trackA-architecture`, `trackB-C`, `trackC-dataStructures`, ...** (2026-12-17).
   Rejected: `course10+` (`-k course1` matches it, sorts between course1 and course2, suggests an order), named tracks
   without letters (awkward IDs), and keeping `course9NN` for good (mixes "parked" with "finished track").
   The three kept-whole courses go straight to their tracks in Phase 0, so Milo syncs one rename instead of two.

6. ~~Web pages for the lessons?~~ **Yes, a static site on GitHub Pages, for reading only** (2026-12-27). Everything dynamic (exercises, grader, `review.py`, feedback) stays in the CLI,
   because using real tools is the skill being taught. Rejected: a web app with in-browser labs and accounts (a second grader, and hosting to look after). See [Course website](#course-website-github-pages).
7. **Role map:** which junior duties at Drakonix Systems should Phase 8 aim at? **On hold** (owner, 2026-12-27): the course stays separate from Drakonix's needs for now. Nothing is planned around CSSLP or OSCP yet. Ask again before starting the role map.
8. ~~How far should the course go to cover Network+ and Security+ itself?~~ **A moderate subset, as a taste of each** (2026-12-27). The owner hasn't taken either exam, so the official outline
   decides what exists and the coverage report shows what we skipped. Finishing the course is **not** exam preparation on its own; anyone booking an exam also needs a full outside study course.

## Decision log

| Date       | Decision | By |
|------------|----------|----|
| 2026-12-30 | trackB: three optional lessons fill the gaps B3e assumed. B3h (hex, and the four bytes of an int in little-endian) prepares B3e's payload; B3i (the call stack, frames and the saved return address) explains why an overflow is serious; B3j (stack canary, ASLR, NX/DEP, PIE, RELRO) explains the protections B3e disables. Defensive and conceptual, no working control-flow-hijack exploit. All added_after B3g, so no badge or assessment moves. | Agent |
| 2026-12-30 | course9: added 9p "Patterns and times" (requires 9b, added_after 9o) so the learner meets a given regex and datetime on friendly data (a library door log) before 9c; 9c now points back to it and spends its new concepts on Counter, thresholds and per-minute brute force. | Agent |
| 2026-12-30 | An honest look at L16 showed gaps: gravity, the cells that a body touches, `raise`, a dictionary as a world, mixing between posts, and slots with limits came up there for the first time. Five small games now teach them before: L18 (Jump), L19 (Backpack) and L20 (A saved game) after L7, L21 (Hills) and L22 (Digger) before L16. They're new lessons, so no released exercise changed. L17 doesn't need them. | Henry (the request), Claude (the lessons) |
| 2026-12-29 | Type hints on every function that learners see, from 5m on, where they're explained. This changes released skeletons once, only in their `def` lines, while nobody has reached Python yet. `tests/test_type_hints.py` and `scripts/check_types.py` keep it that way. | Henry |
| 2026-12-29 | L16 "MiloCraft": 28 small functions in seven graded milestones, and ungraded extras. The game starts from the first minute: a dull stand-in plays for each function that's missing or broken. One ray per pixel at 96 x 60, in pure Python. Own pictures, nothing from Minecraft. Needs only L6 and L15 (and so course5); other tracks are links. | Henry (the idea), Claude |
| 2026-12-29 | L17, the assessment: two games that no lesson shows, Bubbles (A) and Trails (B), and 18 questions. It needs neither L2 nor L16. | Claude |
| 2026-12-29 | trackL gets a project at the end, L16 "MiloCraft": a small world of blocks in first person, in the learner's own functions. The assessment is L17. | Henry |
| 2026-12-29 | trackL-gamesAndGraphics (optional) opens after course5 only. The learner writes 3–6 small functions per lesson; window, keys and drawing are given, and everything runs with `py play.py`. L1–L7 are games (L2, minimax, is the hardest, and nothing requires it). L8–L15 are graphics in pure Python: 160 x 100 pixels, no packages; the two halves don't need each other. | Henry (the idea), Claude |
| 2026-12-29 | trackA serves its own unchanged copy of the LC-3 Assembly Lab Manual (Georgiou and Strader, CSU San Bernardino), with the authors' names and a link to the original, in case that goes offline. The PDF names no license: take the copy down if the authors ask. | Henry |
| 2026-12-29 | Every lesson gets a section "More examples" (owner request): 2–4 worked cases between the demo and the exercise, optional for the learner, with real output (`tests/test_more_examples.py`). 0a–0c get theirs after the pilot, with their other changes. | Henry |
| 2026-12-29 | ARTEX is a pentesting platform run by AI agents, and goes to the planned trackJ, as a case study for defenders. Learners don't install it: its author took the source code down after it was abused, and only copies from others and a commercial version are left (MITRE ATT&CK, S9069). | Henry (what it is), Claude (how to use it) |
| 2026-12-28 | trackD-webSecurity is a full track, D1–D11. It opens after course5: nothing in it needs data work or Git. D5 also needs G2; D6–D9 don't need D5. Standard library only, and the only targets are practice apps on 127.0.0.1. Django Girls, bWAPP, Juice Shop and PortSwigger's academy are optional links at the end. | Agent |
| 2026-12-28 | `course9` built (9a–9o). The old exercises and data are unchanged, and course904 is gone. Long pages are split into sittings, and an ungraded `guided.py` warms up for ideas that course5 doesn't teach. Regex patterns are always given. 9n is a portfolio project: the grader checks the report's headings and numbers, and the words are the learner's own. | Agent |
| 2026-12-28 | `course10-capstone` (10a–10e): two made-up cases, A (a clinic) and B (a shop, smaller) for a retake. The grader checks counts, tables and the form of the report; the mentor judges the report and the talk (`docs/CAPSTONE-MARKING.md`). `--item=course1` never matches course10 (tested). | Agent |
| 2026-12-28 | The remaining ideas are planned tracks: H containers and VMs, I Android, J weaknesses in code, K local AI, L graphics. A planned track without lessons isn't in the skill tree or the website's sidebar. | Agent |
| 2026-12-28 | trackE's Python part (E12–E21): a small readable AES comes with the track, checked against NIST's examples, because the standard library has none. E20 ships practice certificates with their private key, public on purpose. | Agent |
| 2026-12-28 | Three lessons added to finished courses: 2l (Wi-Fi), 2m (cutting a network), 3o (who attacks). `added_after` in `curriculum.toml`: who already passed the assessment keeps the course and its badge, and just gets the new lesson offered. | Agent |
| 2026-12-28 | Exam objectives mapped for Network+ N10-009, Security+ SY0-801 and ISC2 CC. CompTIA A+ isn't mapped: mostly hardware and support. Henry confirmed the subset on 2026-12-29. | Agent, Henry |
| 2026-12-28 | A lesson passed under an old id counts as "done before": XP, reviews and hints move to the new id (`was`), but the lesson stays open, because it has new parts. | Agent |
| 2026-12-28 | The level of an idea is calculated, never stored; Transfer needs a mentor sign-off. Mixed labs, side quests and sign-offs give no XP. Sign-offs are an honor system in the local state file. | Agent |
| 2026-12-28 | `course4-devEnvironment` (4a–4i): the learner reads, changes, runs and repairs programs, and writes none. The debugger starts with straight-line programs (4h); loops and functions follow in 5t. | Agent |
| 2026-12-28 | `course5-pythonFromZero` (5a–5x): one idea per lesson, with a demo, predictions (the first questions of `quiz.txt`), a `guided.py` that checks itself, and an exercise. The old course901 projects are milestones in it, and course901 is gone. | Agent |
| 2026-12-28 | trackC is a full track: C6a–C6h keep ids, folders and code. New: C1a (classes), C1b (Big-O), C1c (recursion), and the assessment C6i. Snake comes right after the deque as a reward, and recursion right before the trees. | Agent |
| 2026-12-28 | Finish the whole roadmap now, with several agents at once. course4 and course5 no longer wait for the pilot, so expect fixes after it. | Henry |
| 2026-12-28 | trackB follows the lesson template, with an assessment (B3g). It assumed C, and Milo comes from Python, so it now starts with two new lessons, B1a and B1b. Their number sorts before the B3 lessons, whose ids stay. B3c has a quiz, so it isn't free any more and gives XP. | Agent |
| 2026-12-28 | trackA follows the lesson template, with an assessment (A2m). The gates (A2a–A2e) and the programs (A2f–A2l) stay independent, so a learner can start with either. A2k and A2l now also require A2i, because they need a loop. | Agent |
| 2026-12-28 | F1–F8 follow the whole lesson template now: diagrams, a quick quiz, "Ready?", "Why it matters" and "Explain it back". course4 and course5 wait for the pilot of course0 and course1. | Agent |
| 2026-12-28 | trackF has its assessment (F9): three scripts written from an empty file, because the lessons only had gaps to fill, and 18 questions. Version A and B, like G12. | Henry |
| 2026-12-28 | `course8-linux` built (8a–8o). Exercises happen in the learner's own Ubuntu (WSL). `linux_lab.py` makes them, checks results and gives a code, like course6's `git_lab.py`. Lessons about users, packages, services, cron and SSH change that real Ubuntu; hardening, the break-in and the assessment use a copy of a server's disk. CI solves all of them, on a real Ubuntu. | Henry |
| 2026-12-28 | `course6-git` built (6a–6m), before course4 and course5, on the owner's request. It needs no Python, so it opens after course3, like course7. Learners practise in small repositories that `git_lab.py` makes next to the course folder; it checks them and gives a code for `answers.txt`, because the grader on GitHub can't see those folders. The parked `course900-git` is deleted, and its content moved into the lessons. | Henry |
| 2026-12-28 | Phase 1b built. Hints in layers are made from the existing `#hint` lines, lesson pages and reference answers, so no lesson needs extra text. An assessment stops after layer 2, because version B is its help. Hint use costs no XP. course0 and course1 now end with an assessment (0g, 1h). 0a–0c wait for the pilot. | Henry |
| 2026-12-28 | `course7-practicalSecurity` built (7a–7l), before the rest of Phase 1b, on the owner's request. No code: the learner uses a browser, a spreadsheet, the terminal and a small offline tool (`desk.py`). course3 gave the ideas, and course7 gives larger, noisier data to use them on. | Henry |
| 2026-12-28 | trackE's by-hand part built (E1–E11). Answers are plain text, checked step by step; `by_hand.py` shows every step of a calculation, so learners can find their own mistake. The track counts as ready now; the Python part will be added as later items that require course5. | Claude, for Henry |
| 2026-12-28 | trackE gets a by-hand part (RSA with tiny primes, simplified DES rounds) before cryptopals. It can open after course3; the Python part after course5. | Henry |
| 2026-12-28 | `course3-securityFoundations` built (3a–3n) while Milo pilots 0a–0c. Mostly reading, deciding and explaining; the hands-on parts are a risk register in a spreadsheet, a small encoding/hashing/encryption lab, and made-up logs and messages. | Claude, for Henry |
| 2026-12-27 | Decision 7 on hold: the course stays separate from Drakonix Systems' needs for now. Nothing is planned around CSSLP or OSCP yet. | Henry |
| 2026-12-27 | Milo is asked to pilot 0a–0c. `py feedback.py` built for it, and mentioned in the learner's first steps. | Henry |
| 2026-12-27 | `course2-networks` built (2a–2k), before the rest of Phase 1b, because the core path stopped after course1. Hands-on work uses the learner's own commands plus a local practice server (127.0.0.1 only); questions use saved, made-up output. It follows the new template parts (Why it matters, Explain it back) and ends with an assessment in two versions. | Claude, for Henry |
| 2026-12-27 | trackG finished: projects G9–G11 (each adds one new idea: `WITH`, a self-join, `CROSS JOIN`) and the first course assessment, G12. An assessment has a version A and B; each part passes when either is right, and a wrong part names the lessons to reread. Reuse this pattern for course0 and course1. | Claude, for Henry |
| 2026-12-27 | trackG's first part built (G1–G8). Learners run queries with `py sql.py G1`; each query gets a fresh in-memory copy of made-up data, so nothing to install or break. The grader also runs them on other data. | Claude, for Henry |
| 2026-12-27 | CI grades in 4 processes at once (pytest-xdist). Learners' own runs stay as they are: nothing extra to install. | Henry |
| 2026-12-27 | The learner's answered questions are published as an HTML page in a release of their fork, after every push. | Henry |
| 2026-12-27 | New `trackG-sql` planned (SQLite, opens after course1), with four projects: auto shop, fishery yields, login audit, patch inventory. A quiz ends every lesson and an assessment ends every course. Diagrams wherever possible. | Henry |
| 2026-12-27 | `py review.py` built: calendar-based spaced review from the "Remember?" questions. | Henry |
| 2026-12-27 | Decision 8: a moderate subset of Network+ and Security+, as a taste; the rest is marked outside study. | Henry |
| 2026-12-27 | XP bars, quests and achievements live in the CLI, defined in TOML. | Henry |
| 2026-12-27 | Decision 6: lessons published as a static website on GitHub Pages, reading only; everything dynamic stays in the CLI. Built with mdBook. Diagrams are Mermaid or SVG. | Henry |
| 2026-12-27 | Development Addendum 02 merged into this roadmap: Phase 1b (retrofit courses 0 and 1), certification mapping, Phases 7 and 8. Calendar-based review is off hold. Open decisions 6–8 added. | Henry |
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
