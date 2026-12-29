# Concept map: how the courses connect

**Audience:** whoever writes or changes a lesson (people and AI agents), and Henry when planning reviews.
**Why:** an idea sticks when it comes back several times, at growing intervals, in new situations (spaced recall).
This page lists the big ideas of the course, where each is first taught, and where it comes back. Use it to write each lesson's
"Remember?" questions and its "Connects to" links ([lesson template](LESSON-TEMPLATE.md), rules in [CLAUDE.md](../CLAUDE.md)).

Item ids: `0b` = core course0 lesson b, `F3` = trackF, `G3` = trackG, `E3` = trackE, `p4c` = parked course904, `A2f` / `B3e` / `C6a` = tracks A / B / C.
*Planned* = a course that isn't written yet: when you write it, use this column and then move the entry into "Comes back in".

## How recall is scheduled

Every lesson from the second one on starts with **Remember?**: 2–3 questions with hidden answers (`<details>`), drawn from
* the **previous** lesson or two (a day or so ago),
* a lesson **3–6 lessons back** (about a week ago),
* an **earlier course** (weeks ago), preferably one whose idea this lesson uses in a new way.

The ids go in the item's `recalls` in [`curriculum.toml`](../curriculum.toml); `scripts/check_curriculum.py` checks that each one
comes earlier and that the README has the section. Questions ask for the *idea* in a sentence, not a trivia detail, and the
answer says it in one or two lines. When an exercise genuinely *uses* an old idea (F3 sorting `invoice.pdf.exe` by its real
extension, from 0b), say so in the README too: that's the strongest kind of recall.

That spaces ideas by *lesson*. `py review.py` spaces them by *day*: the same questions come back 1, 3, 7, 14, 30, 60 and 90 days after the lesson
they ask about has passed (`grader/recall.py`).

## The threads

| Idea | First taught | Comes back in | Planned |
|---|---|---|---|
| **Files, extensions and real file types** | 0b | 1d (moving files), F3 (sort by extension; `invoice.pdf.exe` → Programs), F7 (a `.docx` is a zip), p4i (so is an `.xlsx`), 7b (attachments, macros), 8b (Linux: capitals count, no `.exe`) | – |
| **Disguise and lookalikes** | 0b (`invoice.pdf.exe`), 0d (`svch0st.exe`) | F3, p4l (phishing triage), 3h (phishing), 7a (lookalike domains), 7b, 6l (almost the same mail address) | course9 |
| **Programs vs processes** | 0a, 0d | 1e (running a program starts a process), B3e (attacking a running program), 8g, 8i (services), C1a (one class, many objects) | – |
| **Users and privilege** | 0e | F1 (execution policy), F6 (why `admin` is the target), 6k (SSH keys), B3e (injected commands run with the program's rights), 3d (access review), 3e (authentication vs authorization), 8e (sudo, service accounts), 8d (rwx) | – |
| **The current folder and paths** | 1b, 1c, 1e | every trackF script; F7 (`Resolve-Path`), p4a (opening a CSV by name), p1e, 6c ("not a git repository"), 6i (`../original.git`), 8b, 8j (cron needs whole paths), C1c (a path handed down through folders in folders) | course4 (VS Code's terminal folder) |
| **PATH and how commands are found** | 1f | F1 (`.\script.ps1`), the setup check, 8h (`$PATH`) | course4 |
| **Reading errors; kinds of problem** | 0f | 1f ("not recognized"), F1, the grader's `SETUP:`/`SYNTAX:` labels, [When you're stuck](../guide/WHEN-YOU-ARE-STUCK.md), p1d (debugger), 6c to 6h (Git's messages name the next step) | course4 (tracebacks) |
| **Shells and terminals** | 1a, 1g | trackF (PowerShell scripts), trackB (bash in WSL), 8a, 8c (pipes) | – |
| **Local vs remote** | 0c | 2a (clients and servers), 2b (localhost), 6k (SSH keys), 6b (commit isn't push), 6h (clone, fetch, pull), 8l | – |
| **Automation: write it once, run it often** | 1a ("why type?") | F1 (scripts), every trackF and p4 item, 8h, 8j | course9 |
| **Variables, conditions, loops** | F1, F3 (PowerShell) | p1a–p1f (Python), A2i (a loop in assembly), A2l (is it in the range?), C6 (loops over data structures), 8h (shell variables) | course5: one lesson each, with "you met this in F3" links |
| **Functions** | F8 | p1f, B3 (C functions), C1a (methods), C1c (a function that calls itself) | course5 |
| **Records: objects, rows, structs** | F2, F4 | p4b (dicts), p4g (DataFrame rows), C1a (your own kind of object), C6b (tuples), B3f (structs) | course5 (dicts) |
| **Tables, CSV and spreadsheets** | F4, F5, G1 | G4 and G5 (joining tables), p4a, p4b, p4g (pandas), p4i (Excel), p4j (cleanup) | course9 |
| **Grouping and summarising** | F5 | F6 (count per account), p4c (top attackers), p4d, p4g (`groupby`), G3 (`GROUP BY`), G8, G9 (per trip, then per boat), 8c (`sort \| uniq -c`) | course9 |
| **Text vs numbers (data types)** | F4 (`[int]` on CSV text) | p1b (types), p1e (`input()` gives text), A2f (binary, two's complement), A2j (letters are numbers), B3c (bytes, the null byte), G7 (`CAST`) | course5 |
| **Missing values** | G2 (`NULL`) | G5 (rows without a match), G8 (unpaid jobs, cars still in the shop), G9 (trips without a report), G11 (computers without a patch), p4j (cleanup) | course5 (`None`), course9 |
| **What should be there but isn't** | G5 (`LEFT JOIN`) | G9 (missing reports), G11 (missing patches: every pair first), 7e (a file that's gone), 8m (a list of questions) | – |
| **Ids that point at things** | 0d (PID) | G4 (primary and foreign keys), B3 (pointers), C6c (links between nodes), 7i (CVE numbers) | course5 |
| **Logs and detection** | 0f (reading messages), F6 (event 4625) | 3j (who, what, when, from where), G10 (login audit), p4c (web access log), p4d (SSH brute force), 7g (a whole week), 7k, 8c, 8k (`auth.log`), 8n, C6h (what's usual, what comes next) | – |
| **Passwords and authentication** | 0e (accounts), F6 (brute force) | G10 (guessed passwords, spraying, accounts of leavers), p4e (leaked passwords), 6k (keys instead of passwords), 3g (salts, guessing, MFA), E9 (trying every key), 7c (counting possibilities), 7f (401), 8l (keys only) | – |
| **Encodings and file formats** | 0b, F7 (zip, XML) | A2f (binary/hex), B3c, the UTF-16 note in 1d, 3f (encoding vs hashing vs encryption), E3 (letters as bits) | course5 (text and bytes) |
| **Memory and data structures** | p1b (lists) | C6a (dynamic array), C6c, C6d (linked lists), C6e, C6f (trees), C6g (a deque and a set together), A2g (registers and memory), A2k (an array in LC-3), B1b (an array in C), B3b (`malloc`), B3f (a struct), B3e (overflowing a buffer) | course5 (lists) |
| **Addresses: who is this?** | 2b (private or public), 2c (same network?) | 2h (firewall rules), 2j, F6 and G10 (source addresses in a log), p4c, p4d, 7g (inside or outside), 8c, 8i (127.0.0.1 or 0.0.0.0), 8k | – |
| **Reading a name or link** | 2d (from the right) | 2g (certificates are about names), 3h, p4l (phishing triage), 7a, 7d (whose certificate?) | course9 |
| **Ports and listening programs** | 2e | 2h, 2j, 6k (SSH, port 22), 8i, 8m | – |
| **HTTP: requests, headers, status codes** | 2f | 2i, p4c (web access log), 7h (the Network tab), 7f (401 and 403) | trackD |
| **Layers: no single control is enough** | 2h (what a firewall can't do), 2c (segmentation) | 2g (the lock isn't trust), 3c (prevent, detect, recover), 3d (defense in depth), 6i (a second reader), 8m | – |
| **Diagnose step by step, near to far** | 0f (kinds of problem) | 1f ("not recognized"), 2j (the checklist), p1d (debugger), 8i (a service that doesn't start) | course4 |
| **What are we protecting? (CIA)** | 3a | 3f (hash = integrity, encryption = confidentiality), 3i (backup = availability), 3m, 7e (integrity), 6d (*what* changed), 8m | – |
| **Risk: how likely, how bad** | 3b | 3i (which update first), 3m, G11 (the riskiest department), 7i (score against urgency), 8m (who can change it, and who runs it?) | – |
| **Ask who needs it: fewer doors, fewer rights** | 0e, 2e | 3c (attack surface), 3d, 3m, 7f (a folder open to everybody), 8d, 8e, 8m | – |
| **Hashes and keys** | 3f | 3g (stored passwords), 2g (certificates), 6k (SSH keys), p4e, E4–E6 (sharing a key, public and private keys), 7e (`Get-FileHash`, a baseline), 6a (commit ids), 8f (signed packages), 8l, C6b (the hash behind a dictionary) | trackE's Python part |
| **Incidents: contain first, write a timeline** | 3k | 3m, p4d (timeline of a break-in), 7j, 7k, 6j (a leaked password), 6l (an investigation), 8n | course9 |
| **Counting on a clock (remainders)** | E1 | E2 (letters), E4, E5, E6 (powers), E7 (turning bits) | course5 (`%`) |
| **Easy one way, hard the other way** | 3f (a hash has no way back), E1 | E4 (which power?), E6 (factoring) | trackE's Python part |
| **Patterns that shine through** | E2 (counting letters) | E6 (why padding), E10 (ECB, collisions) | trackE's Python part |
| **Few possibilities = quickly guessed** | F6, 3g | E2 (25 shifts), E6 (small primes), E9 (56 bits), 7c | course9 |
| **Bits and XOR** | E3, A2a (gates) | E7, E8, A2b, A2c (adding), A2f, B3 | trackE's Python part |
| **Address or value?** | A2j (`LEA` and `LD`), A2k (a pointer), B1b (`&` and `*`) | B3b, B3d (a function's address), B3f (`->`), C1a (a second name isn't a second object), C6c | – |
| **When it doesn't fit: overflow, a missing end** | A2e (carry out), A2j (the 0 at the end) | B1b (past the end of an array), B3c (the null byte), B3e (a buffer overflow), C6a (a full block moves) | – |
| **Test the edges: 0, one, the biggest** | A2i (a loop with 0 rounds) | B1b (one number, five numbers), B3g, A2k, A2l (the borders of a range), C1b (the last name), C6c, C6d (empty, one node), C6i | course5 |
| **Build it from parts that work** | A2b, A2d (a circuit as a box) | A2e, B1a (functions in C), F8 (functions), C6d (`pop` uses `remove_node`), C6e | course5 |
| **A record of when all is well** | 3j (know what's normal) | 7e (a baseline of hashes), 7g, 8m | course9 |
| **Clocks and time zones** | 7j | 7k, 8k, 8n | course9 |
| **A history that remembers: who, when, why** | 6a | 6e (undo without hiding), 6j (deleted isn't gone), 6l, 8m (settings in Git) | course9 |
| **Try it next to the real thing** | 6f (branches) | 6g, 6i (pull requests), 6l (a repair on a branch), 8m, 8n (a copy of the disk) | course5 |
| **A name isn't proof** | 7b (who a mail says it's from) | 3h, 6c (Git believes any name), 6l, 8g (`kworkerd`), 8n (a second root) | – |
| **How do they come back?** | 8g (a process with a parent) | 8j (scheduled tasks), 8n (accounts, keys, tasks) | course9 |
| **Permission and scope** | 2e, 3l | B3e, 3m, 7h (only your own network) | trackD |
| **What happens with twice as much? (Big-O)** | C1b | C6a (doubling), C6c, C6d, C6e (balanced or crooked), C6f (few levels), C6g, C6h (keep the counts), C6i | trackE's Python part |
| **Halve what's left** | C1b (binary search) | C6e (built into the links), C6f (which door?) | – |
| **A thing made of smaller ones (trees, recursion)** | 1c (folders) | 2d (names in DNS), C1c, C6e, C6f, 8g (parent processes) | – |

## When you add or change a lesson

1. Find its ideas in the table. Add a row for a new idea, or add the lesson to an existing row.
2. Write its "Remember?" from the rows it touches, following the schedule above, and set `recalls` in `curriculum.toml`.
3. If it uses an old idea in a new way, say so in "The idea" ("this is 0b again: ...") and add the lesson to that row.
4. Update the course README's "Connects to" when a link crosses courses.
