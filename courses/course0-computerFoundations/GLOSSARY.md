# Glossary

[README](../../README.md) › [Start here](../../guide/START-HERE.md) › **Glossary**

Plain-language meanings for the technical words this course uses. You don't need to memorize this page.
When a word confuses you, look it up here. If it isn't here, tell your mentor so we can add it.

Words are grouped by topic. Each lesson's "New words" section adds its words here.

---

## Computers and files

### operating system
The main program that runs the computer and shares it between all the other programs: Windows, macOS, Linux, Android.
It starts programs, manages files, and talks to the hardware (screen, keyboard, disk, network) for them. Short form: **OS**.

### program
A file the computer can run, as opposed to a file it just stores. Also called an **application** or **app**.
Word is a program, and a `.docx` you write with it is a file. Some programs (like the ones you'll write) are plain text that another program runs: see [interpreter](#interpreter).

### file
A named chunk of data saved on a disk: a document, a photo, a program, a spreadsheet.

### folder
A container for files and other folders. Programmers usually call it a **directory**. Same thing.

### file extension
The end of a file name after the last dot, like `.txt`, `.py`, `.xlsx`. It hints at what kind of file it is and which program opens it.
Windows hides extensions by default; turning them on (File Explorer → View → File name extensions) helps a lot in this course.

### path
The address of a file or folder: the list of folders you go through to reach it,
like `C:\Users\milo\Documents\notes.txt` (Windows) or `/home/milo/notes.txt` (Linux and macOS).
A **relative path** like `courses\README.md` starts from the folder you are in now instead of from the top.

### process
A program that is running right now. Open Notepad twice and you have one program but two processes. Task Manager lists them.

### administrator
A user account that is allowed to change the whole computer: install programs for everyone, change system settings.
Windows asks "Do you want to allow this app to make changes?" when something needs administrator rights.
On Linux, the same idea is **root**, and `sudo` runs one command as root. Short form: **admin**.

### local and remote
**Local** means on this computer: files on its own disk, programs running on it. **Remote** means on another computer
(a **server**) that you reach over a network or the internet: a website, your email inbox, a Google Doc.

### PID
"Process ID": the number the operating system gives each running [process](#process) so it can tell them apart.
Task Manager's Details tab and the `tasklist` command show it.

### least privilege
A core security idea: give every person and every program only the access it needs to do its job, and no more.
Then a mistake or a piece of malware can only do limited damage.

### home folder
Your own folder on the computer, where Documents, Downloads and Desktop live: `C:\Users\<name>` on Windows,
`/home/<name>` on Linux. In PowerShell, Git Bash and Linux, `~` is short for it.

### download vs install
**Downloading** copies a file onto your computer. **Installing** runs an installer that puts a program in place so it can be used,
often adding it to the Start menu and the [PATH](#path-environment-variable).

## The terminal

### terminal
A window where you control the computer by typing commands instead of clicking. On Windows it's usually **Windows Terminal** or **PowerShell**.

### shell
The program inside the terminal that reads your commands and runs them. PowerShell, Command Prompt (`cmd`), Bash and Zsh are shells.

### WSL
"Windows Subsystem for Linux": a real Linux system (usually Ubuntu) running inside Windows, in its own terminal window.
Your Windows `C:` drive appears inside it as `/mnt/c`. The C track (trackB-C) uses it to compile and grade C programs.

### command
One instruction you type into the shell, like `cd courses` or `python add.py`. The first word is the program to run;
the rest are its **arguments** (what to run it on, and how).

### argument
An extra word after a [command](#command) that tells it what to work on or how. In `py add.py --verbose`, `add.py` and
`--verbose` are the two arguments. Arguments starting with `-` or `--` are often called **options** or **flags**.

### prompt
The text the shell shows when it's waiting for you, like `PS C:\Users\milo>`. It usually shows the [current folder](#current-folder).

### current folder
The folder the shell is "in" right now. Commands look for files there first, which is why a command can work in one folder and fail in another.
Also called the **working directory**. `pwd` prints it, and `cd` changes it.

### PATH (environment variable)
A list of folders the shell searches when you type a program's name. "command not found" (or "is not recognized") usually means the
program isn't installed, or its folder isn't on the PATH yet. Closing and reopening the terminal after an install often fixes it.

## Writing and running code

### source code
The text of a program, written by a person in a programming language like Python or C. It's saved in ordinary text files (`.py`, `.c`).

### comment
A note inside code for people to read; the computer skips it. In Python and PowerShell, everything after a `#` on a line is a comment.

### code editor
A text editor made for source code: it colors the code, numbers the lines, and can run programs. This course uses **VS Code** (or Zed).

### Python
The main programming language in this course. Python files end in `.py`.

### interpreter
A program that reads source code and runs it line by line. `python add.py` asks the Python interpreter to run `add.py`.
If you have more than one Python installed, the editor has to be told which interpreter to use.

### compiler
A program that translates source code into a program file the computer can run directly, *before* it runs.
C uses a compiler (`gcc`); Python uses an [interpreter](#interpreter) instead.

### REPL
"Read, evaluate, print, loop": an interactive mode where you type one line of code and immediately see the result. Type `python` in a terminal to start one, and `exit()` to leave.

### error message
What a program prints when something goes wrong. It's information, not a disaster. The last line usually says *what* went wrong,
and the lines above say *where* (file name and line number). Read it from the bottom up.

### syntax error
The code isn't valid Python, so it can't run at all: a missing `)`, a missing `:`, wrong indentation. The error points at the line where Python got confused (the real mistake is often just before it).

### bug
A mistake that makes a program do the wrong thing. **Debugging** is finding and fixing it.

### debugger
A tool that runs your program one line at a time and shows the value of every variable as it goes. In VS Code, press `F5`.

### package
Code someone else wrote that you can install and use, like `pytest` or `pandas`. **pip** is the program that installs Python packages.

### virtual environment
A private folder of Python packages for one project, so projects don't fight over package versions. Usually called `.venv`.
"Activating" it makes the terminal use that folder's Python and packages.

## Scripts and data

### script
A text file of commands that runs them all, top to bottom, when you run the file. PowerShell scripts end in `.ps1`.
Anything you can type in the terminal can go in a script, so you can repeat a job with one command.

### execution policy
A Windows PowerShell setting that decides which scripts may run. It's a seatbelt against running a script by accident,
not a security wall: anyone can run PowerShell commands by typing them. trackF's first lesson sets it to `RemoteSigned`.

### cmdlet
A PowerShell command, named *verb-noun*: `Get-ChildItem`, `Sort-Object`, `Export-Csv`. Said "command-let".

### variable
A name that holds a value so you can use it later. In PowerShell it starts with `$`: `$name = "Milo"`, then `"Hello $name"`.

### object
A bundle of facts about one thing. PowerShell commands pass objects, not plain text: a file object knows its `Name`, its
`Length` (size), its `Extension` and more.

### property
One fact stored in an [object](#object), read with a dot: `$file.Name`, `$file.Length`. In a spreadsheet, a property is a column.

### pipeline
Commands joined with `|`: each one hands its output to the next, like stations on an assembly line.
`Get-ChildItem | Sort-Object Length` means "list the files, then sort them by size".

### loop
Code that repeats for each item in a list: `foreach ($file in $files) { ... }` runs the part in `{ }` once per file.

### condition
A question with a yes/no answer that decides what code runs: `if ($size -gt 100) { ... } else { ... }`.
`-gt` means "greater than", `-lt` "less than", `-eq` "equal".

### function
A named, reusable piece of a script. You write it once and call it by name, like a cmdlet you made yourself.

### CSV
"Comma-separated values": a spreadsheet saved as plain text, one row per line, columns split by commas.
Excel opens it. Every value in a CSV is text, even numbers, until a program converts them.

### log file
A text file where a program writes down what happened, one event per line, with the time. Security work reads a lot of logs.

### zip file
A single file that packs several files together, usually compressed. Some file types are zip files in disguise:
`.docx`, `.xlsx` and `.pptx` are zips of XML files.

### XML
A text format that nests named pieces inside each other with tags, like `<p>text</p>`. Word keeps a document's text in XML.

### Markdown
A way to format plain text: `# Title` is a heading, a blank line starts a new paragraph. This course's README pages are Markdown (`.md`).

## Databases

### database
An organized collection of tables that programs can search quickly. Behind most websites, shops and security tools there's one.

### table, row and column
A table holds one kind of thing, like one sheet of a spreadsheet. A **row** is one of those things; a **column** is one fact about every one of them.

### SQL
The language for asking a database questions ("S-Q-L" or "sequel"). One question is called a **query**.

### NULL
A database's way of saying "no value here": unknown or missing. It isn't zero or empty text, and nothing is *equal* to it, so you test with `IS NULL`.

### GROUP BY
The part of a query that puts rows with the same value together, to get one result row per group. Like a pivot table in Excel.

### key
A column that identifies rows. A **primary key** (often `id`) is different for every row. A **foreign key** holds the primary key of a row in another table, so it points at that row.
Not the same as an SSH key or an encryption key.

### JOIN
Combine the rows of two tables that belong together, usually a foreign key with the primary key it points at. Rows without a match are left out.

### LEFT JOIN
A JOIN that keeps every row of the first table. Where the second table has no match, its columns are NULL.

### CROSS JOIN
Pair every row of one table with every row of another: 3 computers and 2 patches give 6 rows. Useful to list everything that *should* exist.

### CTE (WITH)
A named step at the start of a query (`WITH name AS (...)`), which the rest of the query can use like a table. CTE stands for "common table expression". Nothing is saved.

### string
A programmer's word for a piece of text.

### data type
What kind of value something is, like a whole number, a decimal number or text. The text "10" and the number 10 are different types.

### cast
Turn a value into another data type, like the text "10" into the number 10.

## Networks

### network
Computers that can send data to each other. A **local network** (LAN) is one place, like your home; the internet connects millions of networks.

### client and server
Two roles in a conversation: the client asks, the server waits for requests and answers them. Your browser is a client. The same computer can be both.

### router
The device that connects one network to another, like your home network to the internet. (A **switch** connects devices inside one network.)

### IP address
The number that data is sent to on a network, like 192.168.1.23. IP stands for Internet Protocol.

### private address
An IP address that only works inside a local network. It starts with 10, with 192.168, or with 172.16 up to 172.31. Other addresses are nearly all public.

### localhost
This computer itself: 127.0.0.1. Data sent there never leaves your PC.

### subnet
A network, seen as a group of addresses that belong together. The **subnet mask** (255.255.255.0, or /24) says which part of the address they share.

### default gateway
The router that your PC sends everything to that's meant for another network.

### DHCP
The service that gives a device its IP address and network settings when it joins. It stands for Dynamic Host Configuration Protocol.

### DNS
The internet's address book: it finds the IP address that belongs to a name like example.com. It stands for Domain Name System.

### domain name
A name on the internet that somebody registered, like example.com. The owner can put more parts in front, like shop.example.com, so read a name from the right.

### port
A number that says which program on a computer the data is for. Websites use 443. If the IP address is a building, the port is a door.

### protocol
An agreed way for programs to talk to each other: who says what, and when. HTTP and DNS are protocols.

### TCP and UDP
Two ways to send data over a network. TCP checks that everything arrives, and sends lost parts again; UDP just sends, which is faster.

### URL
The full address of something on the web, like https://shop.example.com/cart. It has a protocol, a host and a path.

### HTTP
The protocol that browsers and web servers speak: a request, and then a response. It stands for Hypertext Transfer Protocol.

### header
An extra line of information that goes with a web request or response, like the kind of content.

### status code
The number that says how a web request went. 200 is OK, 404 means there's no such page, and codes starting with 5 are problems on the server.

### cache
A copy that's kept for a while, so it doesn't have to be fetched again. It's also why you sometimes see an old version of a page.

### firewall
A guard that allows or blocks network traffic, by rules about addresses and ports. Windows has one, and so does your router.

## Security

### asset
Something worth protecting: data, a computer, money, or a good reputation.

### CIA
Confidentiality, integrity and availability, the three things security protects: only the right people can read it, it's still right, and people can use it when they need it.

### threat
Someone or something that could cause harm: a criminal group, a careless mistake, a fire.

### vulnerability
A weak spot that can be used to cause harm, like a program with a security hole, or a door that doesn't lock.

### exploit
The trick or tool that uses a [vulnerability](#vulnerability) to get in or do damage.

### risk
How likely it is that something bad happens, together with how bad it would be. Often written as a score: likelihood × impact.

### control
Anything that makes a [risk](#risk) smaller: a lock, an update, an alarm, a backup, a rule. Also called a mitigation or a safeguard.

### attack surface
All the places where somebody could try to get in: open ports, programs, accounts, devices and people. Fewer is better.

### defense in depth
Several different layers of protection, so that one failure isn't a disaster.

### authentication
Proving who you are, for example with a password or a fingerprint. It comes before [authorization](#authorization).

### authorization
What you may do once the system knows who you are, for example read a file but not change it.

### encoding
Writing data in another form, like Base64, so it can be sent or stored. Anybody can turn it back, so it keeps nothing secret.

### hash
A short fingerprint of data, made by a function like SHA-256. The same data always gives the same hash, and you can't get the data back from it.

### salt
A random text that is added to a password before hashing it, so two people with the same password get different hashes.

### multi-factor authentication (MFA)
Proving who you are in two or more different ways: something you know (a password), have (a phone, a security key) or are (a fingerprint).

### password manager
A program that makes and remembers a different, long password for every site. You only remember one.

### phishing
A fake message that tries to get your password, your money or a click. It often pretends to be a bank, a boss or a delivery service.

### social engineering
Tricking people instead of computers, for example by pretending to be a colleague in a hurry. [Phishing](#phishing) is one kind.

### backup
A separate copy of your files that you can go back to. The 3-2-1 rule: 3 copies, on 2 kinds of storage, 1 of them somewhere else.

### ransomware
Malware that encrypts your files and asks for money to give them back.

### event
One thing that happened, written as one line in a [log file](#log-file).

### incident
Something that harms security or is about to, such as a stolen account, malware or a lost laptop.

### incident response
The planned way to deal with an [incident](#incident): prepare, detect, contain, remove the cause, recover, learn.

### containment
Stopping an [incident](#incident) from getting worse, for example by taking an infected computer off the network.

### scope
The list of what a security tester may test, when and how. Everything that isn't on it is forbidden.

### responsible disclosure
Telling the owner about a weak spot privately and giving them time to fix it, before anybody else hears about it.

### encryption
Scrambling data so that only somebody with the right key can read it.

### key (encryption)
The secret that locks and unlocks [encrypted](#encryption) data. Whoever has the key can read the data.

### HTTPS
HTTP inside an encrypted connection, so nobody in between can read or change it. It doesn't mean that the site itself is honest.

### certificate
A digital ID card that ties a website's name to its encryption key, signed by an authority that your browser trusts.

### brute-force attack
Trying many passwords, usually with a program, until one works. In a log it looks like many failed logins on one account in a short time.

### password spraying
Trying one common password on many different accounts. Each account fails only once or twice, so it's easy to miss.

### patch
An update that fixes a problem in a program, often a security hole. "Patching" means installing them.

### lookalike domain
A name that's made to look like another one, with a typo, an extra word, or a letter from another alphabet.

### defang
To write a dangerous link so that nobody can click it by accident: `hxxps://bad[.]example`.

### email headers
The technical lines above a mail: who it says it's from, where an answer goes, and what the mail server checked.

### macro
A small program inside a document, for example in a `.docm` or `.xlsm` file. Attackers use them, so don't enable them in a file you didn't expect.

### passphrase
A password made of several words that were picked by chance. Long, and still easy to remember.

### credential stuffing
Trying names and passwords that leaked from one website on many other ones. It works when people use a password twice.

### self-signed certificate
A [certificate](#certificate) that was signed by its own maker, so nobody else vouches for it. Normal on your own router, and not on a public website.

### baseline
A record of how things are when all is well, for example a list of [hashes](#hash), to compare with later.

### permission
What an account may do with a file or folder: read it, change it, delete it, or give rights to others.

### group
A set of accounts that get rights together, so you don't have to give them to each person.

### false alarm
Something that looks like an attack and isn't, like a program that keeps using an old password.

### developer tools
A part of every browser that shows what a page does behind the screen. Open it with `F12`.

### beacon
A program that reports to its owner again and again, at fixed times. Malware does it, and some normal programs do too.

### CVE
The public number of one security hole, like CVE-2026-12345, so everybody knows which one is meant.

### CVSS score
How bad a security hole is by itself, from 0 to 10. It doesn't say how important it is for *you*.

### UTC
The world's standard time. It has no summer time, and it's the same everywhere, so logs from different places can be compared.

## Cryptography

### cipher
A method to encrypt and decrypt, like Caesar's shift, RSA or [AES](#aes).

### plaintext and ciphertext
The readable text before encryption, and the scrambled text after it.

### remainder (mod)
What's left after you take away as many whole rounds as you can: 17 mod 5 is 2, because 15 is three rounds of 5. It's how a clock counts.

### frequency analysis
Breaking a [cipher](#cipher) by counting how often each letter (or block) appears.

### bit
One 0 or 1, the smallest piece of data. Eight bits together are a byte.

### XOR
Comparing two bits: the same gives 0, different gives 1. Doing it twice with the same key gives back what you had.

### one-time pad
[XOR](#xor) with a random key that is as long as the message, secret, and used only once. It can't be broken, but the key is hard to deliver.

### key exchange
A way for two sides to end up with the same secret key, over a line that others can listen to. Diffie–Hellman is the best known.

### prime number
A number above 1 that can only be divided by 1 and by itself: 2, 3, 5, 7, 11, 13 ...

### public key and private key
A pair of keys that belong together. Everybody may use the public one to lock a message, and only the private one opens it.

### factoring
Finding the [primes](#prime-number) that were multiplied to make a number. It's easy for small numbers, and nobody can do it for very big ones.

### padding
Extra data that's added to a message before it's encrypted. In RSA it's random, so that the same message never gives the same result twice.

### block cipher
A [cipher](#cipher) that cuts the data into blocks of the same size, and encrypts them one by one. DES and AES are block ciphers.

### round
A small set of steps that a [block cipher](#block-cipher) repeats, each time with another piece of the key.

### S-box
A table in a cipher that replaces a few bits with other bits, in a way that can't be undone with simple arithmetic.

### DES
A block cipher that was the standard from 1977. Its key of 56 bits is too short: a computer can try them all.

### AES
The block cipher that almost everything uses today, with keys of 128, 192 or 256 bits. Everybody may know how it works. Only the key is secret.

### block mode (ECB, CBC)
How a block cipher goes from one block to the next. ECB encrypts every block by itself, so patterns stay visible. CBC mixes each block with the one before it.

### collision
Two different things that happen to give the same result, like two people with the same birthday, or two encrypted blocks that are equal.

## Git and GitHub

### Git
A program that records the history of a folder: every saved version of every file, who changed it and why. Course6 teaches it properly.

### repository
A folder that Git is tracking, together with its whole history. Short form: **repo**. This course is a repo.

### commit
A saved snapshot of the repo, with a short message saying what changed. "To commit" is to make one.

### GitHub
A website that stores Git repos online, so you can back them up, share them, and run automatic checks on them.

### GitHub Desktop
A GitHub app with buttons for the common Git actions (clone, commit, push, pull). You'll use it first, before typing Git commands.

### fork
Your own copy of someone else's repo on GitHub. You work in your fork; the original stays untouched.

### clone
Downloading a repo from GitHub to your computer, with its history, so you can work on it.

### push
Sending your new commits from your computer up to GitHub.

### pull
Bringing new commits down from GitHub to your computer.

### upstream
The original repo your fork was copied from (here: `meltingscales/MiloCyberCourse`). New course material appears there first.

### merge conflict
When the same lines of a file were changed in two places and Git can't tell which version to keep, so it asks you.
See [Getting updates](../../guide/GETTING-UPDATES.md).

## How this course works

### lesson
One small topic: read the explanation, try the demo, practise, then do a graded exercise. Older material calls lessons **items**.

### skeleton
A file the course gives you that is partly written, with gaps for you to fill in.

### FILLMEIN
The marker for a gap you need to fill in. While a file still contains `FILLMEIN`, the grader counts that lesson as **TODO**, not as wrong.

### grader
The program that checks your work and prints the results table. It runs your code on test inputs and compares the results with the [reference solution](#reference-solution).
See [Checking your work](../../guide/CHECKING-YOUR-WORK.md).

### reference solution
A finished, correct answer to a lesson, kept in a separate repo (`MiloCyberCourse-solutions`). The grader compares your results with it.
Please don't read it: working it out yourself is where the learning happens.

### pytest
The testing tool the grader is built on. You run the grader with `py check.py` (a shortcut for `py -m pytest`) in the terminal.

### CI
"Continuous integration": checks that run automatically on GitHub every time you push. Here, CI runs the grader; the results are under your fork's **Actions** tab.

### bootstrap script
A script in `scripts/` that installs all the tools this course needs in one go.

### mentor checkpoint
A planned stop where you go over what you've learned with your mentor before moving on.

### parked course
An older course that still works and is graded, but is being reorganised into the new beginner path. Folder names start with `course9`.

### track
Optional advanced material for after the beginner path, like computer architecture or C. Folder names start with `track`.
