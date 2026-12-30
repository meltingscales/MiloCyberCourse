# MiloCyberCourse: notes for AI agents

`AGENTS.md` is a symlink to this file. Edit `CLAUDE.md` only.

## What this is
A hands-on, auto-graded course (bachelor's → master's level cyber knowledge) for a learner who forks this repo.
Two repos work as a pair:

* `~/Git/MiloCyberCourse` (this repo, public): skeletons with `FILLMEIN` markers, READMEs, and the grader (`grader/`).
* `~/Git/MiloCyberCourse-solutions` (public): the SAME `courses/...` paths, fully solved, with no `FILLMEIN` anywhere.

Both repos keep `AGENTS.md` symlinked to `CLAUDE.md`. Ideas for new items can come from github.com/meltingscales and
drakonix.systems/pages/resumes (the owner's projects and resume).

Design principles: every item is hands-on (write, run, read the results), auto-graded locally and in GitHub Actions, and
graded on results rather than implementation (file, function and class names still have to match). Skeletons have light
hints and `FILLMEIN`. The learner is encouraged to use the `git` CLI eventually, but GitHub Desktop comes first (roadmap decision 3).

## Learner-facing docs (write for the learner profile)
* `README.md` is a short front door with a "Map of everything". Keep it short; put detail in the pages it links to.
* `guide/*.md`: the getting-started pages, in reading order (START-HERE → SETUP → EDITOR → CHECKING-YOUR-WORK →
  WHEN-YOU-ARE-STUCK → GETTING-UPDATES). Each page starts with a breadcrumb and ends with ← previous / next → links. Keep the chain intact.
* **Website:** https://meltingscales.github.io/MiloCyberCourse/ (GitHub Pages) shows README, `guide/` and `courses/`, built from the same Markdown
  by `scripts/build_site.py` (mdBook; settings, CSS and JS in `site/`; published by `.github/workflows/pages.yml` on push to main). It's for reading only:
  everything dynamic (exercises, grader, review, feedback) stays in the CLI. The sidebar comes from `curriculum.toml`; a new guide page
  also goes in `GUIDE` in the script. Preview: `python3 scripts/build_site.py --open`. Pages must read well on GitHub, in VS Code *and* there.
* `courses/README.md`: the full course and item list (✅ ready / 🚧 planned). Each course README starts with a breadcrumb.
* `courses/course0-computerFoundations/GLOSSARY.md`: plain-language definitions, one `###` heading per term so pages can
  link to `GLOSSARY.md#term`: a definition that makes sense on its own (the tooltip), then a line with an example, *See also* words and the lesson. Link a jargon word to it the first time a page uses it, and add every new lesson's "New words".
* Write for the roadmap's learner profile: everyday computer user, no programming/terminal/Git background. Windows-first commands (`py check.py 0a`).

## Spaced recall and linking concepts (every lesson, every course)
Ideas stick when they come back at growing intervals, in new situations. So:
* **Every lesson** (except the first on a path) opens with a **"## Remember?"** section: 2–3 questions with the answer in a
  `<details>` block, drawn from the previous lesson or two, one lesson 3–6 back, and one from an earlier course. Ask for the idea
  in a sentence, not trivia. List those lesson ids in the item's `recalls` in `curriculum.toml`.
  `scripts/check_curriculum.py` fails when an item with `minutes` has no `recalls`, when a recalled id doesn't come earlier
  (through `requires`), or when the lesson's README lacks the section.
* **`docs/CONCEPT-MAP.md`** lists the big ideas, where each is first taught and where it comes back, across all courses
  (core, parked, tracks, and planned ones). Read it before writing a lesson; add the lesson to the rows it touches.
* When a lesson *uses* an earlier idea in a new way, say so in "The idea" ("this is 0b again: ..."): it's the strongest recall.
* Every course README ends with **"## Connects to"**: where its ideas come back elsewhere. Keep it in step with the concept map.
* When you change or add a course, go over the concept map and the other courses' "Connects to" for new links both ways.

## Curriculum revamp in progress (read first)
The course is being rebuilt into a beginner path, based on the learner's feedback (`docs/Milo_Cyber_Course_Curriculum_Feedback.md`, extracted from the `.docx`).
**Before adding or changing course material, read `docs/REVAMP-ROADMAP-2026.md`.** It defines the new course numbering, the
learner profile and phases, and it overrides older plans. The lesson template is `docs/LESSON-TEMPLATE.md`; the default path,
prerequisites and mentor checkpoints are in `curriculum.toml`. The solutions CI runs `scripts/check_curriculum.py` (toml vs grader markers)
and `scripts/check_links.py` (every relative Markdown link and anchor); run both before pushing.
It also allows a one-time exception to the "don't rename skeletons" rule below, for parking current courses as `course9NN-*` and moving the advanced ones to lettered tracks (`trackA-*`, ...).
Tick its checkboxes and add to its decision log as work lands.

## Grader
* pytest. `pytest.ini` puts `grader/` on the path. `grader/helpers.py` resolves the learner root (`MILO_ROOT`, default this repo)
  and the solutions root (`MILO_SOLUTIONS`, else `./.solutions`, else `../MiloCyberCourse-solutions`).
* Tests compare the learner's results with the reference solution's results on the same inputs
  (results over implementation). Use `both(rel)`, `run_py`, `compile_c`, `run_bin`, `check_quiz`.
* trackF-powershell grades `.ps1` scripts with `run_ps` (helpers.py: Windows PowerShell 5.1 on Windows, `pwsh` elsewhere, as CI
  does) and `ps_error` (the first error, with its line). Each test runs the learner's and the reference script in separate temp
  folders on the same practice files, from `grader/trackf_data.py` (seed 0 = the shipped files, which the solutions repo's
  `tools/gen_trackF.py` writes into both repos; other seeds = variants), and compares stdout and files. Any stderr fails.
  The questions of F1–F8 (`quiz.txt`) and of the assessment F9 are in `tools/gen_trackF.py`. F9's tasks are the comments of the scripts, and its practice files are `F9_FILES` in `trackf_data.py`.
  Scripts must work in both PowerShell 5.1 and 7: `Export-Csv -NoTypeInformation`, explicit sorting, ASCII data.
* trackG-sql: learners run queries with `sql.py` (repo root); it and the grader share `grader/sqlrun.py` (runs one query on a fresh in-memory SQLite copy, explains errors).
  The databases come from `grader/trackg_data.py` (seed 0 = the shipped `*.db.sql`: run that file after changing it; other seeds = variants, each checked so that the usual
  mistake gives a different answer). Rows are compared without order unless the test says `ordered=True`; then the task must state every tie-break. The query files
  and quizzes are generated into both repos by the solutions repo's `tools/gen_trackG.py`: edit tasks and questions there.
* Course assessments (G12 is the model) have a version A and a version B. The marker's `files` are A and its `retake=[...]` is B, which stays optional and only shows up in
  reports once finished; `either()` and `check_assessment()` in `helpers.py` pass a part when one version is right (strict mode checks both). Quiz hints start with the lesson id (`G4: ...`), because
  the failure message turns them into "Worth rereading: G4".
* course2-networks: questions, made-up command output and the assessment come from the solutions repo's `tools/gen_course2.py`. Its `practice_server.py` (127.0.0.1:8080, for 2e and 2f) is
  tested in `tests/test_practice_server.py`; keep it bound to 127.0.0.1. Use documentation addresses (192.0.2.x, 198.51.100.x, 203.0.113.x) and example names only.
* course3-securityFoundations: questions, logs, messages, hashes and the assessment come from the solutions repo's `tools/gen_course3.py`, which imports the course's own `crypto_lab.py` (tested in `tests/test_crypto_lab.py`).
  The three `report-*.txt` files have no end-of-line character, so their hashes are the same on every computer: never edit them by hand.
* course6-git: the exercises happen in practice repositories that aren't in this repo. `git_lab.py` makes them in `git-practice/`, next to the course folder (`MILO_GIT_PRACTICE` overrides it), checks them, and gives a code for `answers.txt`.
  Names and dates are fixed, so commit ids are the same everywhere: a change to a lab changes ids in the answers, so rerun the solutions repo's `tools/gen_course6.py`, which reads them from the labs. `tests/test_git_lab.py` solves every lab with the
  commands from the lessons, on Linux and Windows. 6i's `whoami.txt` and 6k's `my_key.pub` are the learner's own; the solutions repo has the owner's.
* course7-practicalSecurity: questions, logs, mails, certificates and the assessment come from the solutions repo's `tools/gen_course7.py`, which counts the answers in the logs it makes. `desk.py` (offline: it never opens a link) and
  the practice files are tested in `tests/test_desk.py`. The files in `7e_did_it_change/website/` are the exercise: their hashes must stay the same, so never edit them by hand. Lesson pictures use other examples than the exercise, so they don't give the answers away.
* course8-linux: the exercises happen in the learner's Ubuntu (WSL). `linux_lab.py` makes them in `~/linux-practice` (`MILO_LINUX_PRACTICE` overrides it), checks them, and gives a code for `answers.txt`. It never uses sudo. Its logs come from a fixed seed:
  after a change, rerun the solutions repo's `tools/gen_course8.py`, which counts the answers in them. `tests/test_linux_lab.py` solves every lab with the commands from the lessons. The labs that change the computer (8e, 8f, 8i, 8j, 8l) only run with
  `MILO_LINUX_ROOT_LABS=1`, in CI or a throwaway container, never on somebody's PC. In `answers.txt`, `|` separates accepted answers, so an accepted command can't have a pipe in it.
* trackE-crypto (by-hand part, E1–E11): questions, practice files and the assessment come from the solutions repo's `tools/gen_trackE.py`, which calculates every answer with the track's own workbench `by_hand.py`
  (tested in `tests/test_by_hand.py`, which also checks the numbers and pictures in the lessons). The Python part (cryptopals, TLS) will be later items that require course5.
* Before the learner knows Python (course0, course1), lessons use plain-text `answers.txt` files (`key: value` lines, questions as
  `#` comments) graded by `check_answers(rel)`. The reference may list alternatives as `a | b` and add `#hint key: text` lines, which
  the failure message shows. `read_text_any` reads UTF-16 too (Windows PowerShell 5's `>`). These files are generated into both repos
  by the solutions repo's `tools/gen_course01.py` (also the assessments 0g and 1h, their practice PC and offices); edit questions there, not by hand. Never put the literal word FILLMEIN in a
  comment of a file the grader checks: `has_fillmein` would report a finished-but-wrong lesson as TODO instead of FAIL.
* `grader/progress.py` prints the "YOUR PROGRESS" map after a full run (only when every curriculum.toml item was graded) and
  prefixes a FAIL with "tip: do X first" when its `requires` aren't done. It reads `curriculum.toml` next to the grader.
* `check.py` (repo root) is how learners run the grader: `py check.py 0a` = `pytest --item=0a` (exact item ID, or a course
  like `course0`/`trackA`; write `--item=` with `=`, since with a space pytest takes the value for a path before conftest loads).
  Lesson docs say `py check.py 0a`, not `-k`, which matches substrings.
* `py check.py 0b --hint` (`grader/hints.py`): hints in four layers for lessons with question files: the `#hint` line, the part of the page that it names, fewer choices or first letters, and the answer
  after typing yes. Nothing extra is written per lesson, so keep "The idea" in numbered parts and let `#hint` name the part. Assessments (`*_a.txt` / `*_b.txt`) stop after layer 2. Use is kept under `hints`
  in the state file, costs no XP, and shows in `review.py --status` and `feedback.py --export`. The same module prints the WHAT NOW block after a FAIL. `tests/test_hints.py` tries every question in the course.
* `conftest.py` labels a failure's Details as `SETUP:` (a package in requirements.txt is missing, or no solutions repo) or
  `SYNTAX:` (one of the item's .py `files` doesn't compile; also gcc's "does not compile"), before the TODO/FAIL decision.
* `run_py` deletes any file a reference program creates in the solutions checkout, and the whole-tree check only looks at files
  the solutions repo tracks in git, so local runs don't leave junk or report it as missing.
* `review.py` (repo root) is the learner's daily spaced review; the logic is in `grader/recall.py`. It parses the "## Remember?" sections, so keep their
  format (`1. From 0b: question` + an indented `<details><summary>Answer</summary>...</details>`), and add questions at the end: ids are `<lesson>#<number>`.
  conftest records passed lessons in the learner's `.milo/state.json` (gitignored; never in CI or strict mode).
* `feedback.py` (repo root) asks six optional questions about a lesson and saves them under `feedback` in the same state file; `--export` prints them for the mentor. The grader suggests it when a
  lesson first passes. The repo is public: never commit raw feedback, only the actionable blockers, in `docs/revamp/PILOT-LOG.md`.
* XP, levels, badges and the skill tree: `grader/game.py`, with the rules in `achievements.toml` and an optional `xp` per item in `curriculum.toml`. They are calculated from
  passed lessons and reviews, never stored. Shown after every grader run, by `review.py`, and on the "My answers" page. No streaks, no speed rewards, nothing is ever lost.
* `--report=FILE` (`grader/report.py`) writes the learner's XP, badges, skill tree and answered questions as an HTML page. `check_answers` / `check_quiz` fill `helpers.GRADED`, so a new
  question file shows up by itself; the question text is the comment block directly above each answer. It never shows the right answer.
  `autograder.yml` uploads it as a run artifact, and in forks the `publish-answers` job puts it in the `my-answers` release.
* "## More examples" in a lesson page: worked examples between the demo and the exercise. `tests/test_more_examples.py` runs their code and compares it with the `text` block under it (format: `docs/LESSON-TEMPLATE.md`). Tests that read a page's demo use
  `without_more_examples(page)`. 0a–0c, the assessments and course10's 10a and 10e don't have the section.
* `tests/` tests the course's own tools (`python3 -m pytest tests`; CI: `.github/workflows/tools.yml`, on Linux and Windows; its `powershell-5` job also grades trackF with Windows PowerShell 5.1). Learners' runs don't collect it.
* `scripts/check_setup.py` is the learner's setup check (stdlib only): one line per tool with what it's for and the next step.
* A folder containing `BUILD-HERE.md` is one the learner builds themselves (e.g. 1d). The whole-tree check in `conftest.py` skips it,
  because the reference holds the finished result that a fresh skeleton can't have yet.
* Every test needs `@pytest.mark.item(course, id, title, files=[...])`. `conftest.py` builds the summary table
  (terminal + `$GITHUB_STEP_SUMMARY`). A failing test whose `files` still contain `FILLMEIN` is reported as
  TODO and turned into a skip, so learners' CI stays green while they work. `MILO_STRICT=1` disables that.
* CI: `.github/workflows/autograder.yml` checks the solutions out into `.solutions/` and runs under `xvfb-run` (tkinter) with gcc.
  The solutions repo's own CI runs this grader against itself in strict mode, which proves every test is passable.
* CI grades with `pytest -n 4 --dist loadgroup` (pytest-xdist). Tests run in worker processes, so per-test results travel in `report.milo` and are collected in
  `pytest_runtest_logreport`; don't fill `RESULTS` anywhere else. Courses in `PARALLEL_COURSES` (conftest) spread over all workers because their tests only write to
  `tmp_path`; every other course stays on one worker. Plain `pytest` works without the package.
* CI installs tools with `scripts/bootstrap-linux.sh --headless --track all`, the same script learners run (the solutions CI runs it
  with `--track all` only). By default both bootstrap scripts install the core path only; `--track architecture|c|all`
  (`-Track` on Windows) adds Java/Logisim/LC3Tools or gcc/gdb (WSL on Windows).
  It supports apt (Debian/Ubuntu/WSL) and pacman (CachyOS/Arch); `tools.yml` tests the pacman side in an Arch container.
  `scripts/bootstrap-windows.ps1` is the Windows equivalent (winget). Keep the two in sync. Both skip anything already
  installed (checked by command, Java 21+ version, Apps & features entry, or a `.version` stamp next to a download in `~/.milo`),
  so re-running is cheap; `--reinstall` / `-Reinstall` forces everything.
* trackA-architecture (old course2): `grader/lc3.py` is an LC-3 assembler + simulator (also a learner CLI). `grader/logisim.py` runs
  Logisim-evolution headless (`--tty table`; jar from `$LOGISIM_JAR` or `~/.milo/logisim-evolution.jar`) and compares
  truth tables by pin label. The quizzes and the assessment (A2m) come from the solutions repo's `tools/gen_trackA.py`. `tests/test_lc3_demos.py` runs each lesson's `demo.asm` and checks what the page promises.
  A lesson's folder has no `A` (`2a_gates` is A2a): find its page with `recall.lesson_page`. trackA `.circ` skeletons + references are generated by the solutions repo's `tools/gen_circuits.py`.
* trackB-C: the quizzes and the assessment (B3g) come from the solutions repo's `tools/gen_trackB.py`; the C files are written by hand. `tests/test_c_demos.py` compiles each `demo.c` and checks what the page promises. B3h (`hex_bytes.c`, args-driven, graded by `compare_runs` like B1a) prepares B3e's little-endian payload; B3i and B3j are concept-only lessons graded by `quiz.txt` alone (literal `item(C, "B3i"/"B3j", ...)` markers, since the `f"..."` quiz markers aren't statically detected by check_curriculum). Captured gdb/objdump/canary output on their pages sits in plain fenced blocks (not a ```c→```text pair) so test_more_examples ignores it. No working control-flow-hijack exploit anywhere — defensive/conceptual.
  Learners check this track in Ubuntu (WSL), so its pages say `python check.py B3a`, not `py`. `.gitignore` hides their compiled programs: files without a dot in the lesson folders.
* trackC-dataStructures: the quizzes and the assessment (C6i) come from the solutions repo's `tools/gen_trackC.py`; the code is written by hand. The grader counts reads and writes by swapping in counting versions of the given classes (`Node`, `FixedArray`, `CountingList`), so their attribute names must stay. Learner code runs inside `watch(...)`: a crash or an endless loop becomes one line with its line number.
  After changing the grader, run `python tools/prove_trackC.py <course repo>` in the solutions repo: 79 wrong solutions, each with one mistake (also each planted bug of C6i alone), must all be caught. `tests/test_ds_demos.py` compares each lesson's printed output with its `demo.py`, and `tournament.py` with the grader's bots.
* Exam objectives: `certifications.toml` has the ids of three exams with labels in our own words (never paste the official text: it's copyrighted) and which ones we chose; each item in `curriculum.toml` has
  `certs = ["net 1.7 IP"]` (kinds: I introduction, P practice, R recall, A assessment; `[]` = looked at, not mapped). Mark only what the lesson really does. `scripts/check_curriculum.py` checks them, and warns about a chosen
  objective without a lesson; `scripts/cert_report.py` shows the coverage. A new item needs the field, except in the `PENDING` courses in `cert_report.py`: delete an id there when its course has markers. When the chosen numbers change, change `guide/CERTIFICATIONS.md` too.
* State file `.milo/state.json` (format in the docstring of `grader/recall.py`): a `schema` number, upgraded on load through `UPGRADES`; the first save after an upgrade keeps the old file as `state-schemaN.json`. A renamed lesson gets `was = ["old id"]` in `curriculum.toml`, and its history follows. `concepts.toml` is generated from `docs/CONCEPT-MAP.md` by `python3 scripts/check_lists.py --write`; the same script without `--write` checks it, `courses/README.md`, the course READMEs and the side quests (`[[quest]]` in `achievements.toml`) against `curriculum.toml`. `grader/skills.py` calculates the level per idea, `grader/lab.py` picks the questions for `review.py --mixed` and `--checkpoint` (run it to list the usable ones; it leaves out assessments and questions that need their lesson's files or story). `mentor.py` saves sign-offs; every checkpoint in `curriculum.toml` needs a section in `docs/MENTOR-GUIDE.md`.
* course4-devEnvironment: questions, saved example output (`windows.txt`, `pythons.txt`, `extensions.txt`, `setup-*.txt`), the search folder `office/` and the assessment's quizzes come from the solutions repo's `tools/gen_course4.py`. It runs the programs, and stops at each line of `parcel.py`, to calculate answers. The small `.py` files are written by hand: the broken ones carry a line `# FILLMEIN: delete this line ...`, so an untouched one is TODO, not FAIL. `invoice.py`, `a2_*` and `b2_*` are also graded with another number, so typing in the right total doesn't pass.
  `4c_.../my_notes` and `4d_.../out` are `BUILD-HERE.md` folders. `tests/test_course4.py` compares the pages, the picture of 4h and the saved setup checks with the real programs and `scripts/check_setup.py`: when you change a line of the setup check, rerun it and update `PURPOSE` in the generator.
* course5-pythonFromZero, 5a–5k: the quizzes come from the solutions repo's `tools/gen_course5a.py`, which runs the snippets to get the answers. The programs and pages are written by hand. `grader/screen.py` plays a learner's program with typed
  answers and changed values at the top, and compares what it prints with the reference (not the wording of its questions). `tests/test_course5_demos.py` checks that every ```` ```python ```` block followed by a ```` ```text ```` block really prints that
  (typed answers stand in a comment `<!-- typed: a | b -->` above it), that the page shows `demo.py` as it is, and that `guided.py` works solved and unsolved.
* course5-pythonFromZero, 5l to 5x: the quizzes and the assessment come from the solutions repo's `tools/gen_course5b.py`, which runs each "what does this print?" snippet to get its answer. `guided.py` isn't graded: `tests/test_course5_part2.py` checks that the skeleton runs with its gaps, that the solved one says "All done.", and that each `demo.py` prints the first text block of the page's Demo section. The functions of an exercise are called with `call()` in `grader/test_course5_python_b.py`, which explains a printed instead of returned answer.
* A lesson added to a finished course gets the next free letter (2l, 2m, 3o) and stands where it belongs in `curriculum.toml` and the course's table. Give it `added_after = "<the course's assessment>"`: `game.required_items` then doesn't count it for
  who already passed that assessment, so no badge disappears and no course closes. Don't put it in the assessment's `requires`. 2m's answers are calculated in the solutions repo's `tools/gen_course2.py` (`HOTEL`), with `ipaddress`.
* trackE-crypto, Python part (E12-E21, requires course5): quizzes, practice data, pictures and E21's questions come from the solutions repo's `tools/gen_trackE_python.py` (its `--certs` makes new certificates for E20; needs openssl 3.4+ and is almost never needed). The exercises are written by hand.
  `aes_block.py` (checked against the NIST examples) and `toolbox.py` are given, and are the same in both repos. The grader calls the functions of each `exercise.py` with other data than the shipped files. `tests/test_trackE_python_demos.py` checks that every line in a page's `text` blocks is really printed by its `demo.py`.
  `E20_tls/certs/practice-key.pem` is public on purpose. Attacks only ever run against the lesson's own programs, and servers only on 127.0.0.1.
* course10-capstone: everything in `case-a/`, `case-b/`, the questions, tables and report templates come from the solutions repo's `tools/gen_course10.py`, also the model reports. It plants a story in the logs (fixed seed), reads the logs again like a learner, and checks that both agree. Never edit the evidence by hand: hashes are in `manifest.csv`, and the grader compares it byte by byte with the solutions repo.
  Pages must not name what only the evidence shows (`tests/test_capstone.py` checks some of it, and about 30 typical mistakes). Marking is in `docs/CAPSTONE-MARKING.md`, without findings.
* course9-dataAutomation: quizzes, 9m's case, the data of 9m, 9n and 9o and the assessment come from the solutions repo's `tools/gen_course9.py` (it runs 9m's reference to get the answers of `case.txt`); the data of 9a-9l from `tools/gen_course9_data.py`. `guided.py` files check themselves and aren't graded. `tests/test_data_demos.py` runs every demo and compares it with the ```text blocks of its page (so use ```text there only for real output), and checks every solved `guided.py`. 9n's grader runs `report.py` in a copy of its folder and reads `report.md` by its headings. 9p (`door.py`: `parse_line`, `load`, `arrivals_by_hour`) pre-teaches 9c's regex-use and `datetime` on a friendly library door log; its `door.log` is shipped by hand into both repos and its quiz comes from `gen_course9.py`. Keep `Counter` and thresholds out of 9p: it counts with a plain dict, on purpose.
* trackD-webSecurity: the quizzes, the triage of D10 and the assessment (D11) come from the solutions repo's `tools/gen_trackD.py`; the apps are written by hand. `web_lab.py` (course repo only) is the learner's workbench: a server that must stay bound to 127.0.0.1, and `Browser`, a tiny test client that the grader uses, so no test opens a port. Attacks are graded on the reference copy of `vulnerable.py` (keep it the same in both repos); `fixed.py` gets honest requests and several variants of each attack, compared with the reference. Pages are compared by tags and visible text, so another way of escaping is fine. `tests/test_web_lab.py` tests the workbench, the demos, and that D11 ships with its holes.
* trackL-gamesAndGraphics, games (L1-L7): the learner writes a file with rules (`tictactoe.py`, `crates.py`, ...). `play.py`, `demo.py` and the workbench `arcade.py` are only in the course repo. Quizzes come from the solutions repo's `tools/gen_trackL_games.py` (it runs the code in the questions), the pictures from `tools/gen_trackL_pictures.py` (`finished.svg` is a real game, played with the reference rules; run it again after changing a `play.py` or `arcade.py`). `python tools/gen_trackL_pictures.py ../MiloCyberCourse --play L5` opens a finished game. After changing the grader, run `python tools/prove_trackL_games.py <course repo>`: 79 wrong solutions must all be caught. `tests/test_arcade.py` plays every game without a window (and with a pretend tkinter), solves the crate levels, and compares the pages with the demos.
* trackL-gamesAndGraphics, L8-L15: `canvas.py` is the learner's workbench (window, keys, PNG and BMP; tkinter is imported only when a window opens). The quizzes come from the solutions repo's `tools/gen_trackL_graphics.py`, the textures and the pictures on the pages from `tools/gen_trackL_textures.py` (rerun it after a change to a `play.py` or a solution); the code is written by hand. After changing the grader, run `python tools/prove_trackL_graphics.py <course repo>` there: 109 wrong solutions must all be caught. `tests/test_canvas.py` tests the workbench with a stand-in for tkinter, the demos, and the scenes (no holes in the cube, nothing mirrored, the nearest wall painted last).
* trackL, L16 "MiloCraft": the quiz, the textures (`pictures/*.bmp`) and the page's pictures come from the solutions repo's `tools/gen_trackL_milocraft.py`. `play.py`, `standins.py`, `block_kinds.py` and `demo.py` are given and must be the same in both repos. `standins.py` tries out every function at the start (1 second at most) and takes a dull stand-in for a missing or broken one. A new function that the learner writes needs a stand-in and a probe there.
  The rules of the grader are in `grader/test_trackL_milocraft.py`. After changing it, run `python tools/prove_trackL_milocraft.py <course repo>` in the solutions repo: 114 wrong solutions must all be caught. `tests/test_milocraft.py` plays the game without a window in every stage. No names, pictures or logos from Minecraft.
* trackL, L18, L21, L22 (bridges to L16): the rules and pages are written by hand; quizzes and all pictures come from the solutions repo's `tools/gen_trackL_bridge_a.py` (`--play L22` opens the finished game). `demo.py` and `play.py` are only in the course repo. After changing the grader (`grader/test_trackL_bridge_a.py`), run
  `python tools/prove_trackL_bridge_a.py <course repo>` there: 82 wrong solutions must all be caught. `tests/test_bridge_a.py` finishes both levels of Jump and digs out all gems of Digger, so rerun it after a change to a level or a constant. In L18, y grows down, in L21 and L22 it grows up, as in L16.
* trackL, L19 (backpack) and L20 (a saved game): quizzes and all pictures come from the solutions repo's `tools/gen_trackL_bridge_b.py` (`--play L19` opens a finished game); code and pages are written by hand. `L20_save_file/neighbor.txt` has three mistakes on purpose, which the learner repairs. `Play(folder)` of L20 takes the folder for its files, so tests never write into the course.
  After changing `grader/test_trackL_bridge_b.py`, run `python tools/prove_trackL_bridge_b.py <course repo>` in the solutions repo: 64 wrong solutions must all be caught. `tests/test_bridge_b.py` plays both games from start to end (and proves the "25 moves" on L19's page).
  L16 must not ask for an idea that no earlier lesson teaches: when you change it, check each function against L18-L22, and extend those pages.
* trackL's assessment L17: the games Bubbles (`a_bubbles/`) and Trails (`b_trails/`) are written by hand; the questions and `finished_*.svg` come from the solutions repo's `tools/gen_trackL_assessment.py`, which calculates the answers with the lessons' reference functions (`--play a` or `b` opens a finished game). `grader/test_trackL_assessment.py` names the lessons to reread per function (`RULES`, `PAINT`).
  After changing it, run `python tools/prove_trackL_assessment.py <course repo>` in the solutions repo: 83 wrong solutions must all be caught. `tests/test_games_assessment.py` plays both games, solved and empty.

## Adding a course item
1. Skeleton in `courses/courseN-name/<id>_<slug>/` (or `courses/trackX-name/` for a later track) with a docstring/comment spec,
   light hints, and `FILLMEIN`. New core-path lessons follow the roadmap's lesson template.
2. The solved file at the same path in the solutions repo.
3. Tests in `grader/test_courseN_*.py` / `grader/test_trackX_*.py` with the `item` marker; write a clear assertion message, because it becomes the hint.
   Item IDs: `2g` in a core course, `A2g` in a track.
4. Add the item to `curriculum.toml` and to `courses/README.md` (and the course's own README). Push both repos and check that the solutions CI is green.

Learners merge upstream into their forks (`guide/GETTING-UPDATES.md`), so avoid merge conflicts for them:
* Add new material as **new files and folders**. Don't edit or rename skeleton files a learner may already have solved.
  If a released skeleton needs a fix, prefer a new item or a grader-side fix, and keep any skeleton change to comments.
* Changes to `grader/`, `.github/`, `scripts/`, `guide/`, `docs/` and READMEs are fine: learners don't edit those, and `guide/GETTING-UPDATES.md` tells them to take upstream's version on a conflict.

## Conventions
* **Type hints everywhere.** Every function that a learner sees has them (parameters and `-> ...`, also `-> None`): skeletons, solutions, demos, `guided.py`, workbenches, and the code on the pages. They're taught in 5m, so nothing before
  that has them (5a–5l, and 5m's page up to its part 4). A skeleton and its solution have the same `def` lines. Write what a beginner can read: `list[int]`, `dict[str, int]`, `str | None`, `tuple[int, int]`; a named type
  (`Cell = tuple[int, int]`, with a comment) when it comes back often; `Callable` from `collections.abc`; no `Any`, `TypeVar`, `# type: ignore` or `from __future__`. Hint a variable only when its kind isn't clear, like an empty list. Explain a new kind of hint where it first appears.
  Must run on Python 3.12, which reads hints at once: put a class's own name in quotes inside it. `tests/test_type_hints.py` finds missing ones, and `python3 scripts/check_types.py [trackL]` (needs `pip install mypy`) finds hints that aren't true.
  mypy also prints about 80 lines that aren't about a wrong hint (importlib, tkinter, dictionaries with mixed values): compare before and after your change.
* Python 3.12, stdlib only inside course items unless the item is *about* a library.
* C: `-std=c11 -Wall`; Linux/WSL assumed. The grader uses AddressSanitizer where leaks or overflows matter.
* Output specs must be exact and stated in the skeleton, because tests compare output to the reference.
* `courses/README.md` is the course list (✅ ready / 🚧 planned); `docs/REVAMP-ROADMAP-2026.md` is the plan.
