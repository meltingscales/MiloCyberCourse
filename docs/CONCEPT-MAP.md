# Concept map: how the courses connect

**Audience:** whoever writes or changes a lesson (people and AI agents), and Henry when planning reviews.
**Why:** an idea sticks when it comes back several times, at growing intervals, in new situations (spaced recall).
This page lists the big ideas of the course, where each is first taught, and where it comes back. Use it to write each lesson's
"Remember?" questions and its "Connects to" links ([lesson template](LESSON-TEMPLATE.md), rules in [CLAUDE.md](../CLAUDE.md)).

Item ids: `0b` = core course0 lesson b, `F3` = trackF, `G3` = trackG, `E3` = trackE, `9c` = core course9, `A2f` / `B3e` / `C6a` = tracks A / B / C.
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
| **Files, extensions and real file types** | 0b | 1d (moving files), F3 (sort by extension; `invoice.pdf.exe` → Programs), F7 (a `.docx` is a zip), 9i (so is an `.xlsx`), 7b (attachments, macros), 8b (Linux: capitals count, no `.exe`), 4a (a program is plain text, a `.docx` isn't), 4c (`plan.py.txt`), D8 (`cat.png.html`, the first bytes of a picture), L8 (a BMP written byte by byte) | – |
| **Disguise and lookalikes** | 0b (`invoice.pdf.exe`), 0d (`svch0st.exe`) | F3, 9l (phishing triage), 3h (phishing), 7a (lookalike domains), 7b, 6l (almost the same mail address), 4e (`ms-pyhton.python`), 4f (a package with nearly the right name), 2l (an evil twin) | – |
| **Programs vs processes** | 0a, 0d | 1e (running a program starts a process), B3e (attacking a running program), 8g, 8i (services), C1a (one class, many objects), 4e (the interpreter is a program that reads your text) | – |
| **Users and privilege** | 0e | F1 (execution policy), F6 (why `admin` is the target), 6k (SSH keys), B3e (injected commands run with the program's rights), B3j (compiler/OS defenses make a bug harder to exploit; the real fix is still the length check), 3d (access review), 3e (authentication vs authorization), 8e (sudo, service accounts), 8d (rwx), 4e (an extension runs with your rights), 2l (the router's own administrator), D4 (the role comes from the server's data) | – |
| **The current folder and paths** | 1b, 1c, 1e | every trackF script; F7 (`Resolve-Path`), 9a (opening a CSV by name), 6c ("not a git repository"), 6i (`../original.git`), 8b, 8j (cron needs whole paths), C1c (a path handed down through folders in folders), 4b (the open folder decides where the terminal starts), 4d, 4g (`FileNotFoundError`), 5r (files), 9a (`Path(__file__).parent`), D8 (`..` in a file name) | – |
| **PATH and how commands are found** | 1f | F1 (`.\script.ps1`), the setup check, 8h (`$PATH`), 4f (why a *new* terminal) | – |
| **Reading errors; kinds of problem** | 0f | 1f ("not recognized"), F1, the grader's `SETUP:`/`SYNTAX:` labels, [When you're stuck](../guide/WHEN-YOU-ARE-STUCK.md), 4d (`KeyboardInterrupt`), 4g (tracebacks), 5p (exceptions have names), 5t (the debugger), 6c to 6h (Git's messages name the next step), D9 (a stack trace is for the log, not for the visitor) | – |
| **Shells and terminals** | 1a, 1g | trackF (PowerShell scripts), trackB (bash in WSL), 8a, 8c (pipes) | – |
| **Local vs remote** | 0c | 2a (clients and servers), 2b (localhost), 6k (SSH keys), 6b (commit isn't push), 6h (clone, fetch, pull), 8l, 2l (Wi-Fi is only the first few meters) | – |
| **Automation: write it once, run it often** | 1a ("why type?") | F1 (scripts), every trackF and p4 item, 8h, 8j, 5s, 9n (a report every month) | – |
| **Variables, conditions, loops** | F1, F3 (PowerShell) | 4a, 4h (watching values change), 5c (variables), 5h (`if`), 5j (`for`), 5k (`while`), A2i (a loop in assembly), A2l (is it in the range?), C6 (loops over data structures), 8h (shell variables), L4 (a to-do list), L13 (a ray that must end) | with "you met this in F3" links |
| **Functions** | F8 | 5l, 5m (parameters, `return`), 5s (one job each), 5u, B3 (C functions), C1a (methods), C1c (a function that calls itself) | – |
| **Records: objects, rows, structs** | F2, F4 | 9b (dicts), 9g (DataFrame rows), C1a (your own kind of object), C6b (tuples), B3f (structs), 5n (dictionaries), 5o (tuples), 5s (a list of dictionaries), 9a (a row is a dictionary), 9m (one shape for all events) | – |
| **Tables, CSV and spreadsheets** | F4, F5, G1 | G4 and G5 (joining tables), 9a, 9b, 9g (pandas), 9i (Excel), 9j (cleanup), 9n | – |
| **Grouping and summarising** | F5 | F6 (count per account), 9c (top attackers), 9d, 9g (`groupby`), G3 (`GROUP BY`), G8, G9 (per trip, then per boat), 8c (`sort \| uniq -c`), 5n (the counting pattern), 5r, 5s, 9b, 9p (per hour, with `strftime`), 9n (per address and day) | – |
| **Text vs numbers (data types)** | F4 (`[int]` on CSV text) | 5b (`42` and `"42"`), 5e (`input()` gives text), 5f (`int`, `float`), 5g (`"9" > "10"`), 5p, 5w, A2f (binary, two's complement), A2j (letters are numbers), B3c (bytes, the null byte), G7 (`CAST`), D1, D2 (everything in a request is text), 9p (`strptime` turns time-text into a `datetime`) | – |
| **Missing values** | G2 (`NULL`) | G5 (rows without a match), G8 (unpaid jobs, cars still in the shop), G9 (trips without a report), G11 (computers without a patch), 9j (cleanup), 5m (`None`), 5n (`.get`), 5p, 9k (`null`), D7, D9 (`None == None` opens a door), L2 (0 isn't "nothing found"), L10 (`None`: behind you), L12 (missed) | – |
| **What should be there but isn't** | G5 (`LEFT JOIN`) | G9 (missing reports), G11 (missing patches: every pair first), 7e (a file that's gone), 8m (a list of questions) | – |
| **Ids that point at things** | 0d (PID) | G4 (primary and foreign keys), B3 (pointers), C6c (links between nodes), 7i (CVE numbers), D3 (session ids), D4 (somebody else's number in the address) | – |
| **Logs and detection** | 0f (reading messages), F6 (event 4625) | 3j (who, what, when, from where), G10 (login audit), 9p (a log line taken apart with a given pattern, friendly data), 9c (web access log), 9d (SSH brute force), 7g (a whole week), 7k, 8c, 8k (`auth.log`), 8n, C6h (what's usual, what comes next), 5c (a log line is a sentence with other values), 5h, 5j, 5n (failed logins per account), 5r (from a log file to a report), 5x, 10b (a hole in a log), 10c (loud isn't dangerous), 9m, 9n, D9 (an error number, no passwords in the log) | – |
| **Passwords and authentication** | 0e (accounts), F6 (brute force) | G10 (guessed passwords, spraying, accounts of leavers), 9e (leaked passwords), 6k (keys instead of passwords), 3g (salts, guessing, MFA), E9 (trying every key), 7c (counting possibilities), 7f (401), 8l (keys only), 2l (a short Wi-Fi password), 5g (length), 5k (a limit on tries), 5q (`secrets`, not `random`), D3 (sessions), D9 (salt and scrypt, built) | – |
| **Encodings and file formats** | 0b, F7 (zip, XML) | A2f (binary/hex), B3c, B3h (hex, and an int's four bytes in memory, little-endian), the UTF-16 note in 1d, 3f (encoding vs hashing vs encryption), E3 (letters as bits), 5r (`utf-8`, the line break is a character), E12 (bytes, hex, Base64), L8 (a header, little-endian) | – |
| **Memory and data structures** | 5i (lists) | C6a (dynamic array), C6c, C6d (linked lists), C6e, C6f (trees), C6g (a deque and a set together), A2g (registers and memory), A2k (an array in LC-3), B1b (an array in C), B3b (`malloc`), B3h (an int's four bytes), B3f (a struct), B3e (overflowing a buffer), B3i (the call stack and frames in memory) | – |
| **Addresses: who is this?** | 2b (private or public), 2c (same network?) | 2h (firewall rules), 2j, F6 and G10 (source addresses in a log), 9c, 9d, 7g (inside or outside), 8c, 8i (127.0.0.1 or 0.0.0.0), 8k, 2m (which piece of a /25 or /26), 10c (one visitor, two addresses), 9m, 9n | – |
| **Reading a name or link** | 2d (from the right) | 2g (certificates are about names), 3h, 9l (phishing triage), 7a, 7d (whose certificate?) | – |
| **Ports and listening programs** | 2e | 2h, 2j, 6k (SSH, port 22), 8i, 8m, 5i (is 23 open?) | – |
| **HTTP: requests, headers, status codes** | 2f | 2i, 9c (web access log), 7h (the Network tab), 7f (401 and 403), 10c, D1 (from the inside), D3 (`Set-Cookie`), D4 (401, 403, 404), D6, D9 (security headers) | – |
| **Layers: no single control is enough** | 2h (what a firewall can't do), 2c (segmentation) | 2g (the lock isn't trust), 3c (prevent, detect, recover), 3d (defense in depth), 6i (a second reader), 8m, 2l (guest network), 2m (cutting needs rules too), 3d (zero trust), D6 (escaping and CSP), D7 (token and SameSite) | – |
| **Diagnose step by step, near to far** | 0f (kinds of problem) | 1f ("not recognized"), 2j (the checklist), 4f (repair from the top), 4h (the first value that's wrong), 5t (a method), 8i (a service that doesn't start) | – |
| **What are we protecting? (CIA)** | 3a | 3f (hash = integrity, encryption = confidentiality), 3i (backup = availability), 3m, 7e (integrity), 6d (*what* changed), 8m | – |
| **Risk: how likely, how bad** | 3b | 3i (which update first), 3m, G11 (the riskiest department), 7i (score against urgency), 8m (who can change it, and who runs it?), 3o (who would want this?), 10d (a written rating guide), D10 (severity in a report) | – |
| **Ask who needs it: fewer doors, fewer rights** | 0e, 2e | 3c (attack surface), 3d, 3m, 7f (a folder open to everybody), 8d, 8e, 8m, 4e (do I need this extension?), 2m (least privilege for devices), 3o (insiders) | – |
| **Hashes and keys** | 3f | 3g (stored passwords), 2g (certificates), 6k (SSH keys), 9e, E4–E6 (sharing a key, public and private keys), 7e (`Get-FileHash`, a baseline), 6a (commit ids), 8f (signed packages), 8l, C6b (the hash behind a dictionary), E19 (HMAC: a hash with a key), E20 (all of them in TLS), 10b (a manifest for evidence), D9 (slow hashes) | – |
| **Incidents: contain first, write a timeline** | 3k | 3m, 9d (timeline of a break-in), 7j, 7k, 6j (a leaked password), 6l (an investigation), 8n, 10d (contain, keep evidence), 10e, 9m (three logs, three clocks) | – |
| **Counting on a clock (remainders)** | E1 | E2 (letters), E4, E5, E6 (powers), E7 (turning bits), 5d (`//` and `%`), E13, E18, L1 (row and column), L7 (a board without an edge), L9 (`% 1` repeats a picture), L16 (round the bag) | – |
| **Easy one way, hard the other way** | 3f (a hash has no way back), E1 | E4 (which power?), E6 (factoring), E16 (AES needs the key) | – |
| **Patterns that shine through** | E2 (counting letters) | E6 (why padding), E10 (ECB, collisions), E14 (points for good English), E15 (the length of the key), E16 (ECB, spotted by a program), E18 | – |
| **Few possibilities = quickly guessed** | F6, 3g | E2 (25 shifts), E6 (small primes), E9 (56 bits), 7c, 2l (a short Wi-Fi password), 5q (a guessed seed), E14 (256 keys), 9e (a dictionary attack), D3 (ids that count up), D9 | – |
| **Bits and XOR** | E3, A2a (gates) | E7, E8, A2b, A2c (adding), A2f, B3, E13 (in Python), E15, E17 (CBC), E19 (flipping one letter) | – |
| **Address or value?** | A2j (`LEA` and `LD`), A2k (a pointer), B1b (`&` and `*`) | B3h (an int's bytes through `unsigned char *`), B3b, B3d (a function's address), B3f (`->`), C1a (a second name isn't a second object), C6c, L3 (undo needs copies), L5 (`[row] * 3`), L7 (new from old), L19 (lists in a list), L16 (a bag of lists) | – |
| **When it doesn't fit: overflow, a missing end** | A2e (carry out), A2j (the 0 at the end) | B1b (past the end of an array), B3c (the null byte), B3e (a buffer overflow), B3i (the saved return address an overflow can reach), B3j (defenses: canary, ASLR, NX — they don't fix the bug), C6a (a full block moves) | – |
| **Test the edges: 0, one, the biggest** | A2i (a loop with 0 rounds) | B1b (one number, five numbers), B3g, A2k, A2l (the borders of a range), C1b (the last name), C6c, C6d (empty, one node), C6i, 5g (`>` or `>=`), 5k (a limit of 1), 5m (an empty list), 5s, 5t, D2 (0, 1, 5, 6, -7), L1 (square 9 and -1), L4 (corner, edge, middle), L5 (one row above the well), L7 (rules at each border), L8 (outside of the picture), L17 | – |
| **Build it from parts that work** | A2b, A2d (a circuit as a box) | A2e, B1a (functions in C), F8 (functions), C6d (`pop` uses `remove_node`), C6e, 5l, 5s, L16 | – |
| **A record of when all is well** | 3j (know what's normal) | 7e (a baseline of hashes), 7g, 8m, 10b, 9a (what's normal?), 9f (expected against counted) | – |
| **Clocks and time zones** | 7j | 7k, 8k, 8n, 10b (how wrong is this clock?), 10c (three systems), 9m, 9o | – |
| **A history that remembers: who, when, why** | 6a | 6e (undo without hiding), 6j (deleted isn't gone), 6l, 8m (settings in Git), 9k, 9n (what belongs in a commit, and what doesn't), D9 (a secret in Git's old versions) | – |
| **Try it next to the real thing** | 6f (branches) | 6g, 6i (pull requests), 6l (a repair on a branch), 8m, 8n (a copy of the disk), 5u (a fixed seed for testing) | – |
| **A name isn't proof** | 7b (who a mail says it's from) | 3h, 6c (Git believes any name), 6l, 8g (`kworkerd`), 8n (a second root), 2l (anybody can use a network's name), 10c (an account isn't a person) | – |
| **How do they come back?** | 8g (a process with a parent) | 8j (scheduled tasks), 8n (accounts, keys, tasks) | – |
| **Permission and scope** | 2e, 3l | B3e, 3m, 7h (only your own network), 10a (yes, ask, or no), D10 (the scope of a review) | – |
| **What happens with twice as much? (Big-O)** | C1b | C6a (doubling), C6c, C6d, C6e (balanced or crooked), C6f (few levels), C6g, C6h (keep the counts), C6i | – |
| **Halve what's left** | C1b (binary search) | C6e (built into the links), C6f (which door?) | – |
| **A thing made of smaller ones (trees, recursion)** | 1c (folders) | 2d (names in DNS), C1c, C6e, C6f, 8g (parent processes), L2 (a function that looks ahead), L15 (a tree of walls) | – |
| **Which version, and whose copy?** | 4e (which Python runs it) | 4f (a package belongs to one Python), 5q (modules), 8f (packages), 10b (4.10 and 4.9) | – |
| **Trust what comes in? Check it first** | 5p (bad input) | 5u (`parse_bet`), 7b, B3e (unchecked input), 9n (CSV injection), L1 (is this move allowed?), L20 and L16 (a saved file) | – |
| **Who would do this, and how sure are we?** | 3o | G10 (a suspicion isn't a proof), 6l, 7k (what we don't know yet), 10c | – |
| **Cut a big problem into small ones: tries are added, not multiplied** | E15 | E18 | – |
| **Encrypted isn't unchanged: seal it, and check that first** | E19 | E20, E21 | – |
| **"Changed" isn't "fixed": test again** | 10d | 10e | – |
| **A rule, its threshold and its false alarms** | 9c (a limit per minute) | 9f (a flag isn't a proof), 9l (precision and recall), 9n (comparing limits, alert fatigue), 9o | – |
| **One number for many: what does it hide?** | 9a (mean and median) | 9e (bits), 9f, 9h (honest axes), 9l (accuracy) | – |
| **Data that turns into a command** | D5 (SQL) | B3e (the shell), D6 (a page), D8 (a path), D10, 9n (a cell in Excel) | – |
| **The visitor's side can't be trusted** | 2f (hidden isn't protected) | D2 (forms), D3 (cookies), D4 (roles), D7 (who sent the form?), D10, L14 (hidden players in online games) | – |
| **Say what's allowed, not what's forbidden** | 2h (default deny) | B3e (allowlist), D2, D5 (columns), D6, D8 (why removing bad words fails) | – |
| **Expect the best answer of the other side** | 3a (who would attack this?) | L2 (minimax) | – |
| **Speed times time, and angles (sine, cosine)** | L6 | L10 (turning), L13 (the fisheye), L14 (walking), L18 (gravity changes the speed), L22 (an arrow from two angles), L16 (falling), L17 | – |
| **Weights that make 1 (mixing)** | L11 | L12 (light), L21 (between two and four posts), L16 (hills), L17 | – |
| **Which side, and how much do two directions agree?** | L11 (`edge`) | L12 (light), L14 (`ahead`), L15 (`side`), L22 and L16 (the free place in front), L17 | – |
| **Do the work once, in advance** | L12 (rays) | L15 (the tree) | – |
| **All or nothing: a failure in the middle does no damage** | L19 (a trade) | L20 (loading a file), L16 (the workshop) | – |

## When you add or change a lesson

1. Find its ideas in the table. Add a row for a new idea, or add the lesson to an existing row.
2. Write its "Remember?" from the rows it touches, following the schedule above, and set `recalls` in `curriculum.toml`.
3. If it uses an old idea in a new way, say so in "The idea" ("this is 0b again: ...") and add the lesson to that row.
4. Update the course README's "Connects to" when a link crosses courses.
