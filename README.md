# Milo Cyber Course

## AI Instructions
- repos are at ~/Git/MiloCyberCourse and ~/Git/MiloCyberCourse-solutions
- make sure to bootstrap both with AGENTS.md symlinked to CLAUDE.md
- suggest learning items from github.com/meltingscales and //drakonix.systems/pages/resumes for courseN items below

## how to use this repo

fork or clone it (and then push to a remote github repository) and start working on `./courses/`. read code for instructions. see `how to learn` for how to learn.

commit and push with `git` to trigger the auto grader.

### quick start

1. **Fork** this repo on GitHub, then open your fork's **Actions** tab and click *"I understand my workflows, go ahead and enable them"*. Forks have Actions turned off by default.
2. Clone your fork (course0 teaches you to do this over SSH) and install the grader:
   ```bash
   pip install -r requirements.txt
   pytest                    # grade everything
   pytest -k course1         # grade one course
   pytest -k 1d              # grade one item
   ```
   To grade locally, clone https://github.com/meltingscales/MiloCyberCourse-solutions **next to** this repo
   (or set `MILO_SOLUTIONS=/path/to/it`). CI does this for you.
3. Open a course folder, read its README, and replace every `FILLMEIN`.
4. `git add`, `git commit`, `git push`, then look at the results table in the Actions run summary.

The grader prints a table like this:

```
| Course              | Item | Title         | Test                 | Status | Details / hint                        |
|---------------------|------|---------------|----------------------|--------|---------------------------------------|
| course1-programming | 1d   | addition      | test_1d_addition[..] | PASS   |                                       |
| course1-programming | 1e   | slots: payout | test_1e_payout       | FAIL   | payout(['SEVEN', ...], 1) should be 50 |
| course3-C           | 3b   | qsort 1M ...  | test_3b_sort         | TODO   | FILLMEIN left: sort.c does not compile |
```

**PASS**: matches the reference. **FAIL**: you finished it (no `FILLMEIN` left) but it's wrong.
**MISSING**: a file the item needs is gone. The grader says what it found instead: a near-miss name, wrong case, the file in another folder, or the commit that deleted it with a restore command. **TODO**: still has `FILLMEIN`. It doesn't break the build. **SKIP**: can't be graded on this machine (no gcc, no display); CI will grade it.

When you run it locally, the grader also warns about files that exist but were never `git add`-ed, because CI can only see what you push.

C items need Linux, macOS or WSL (see course3's README).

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

### course0-git

0a. link to https://ohmygit.org/ , recommend for learner to test with their own github repos
0b. how to `ssh-keygen` and use git over SSH properly, not recommended to use HTTPS unless corporate firewalls demand its

### course1-programmingBasics

1a. what is a REPL (python)
1b. what are basic data types
1c. reading input from a user
1c2. how to use a debugger (REALLY IMPORTANT)- This is foundational because stepping through program execution and reading stack/local vars is important. Make a few examples and suggest VSCode as the IDE. Possibly also give a youtube video link.
1d. basic addition program (stdin/out)
1e. basic slot machine game (stdin/outs)
1e0.5. basic GUI (yes/no button and close with tkinter)
1f. basic GUI calculator (tkinter or similar)

### course2-LC3

TBD-Need to find easy to CICD test toy microprocessor implementation-see my //drakonix.systems/pages/projects or resume for more info

Candidate material: https://github.com/meltingscales/cs-350/tree/master/Logisim (Logisim circuits from IIT ARC LC-3/C tutoring).
A CI-friendly way to grade LC-3: run learner `.asm` files through a headless LC-3 assembler and simulator in Python and compare registers and memory after N instructions.

### course3-C

3a-1. hello world program with printf examples
3a. malloc and calloc - give me a few bytes and printf them (expect random garbage due to uninitialized memory)
3a-+2. memcpy example (freebie) with printf before and after. mention null byte and show it printed - it's how strcpy and memcpy operate and know when to stop.
3b. why people use C (speed test versus Python for sorting 1 million numbers)
3c. why C is dangerous (popen or similar unsafe operator with a buffer check missing, vulnerability example)
3d. structs and the precursor to objects (student.id, student.grade, student.class examples with printf)

### course4-pythonExcel

4a. dummy .csv file with apple harvest yields and rainfall, free no-work example of how to read a csv file and calculate some basic statistics (stdlib, no pandas yet)
4b. read a .csv file with student grades over time and calculate average grades per student, then sort by top avg grade
4c. tbd

### course5-TBD

### course6-dataStructures

(python)
- list
- tuple
- singly linked lists
- doubly linked lists
- trees
- b-trees
- project: Video Game where one or more data structures are needed for it to run (keep it somewhat easy)
- saelee iocaine powder challenge

### course7-DjangoGirls tutorials
- go through djangogirls tutorials and sites

### coursse8-BWAPP

TBD
