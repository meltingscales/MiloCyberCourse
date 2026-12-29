# trackF: PowerShell for Windows

[README](../../README.md) › [Courses](../README.md) › **trackF: PowerShell**

> **Later track (optional).** This one opens early: right after [course1](../course1-terminal/README.md), because it builds
> straight on the terminal and needs no Python. Do it alongside the core path, or save it for later.

Make Windows do the boring work for you. Each lesson writes one small, useful **[script](../course0-computerFoundations/GLOSSARY.md#script)**:
make folders, tidy a downloads folder, turn a spreadsheet into a report, find suspicious logons in a security log,
and convert Word documents to text and Markdown. These are the jobs IT and security people automate every week.

**Before you start:** [course1](../course1-terminal/README.md), especially [1d (mkdir, mv)](../course1-terminal/1d_build/README.md),
[1e (the current folder)](../course1-terminal/1e_run_programs/README.md) and [1f (`.\`)](../course1-terminal/1f_path/README.md).
**Total time:** about 7–10 hours, over several sessions.

## Setup

Nothing to install: **Windows PowerShell** comes with Windows. Lesson F1 shows the one setting to change so your scripts can run.
Edit the `.ps1` files in VS Code. If it offers the **PowerShell** extension, accept: it colors the code and points out typos.
(On a Mac or Linux, install PowerShell 7 and type `pwsh` to start it. The scripts work the same.)

## How it's graded

Each lesson has one `.ps1` file to finish, and a `quiz.txt` with four short questions. (The assessment, F9, has three scripts and some questions.) Replace every placeholder, run it yourself, then check it from the main course folder:
`py check.py F1` (change `F1` to the lesson). The grader runs your script in an empty folder with the lesson's practice files,
then again with *new* practice files it makes up, and compares what it prints and the files it makes with the reference.
So the script has to really work: printing the right answers for the shipped files isn't enough.
A script that prints a red error fails, even if the rest of its output is right.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| F1 | [Your first script](F1_first_script/README.md) | scripts, variables, the execution policy | 30–45 min |
| F2 | [Objects and the pipeline](F2_pipeline/README.md) | objects, properties, `\|`, sorting | 30–45 min |
| F3 | [Tidy a downloads folder](F3_tidy_downloads/README.md) | loops and `if` | 40–60 min |
| F4 | [CSV in, CSV out](F4_csv_filter/README.md) | reading and writing spreadsheets, text vs numbers | 40–60 min |
| F5 | [A summary spreadsheet](F5_report/README.md) | grouping and totals; an HTML report | 40–60 min |
| F6 | [Reading a security log](F6_logs/README.md) | finding patterns in text; spotting a password attack | 40–60 min |
| F7 | [Word to text](F7_docx_to_text/README.md) | what's inside a `.docx`; zip and XML | 40–60 min |
| F8 | [Project: convert a folder of Word files](F8_convert_all/README.md) | functions; putting it all together | 60–90 min |
| F9 | [The assessment](F9_assessment/README.md) | three scripts from an empty file, and 18 questions, in two versions | 60–120 min |

**Mentor checkpoint (suggested):** show your mentor F8 working on a folder of your own Word files.

## Connects to

* **[course5](../course5-pythonFromZero/README.md) (Python):** variables, loops, `if`, functions and CSV files come back there. You'll recognise them, which makes Python easier.
* **[course9 (data automation)](../course9-dataAutomation/README.md):** the same spreadsheet and log jobs in Python.
* **[course7 (practical security)](../course7-practicalSecurity/README.md):** F6's failed-logon hunt is the start of log analysis, and [course9's 9d](../course9-dataAutomation/9d_auth_log/README.md) does it on a Linux log.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
