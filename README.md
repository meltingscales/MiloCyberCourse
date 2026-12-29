# Milo Cyber Course

A hands-on cybersecurity course that starts from everyday computer use and builds, one step at a time,
to bachelor's and then master's level knowledge. You learn by doing: read a short lesson, try it,
then solve a small exercise that an automatic **grader** checks for you.

No programming or command-line experience needed.

## 🌐 Read it as a website: [meltingscales.github.io/MiloCyberCourse](https://meltingscales.github.io/MiloCyberCourse/)

The same lessons as in this repo, with search, diagrams, and definitions that pop up on technical words.
Read there; do the exercises and run the grader on your PC.

## 👉 New here? Read [Start here](guide/START-HERE.md)

It explains how the course works, what to read in what order, and what to do first (setup, together with your mentor).

## Map of everything

### Getting started (read in this order)

| # | Page | What it's for |
|---|------|---------------|
| 1 | [Start here](guide/START-HERE.md) | The big picture, how lessons work, three rules |
| 2 | [Setup](guide/SETUP.md) | Installing the tools (with your mentor) |
| 3 | [Your editor](guide/EDITOR.md) | VS Code: open the course, run code, use the terminal |
| 4 | [Checking your work](guide/CHECKING-YOUR-WORK.md) | Running the grader and reading the results table |
| 5 | [When you're stuck](guide/WHEN-YOU-ARE-STUCK.md) | Finding out what kind of problem you have, and asking for help |
| 6 | [Getting updates](guide/GETTING-UPDATES.md) | Pulling in new lessons |

### Courses

All courses, with every lesson listed: **[courses/README.md](courses/README.md)**

| Group | Courses | Status |
|-------|---------|--------|
| **The beginner path**: do in order | [course0 computer foundations](courses/course0-computerFoundations/README.md) · [course1 terminal](courses/course1-terminal/README.md) · [course2 networks](courses/course2-networks/README.md) · [course3 security foundations](courses/course3-securityFoundations/README.md) · course4 your dev environment · course5 Python from zero · [course6 Git](courses/course6-git/README.md) (open after course3) · [course7 practical security](courses/course7-practicalSecurity/README.md) (open after course3) · [course8 Linux](courses/course8-linux/README.md) · course9 data and automation · [course10 capstone](courses/course10-capstone/README.md) | ✅ course0–3, 6–8 and 10 ready, 🚧 course4, 5 and 9 being written |
| **Parked**: older material being reorganised | [course901-programmingBasics](courses/course901-programmingBasics/README.md) · [course904-pythonExcel](courses/course904-pythonExcel/README.md) | ✅ works, graded |
| **Later tracks**: optional advanced topics | [trackF-powershell](courses/trackF-powershell/README.md) (open after course1) · [trackA-architecture](courses/trackA-architecture/README.md) · [trackB-C](courses/trackB-C/README.md) · [trackC-dataStructures](courses/trackC-dataStructures/) · [trackG-sql](courses/trackG-sql/README.md) (open after course1) · [trackE-crypto](courses/trackE-crypto/README.md) (open after course3) · trackD web security | ✅ A–C and E–G ready, 🚧 D |

### Reference

* **[Daily review](guide/CHECKING-YOUR-WORK.md#your-daily-review-5-minutes)**: `py review.py`, 5 minutes a day to remember what you learned
* **[Mixed lab](guide/CHECKING-YOUR-WORK.md#once-a-week-a-mixed-lab-10-minutes)**: `py review.py --mixed`, 10 questions from every course you've finished, now and then
* **[Hints](guide/CHECKING-YOUR-WORK.md#hints-one-step-at-a-time)**: `py check.py 0b --hint`, one small step at a time, when you're stuck on a question
* **[Lesson feedback](guide/CHECKING-YOUR-WORK.md#tell-us-how-the-lesson-went-1-minute)**: `py feedback.py 0a`, 1 minute after a lesson to say what was clear and where you got stuck
* **[Certificates](guide/CERTIFICATIONS.md)**: which exams this course touches, what it leaves out, and what to do before you book one
* **[Your portfolio](guide/PORTFOLIO.md)**: which of your work you can show to others, and how
* **[Glossary](courses/course0-computerFoundations/GLOSSARY.md)**: plain meanings for every technical word in the course

### For mentors and maintainers

* [Mentor guide](docs/MENTOR-GUIDE.md): what to ask at each checkpoint, and signing off with `py mentor.py`; [marking the capstone](docs/CAPSTONE-MARKING.md)
* [Revamp roadmap 2026](docs/REVAMP-ROADMAP-2026.md): the plan for rebuilding the course into a beginner path
* [Milo's curriculum feedback](docs/Milo_Cyber_Course_Curriculum_Feedback.md): what the roadmap responds to
* [Lesson template](docs/LESSON-TEMPLATE.md): the structure every new lesson follows
* [scripts/build_site.py](scripts/build_site.py): builds the website from these Markdown files
* [curriculum.toml](curriculum.toml): the default path, prerequisites and mentor checkpoints, in a form the grader can read
* [certifications.toml](certifications.toml): the exam objectives that we chose; `python3 scripts/cert_report.py` shows which lessons cover them
* [CLAUDE.md](CLAUDE.md): notes for AI agents working on the course
* Reference solutions: [MiloCyberCourse-solutions](https://github.com/meltingscales/MiloCyberCourse-solutions)

> **Please don't read the solutions repo.** The grader needs it to compare your answers, but reading it skips the part where you actually learn.
