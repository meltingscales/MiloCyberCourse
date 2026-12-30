# Courses

[README](../README.md) › **Courses**

✅ = ready, with an auto-grader · 🚧 = being written

Easier to read on the **[course website](https://meltingscales.github.io/MiloCyberCourse/)**: the same lessons, with search and pop-up definitions.

New here? Read **[Start here](../guide/START-HERE.md)** first. Words you don't know are in the **[Glossary](course0-computerFoundations/GLOSSARY.md)**.

## The beginner path (being built)

Do these in order. Each one assumes only the ones before it, starting from everyday computer use.
One exception: course7-practicalSecurity can be started any time after course3.

- ✅ **[course0-computerFoundations](course0-computerFoundations/README.md)**: what an operating system does, files and programs, processes, users and admin rights, reading errors, a glossary, an assessment
- ✅ **[course1-terminal](course1-terminal/README.md)**: the shell, the prompt, folders and paths, running programs, PATH, "command not found", an assessment
- ✅ **[course2-networks](course2-networks/README.md)**: clients and servers, IP addresses, DNS, ports, TCP/UDP, HTTP and HTTPS, firewalls, Wi-Fi, cutting a network into pieces, what happens when you open a website (2l and 2m were added later: they come right after 2h)
- ✅ **[course3-securityFoundations](course3-securityFoundations/README.md)**: what security protects, risk, who attacks and why, controls and layers, who may do what, hashing vs encryption, passwords and MFA, phishing, updates and backups, logs, incidents, the law (3o was added later: it comes right after 3b)
- ✅ **[course4-devEnvironment](course4-devEnvironment/README.md)**: source code, VS Code and the open folder, finding files, running and stopping programs, interpreters and extensions, the setup check, reading Python's errors, a first look at the debugger, an assessment
- ✅ **[course5-pythonFromZero](course5-pythonFromZero/README.md)**: Python from the first `print`, one idea per lesson: values, questions, decisions, lists and loops, functions, dictionaries, errors, files, debugging; a slot machine, two programs with windows (optional), an assessment
- ✅ **[course6-git](course6-git/README.md)** (can start right after course3): history and commits, GitHub Desktop first and then the command line; undoing, branches, conflicts, forks, secrets, SSH keys, and an investigation in a webshop's history
- ✅ **[course7-practicalSecurity](course7-practicalSecurity/README.md)** (can start right after course3): a security desk with tickets: links, email headers, passwords, certificates, changed files, permissions, login logs, DNS, updates, timelines, and a whole case
- ✅ **[course8-linux](course8-linux/README.md)** (after course6 and course7): Ubuntu on your own PC (WSL): files, pipes, permissions, users and sudo, packages, processes, a first script, services, scheduled tasks, logs, an SSH server, hardening, and a break-in to investigate
- ✅ **[course9-dataAutomation](course9-dataAutomation/README.md)** (after course5 and course8): tables, logs, leaked passwords, fraud, pandas, charts and Excel with Python; then phishing rules that you measure, an incident timeline from three logs, and a monthly security report for your portfolio
- ✅ **[course10-capstone](course10-capstone/README.md)** (after course9): a whole case at a made-up clinic: the scope, checking evidence, what happened, risks and proof, a report and a talk

## Later tracks

Optional advanced material. Pick the ones that interest you, in any order, once you have finished the beginner course each one needs
(trackF: course1-terminal; trackA, trackB, trackC, trackD and trackL: course5-pythonFromZero).

### ✅ [trackF-powershell](trackF-powershell/README.md) (open after course1)

Everyday Windows automation, one useful script per lesson. No Python needed.

- **F1.** Your first script: variables, and the execution policy (what it is, and why it isn't a security wall)
- **F2.** Objects and the pipeline: the three biggest files in a folder
- **F3.** Loops and `if`: tidy a downloads folder by real file type (`invoice.pdf.exe` goes to Programs)
- **F4.** CSV in, CSV out: which computers are behind on patches or low on disk?
- **F5.** A summary spreadsheet: tickets per team, total hours, high-priority count, as CSV and HTML
- **F6.** Reading a security log: count failed logons (event 4625) per account and alert on password guessing
- **F7.** Word to text: a `.docx` is a zip of XML; read it without Word (plus converting to PDF with Word, optional)
- **F8.** Project: convert a folder of Word documents to Markdown, with an index spreadsheet
- **F9.** The assessment: three scripts from an empty file, and 18 questions, in two versions

### ✅ [trackA-architecture](trackA-architecture/README.md) (opens after course5)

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
- **A2m.** The assessment: a circuit, a program and 18 questions, in two versions
- Graded with headless Logisim-evolution (truth tables) and a small Python LC-3 assembler/simulator (`grader/lc3.py`).
- Background material: https://github.com/meltingscales/cs-350/tree/master/Logisim (Logisim circuits from IIT ARC LC-3/C tutoring)
- Ideas for later: subroutines + the stack (`JSR`/`RET`), a 4-bit ALU (ADD/AND/NOT + mux), building an LC-3 datapath in Logisim.

### ✅ [trackB-C](trackB-C/README.md) (opens after course5; on Windows it needs WSL, see its Setup section)

- **B1a.** From Python to C: compile and run, types, `if`, loops, functions
- **B1b.** Arrays and addresses: `&`, `*`, and AddressSanitizer
- **B3a.** `printf` and its placeholders
- **B3b.** `malloc`, `calloc` and `free`: uninitialized memory and leaks
- **B3c.** `strcpy`, `memcpy` and the null byte (a finished example to read)
- **B3h.** Hex and bytes: reading hex, and the bytes of an `int` in memory (little-endian)
- **B3d.** Why people use C: sorting 1 million numbers, C vs Python
- **B3e.** Why C is dangerous: a buffer overflow and a `popen` command injection, each exploited and then fixed
- **B3i.** How the stack works: frames, the saved return address, why an overflow is serious (reading only)
- **B3j.** The protections: stack canary, ASLR, NX/DEP, and why B3e turned them off
- **B3f.** Structs, the precursor to objects (`student.id`, `student.grade`, `student.class_name`)
- **B3g.** The assessment: a program to write, one to repair, and 18 questions, in two versions

### ✅ [trackC-dataStructures](trackC-dataStructures/README.md) (opens after course5; Python; was course6)

Everything is built from scratch, and the grader counts operations to check Big-O, not just results. In the order of the track:

- **C1a.** Your own kind of object: classes, `self`, methods
- **C1b.** Counting steps: Big-O, and searching by halving
- **C6a.** Dynamic array (how Python's `list` works): capacity doubling, amortized O(1) append
- **C6b.** Tuples: immutability, hashing, unpacking; tuples as dict keys and grid coordinates
- **C6c.** Singly linked list: O(1) push/pop at the ends, find, remove, reverse in place
- **C6d.** Doubly linked list as a deque: O(1) at both ends, O(1) removal of a node you hold
- **C6g.** Project: Snake in tkinter: a deque for the body and a set for O(1) collision checks
- **C1c.** A function that calls itself: recursion, with folders in folders
- **C6e.** Binary search tree: insert, search, remove (in-order successor), min/max, height, O(log n) search
- **C6f.** B-tree (search + insert with node splitting): how databases index data on disk
- **C6h.** The Iocaine Powder challenge (inspired by Saelee's IIT assignment): a rock-paper-scissors bot that reads its opponent, graded in a tournament against house bots
- **C6i.** The assessment: a class to write, one to repair, and 18 questions, in two versions

### ✅ [trackD-webSecurity](trackD-webSecurity/README.md) (opens after course5)

Build small web apps in Python, attack them on your own PC, and repair them. Only your own practice apps are attacked.

- ✅ D1 [How a web app answers](trackD-webSecurity/D1_first_app/README.md): addresses, functions and pages: a site for meeting rooms
- ✅ D2 [Forms, and what the visitor sends](trackD-webSecurity/D2_forms/README.md): cheat a ticket shop, then teach it to check
- ✅ D3 [Cookies and sessions](trackD-webSecurity/D3_sessions/README.md): become the manager by changing a number, then make ids that nobody can guess
- ✅ D4 [Who may see this?](trackD-webSecurity/D4_access/README.md): payslips that forget to ask whose they are
- ✅ D5 [SQL injection](trackD-webSecurity/D5_sql_injection/README.md): log in without a password, then close the hole with a `?` (needs trackG's G1 and G2)
- ✅ D6 [Scripts in a page](trackD-webSecurity/D6_scripts/README.md): XSS, escaping, and a second layer
- ✅ D7 [A click you didn't mean](trackD-webSecurity/D7_csrf/README.md): CSRF: build a trap for your own bank, then make it useless
- ✅ D8 [Files: paths and uploads](trackD-webSecurity/D8_files/README.md): `..` in a file name, and pictures that aren't pictures
- ✅ D9 [Secrets, error pages and passwords](trackD-webSecurity/D9_secrets_and_errors/README.md): tell less, log the right things, store passwords with a slow hash
- ✅ D10 [Project: a shop with seven holes](trackD-webSecurity/D10_shop/README.md): find, prove, repair, and write a report for your portfolio
- ✅ D11 [The assessment](trackD-webSecurity/D11_assessment/README.md): an unknown app with four holes, and 19 questions, in two versions

### ✅ [trackE-crypto](trackE-crypto/README.md) (opens after course3)

The first part is cryptography with paper and a pencil: tiny numbers, every step visible. No programming needed.

- ✅ E1 [Counting on a clock](trackE-crypto/E1_clock/README.md): remainders, and powers in small steps
- ✅ E2 [Caesar's cipher, and how it breaks](trackE-crypto/E2_caesar/README.md): trying all keys, and counting letters
- ✅ E3 [Bits and XOR](trackE-crypto/E3_xor/README.md): letters as bits, one-time pads, and why a key is used only once
- ✅ E4 [Agreeing on a secret in public](trackE-crypto/E4_diffie_hellman/README.md): Diffie–Hellman with small numbers, Logjam
- ✅ E5 [RSA: make your own keys](trackE-crypto/E5_rsa_keys/README.md): public and private keys, from two tiny primes
- ✅ E6 [RSA: use it, then break it](trackE-crypto/E6_rsa_use_and_break/README.md): encrypting, factoring, FREAK
- ✅ E7 [Simplified DES: shuffles and round keys](trackE-crypto/E7_shuffles_and_keys/README.md): blocks, rounds, and two round keys from one key
- ✅ E8 [Simplified DES: two rounds by hand](trackE-crypto/E8_two_rounds/README.md): every step of a real kind of cipher, on paper
- ✅ E9 [Why DES died, and what came after](trackE-crypto/E9_why_des_died/README.md): 56 bits, trying every key, AES
- ✅ E10 [Blocks and patterns](trackE-crypto/E10_blocks_and_patterns/README.md): ECB and CBC, the birthday problem, SWEET32
- ✅ E11 [The assessment](trackE-crypto/E11_assessment/README.md): 15 calculations and 15 questions, in two versions

The second part, in Python (opens after course5): break weak ciphers yourself, read a secret out of real AES, and look inside TLS.

- ✅ E12 [Bytes, hex and Base64 in Python](trackE-crypto/E12_bytes/README.md): how a text becomes bytes, and how bytes travel
- ✅ E13 [XOR in Python](trackE-crypto/E13_xor_in_python/README.md): a short key that repeats, and how to get it back
- ✅ E14 [Break a key of one byte](trackE-crypto/E14_break_one_byte/README.md): trying 256 keys, and points for good English
- ✅ E15 [Break a key that repeats](trackE-crypto/E15_break_repeating_key/README.md): finding the length of a key, and cutting a problem into columns
- ✅ E16 [AES, block by block](trackE-crypto/E16_aes_blocks/README.md): real AES, ECB, and how to spot it without the key
- ✅ E17 [Padding and CBC](trackE-crypto/E17_padding_and_cbc/README.md): whole blocks, and the start value
- ✅ E18 [Read a secret without the key](trackE-crypto/E18_ecb_byte_by_byte/README.md): a printer that says too much
- ✅ E19 [Change a message without the key](trackE-crypto/E19_flipping_bits/README.md): why encrypted isn't unchanged, and what a seal (HMAC) does
- ✅ E20 [TLS: everything together](trackE-crypto/E20_tls/README.md): the handshake, and four certificates that are refused
- ✅ E21 [The assessment of the Python part](trackE-crypto/E21_assessment/README.md): two programs and 18 questions, in two versions

### ✅ [trackG-sql](trackG-sql/README.md) (opens after course1)

Asking questions of a database with SQL. No Python needed, and nothing extra to install.

- ✅ G1 [Tables and SELECT](trackG-sql/G1_select/README.md): `SELECT`, `FROM`, `LIMIT`, `DISTINCT`
- ✅ G2 [Choosing and sorting rows](trackG-sql/G2_where_order/README.md): `WHERE`, `ORDER BY`, `NULL`
- ✅ G3 [Counting and grouping](trackG-sql/G3_group/README.md): `COUNT`, `SUM`, `GROUP BY`, `HAVING`
- ✅ G4 [Joining tables](trackG-sql/G4_join/README.md): keys, `JOIN`, three tables
- ✅ G5 [Finding what's missing](trackG-sql/G5_left_join/README.md): `LEFT JOIN`, `COALESCE`
- ✅ G6 [Cleaning up text](trackG-sql/G6_text/README.md): `TRIM`, `LIKE`, `SUBSTR`
- ✅ G7 [Casts and dates](trackG-sql/G7_casts/README.md): `CAST`, rounding, time between dates
- ✅ G8 [Project: the auto shop](trackG-sql/G8_auto_shop/README.md): wait times, profit, unpaid bills
- ✅ G9 [Project: fishery yields](trackG-sql/G9_fishery/README.md): `WITH`, totals that come out too big, missing reports
- ✅ G10 [Project: the login audit](trackG-sql/G10_login_audit/README.md): a table joined with itself, guessed passwords
- ✅ G11 [Project: the patch inventory](trackG-sql/G11_patches/README.md): `CROSS JOIN`, what should be there but isn't
- ✅ G12 [The assessment](trackG-sql/G12_assessment/README.md): 6 queries and 20 questions on a new database

### ✅ [trackL-gamesAndGraphics](trackL-gamesAndGraphics/README.md) (opens after course5)

Write the few functions that make a game a game, and then play it.

- ✅ L1 [Tic-tac-toe: who has won?](trackL-gamesAndGraphics/L1_tic_tac_toe/README.md): the rules of a game as five small functions
- ✅ L2 [An opponent that never loses](trackL-gamesAndGraphics/L2_never_loses/README.md): a function that calls itself, and looks ahead to the end
- ✅ L3 [Crates: movement, walls and undo](trackL-gamesAndGraphics/L3_crates/README.md): push crates, and take steps back
- ✅ L4 [Mines: neighbors, edges, and an area that opens](trackL-gamesAndGraphics/L4_mines/README.md): one click opens a whole area
- ✅ L5 [Falling blocks: turn, fit, and clear the row](trackL-gamesAndGraphics/L5_falling_blocks/README.md): tables, and a quarter turn
- ✅ L6 [Bricks: speed, bouncing, and angles](trackL-gamesAndGraphics/L6_bricks/README.md): speed times time, and what sine and cosine are good for
- ✅ L7 [Life: four rules that make machines](trackL-gamesAndGraphics/L7_life/README.md): patterns that blink, walk, and build others
- ✅ L18 [Jump: gravity and solid ground](trackL-gamesAndGraphics/L18_jump/README.md): run, jump and land, without falling through the floor
- ✅ L19 [Backpack: slots, limits, all or nothing](trackL-gamesAndGraphics/L19_backpack/README.md): trade at a market, and never lose anything halfway
- ✅ L20 [A saved game that you can't trust](trackL-gamesAndGraphics/L20_save_file/README.md): save a garden as a text, and refuse a file that somebody has changed
- ✅ L8 [Pixels: a picture, a line and a file](trackL-gamesAndGraphics/L8_pixels/README.md): write a dot, a line and a whole picture file yourself
- ✅ L9 [Textures: one small picture for a whole world](trackL-gamesAndGraphics/L9_textures/README.md): tiles without an end, bigger, smaller, darker
- ✅ L10 [A cube of lines](trackL-gamesAndGraphics/L10_wire_cube/README.md): places in space, turning, and why far things look small
- ✅ L11 [A cube with textures](trackL-gamesAndGraphics/L11_textured_cube/README.md): triangles, and why the walls of old games swim
- ✅ L12 [A planet](trackL-gamesAndGraphics/L12_planet/README.md): one ray per pixel, a map on a ball, day and night
- ✅ L13 [A maze in 3D, part 1: rays](trackL-gamesAndGraphics/L13_maze_rays/README.md): walk through your own map, with one ray per column
- ✅ L14 [A maze in 3D, part 2: textures and things](trackL-gamesAndGraphics/L14_maze_textures/README.md): pictures on the walls, sliding along them, and six crystals
- ✅ L15 [What DOOM did differently](trackL-gamesAndGraphics/L15_doom/README.md): walls at any angle, and a tree that knows the right order
- ✅ L21 [Hills from one number](trackL-gamesAndGraphics/L21_hills/README.md): a landscape and a map that a seed calculates, stored in a dictionary
- ✅ L22 [Digger: which block do you mean?](trackL-gamesAndGraphics/L22_digger/README.md): aim, dig and build in a small world, and get ready for three directions
- ✅ L16 [MiloCraft: a small world of blocks](trackL-gamesAndGraphics/L16_milocraft/README.md) (project): walk, dig, build, make things and save them, in seven milestones
- ✅ L17 [The assessment](trackL-gamesAndGraphics/L17_assessment/README.md): the rules and the drawing of a small game, and 18 questions, in two versions

## Ideas for later

Nothing is written yet, and maybe not all of it will be. Each idea has a place, so that it isn't forgotten. They aren't in the skill tree or in the website's menu until the first lesson exists.

### 🚧 trackH-containersAndVMs

Computers inside your computer: throw them away, and make them again. Would open after course8.

- docker
- docker-compose
- virtualbox
- vagrant
- packer (and why we avoid it like the plague)

### 🚧 trackI-android

Small apps for a phone. Would open after course5 (the last idea also needs trackH's docker).

- android button toggle app (simple, shows/hides a picture of a cat)
- basic android text editor app (simple to moderate)
- basic android "todo list" app (actually moderately complex)
- dockerized jenkins to assemble a simple android apk and publish a release on jenkins
  - apk code is used from a previous lesson

### 🚧 trackJ-codeWeaknesses

Reading code to find the hole in it, and practicing on computers that are made for it. Would open after course9.

- walkthrough of MITRE CWE
  - task: classify 20 different code snippets as either SQL injection, command injection, buffer overflow, or XML XXE
- htb labs
- [ARTEX](https://attack.mitre.org/software/S9069/), a pentesting platform where AI agents plan and run the steps by themselves. The idea is a case study: read its page at MITRE ATT&CK, choose five of the listed techniques,
  and say for each one which log would show it and what stops it. Then the questions of 3l: who gives permission, who's responsible, and where does the client's data go?

### 🚧 trackK-localAI

A language model that runs on your own computer. Would open after course8.

- ollama/localAI

### Ideas without a track of their own

- a TLS handshake with a web server, in C (the basics are in trackE's E20; needs trackB too)
