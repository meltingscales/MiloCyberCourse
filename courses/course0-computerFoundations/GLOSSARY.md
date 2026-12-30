# Glossary

[README](../../README.md) › [Start here](../../guide/START-HERE.md) › **Glossary**

Plain-language meanings for the technical words this course uses. You don't need to memorize this page.
When a word confuses you, look it up here. If it isn't here, tell your mentor so we can add it.

Words are grouped by topic. Each lesson's "New words" section adds its words here.
Under a meaning you'll find an example where that helps, related words, and the lesson that teaches it.

---

## Computers and files

### operating system
The main program that runs the computer and shares it between all the other programs: Windows, macOS, Linux, Android.
It starts programs, manages files, and talks to the hardware (screen, keyboard, disk, network) for them. Short form: **OS**.

*See also:* [program](#program), [process](#process).  *Lesson:* [0a](0a_operating_system/README.md).

### program
A file the computer can run, as opposed to a file it just stores. Also called an **application** or **app**.
Word is a program, and a `.docx` you write with it is a file. Some programs (like the ones you'll write) are plain text that another program runs: see [interpreter](#interpreter).

*Example:* `notepad.exe` is a program; `shopping.txt` is a file that you open with it.  *See also:* [process](#process), [file](#file).  *Lesson:* [0a](0a_operating_system/README.md).

### file
A named chunk of data saved on a disk: a document, a photo, a program, a spreadsheet.

*See also:* [folder](#folder), [file extension](#file-extension).  *Lesson:* [0a](0a_operating_system/README.md).

### folder
A container for files and other folders. Programmers usually call it a **directory**. Same thing.

*Example:* `Documents` is a folder, and it can have a folder `letters` inside it.  *See also:* [file](#file), [path](#path).  *Lesson:* [0b](0b_files_and_extensions/README.md).

### file extension
The end of a file name after the last dot, like `.txt`, `.py`, `.xlsx`. It hints at what kind of file it is and which program opens it.
Windows hides extensions by default; turning them on (File Explorer → View → File name extensions) helps a lot in this course.

*Example:* `invoice.pdf.exe` ends in `.exe`, so it's a program and not a document.  *See also:* [file](#file), [program](#program).  *Lesson:* [0b](0b_files_and_extensions/README.md).

### path
The address of a file or folder: the list of folders you go through to reach it,
like `C:\Users\milo\Documents\notes.txt` (Windows) or `/home/milo/notes.txt` (Linux and macOS).
A **relative path** like `courses\README.md` starts from the folder you are in now instead of from the top.

*See also:* [current folder](#current-folder), [home folder](#home-folder).  *Lesson:* [1c](../course1-terminal/1c_paths/README.md).

### process
A program that is running right now. Open Notepad twice and you have one program but two processes. Task Manager lists them.

*See also:* [program](#program), [PID](#pid).  *Lesson:* [0d](0d_processes/README.md).

### administrator
A user account that is allowed to change the whole computer: install programs for everyone, change system settings.
Windows asks "Do you want to allow this app to make changes?" when something needs administrator rights.
On Linux, the same idea is **root**, and `sudo` runs one command as root. Short form: **admin**.

*Example:* Installing a program for everybody needs one. Writing a letter doesn't.  *See also:* [least privilege](#least-privilege), [permission](#permission).  *Lesson:* [0e](0e_users_and_admin/README.md).

### local and remote
**Local** means on this computer: files on its own disk, programs running on it. **Remote** means on another computer
(a **server**) that you reach over a network or the internet: a website, your email inbox, a Google Doc.

*Example:* A photo in your Downloads folder is local. The same photo on a website is remote.  *See also:* [download vs install](#download-vs-install), [client and server](#client-and-server).  *Lesson:* [0c](0c_local_and_remote/README.md).

### PID
"Process ID": the number the operating system gives each running [process](#process) so it can tell them apart.
Task Manager's Details tab and the `tasklist` command show it.

*Example:* Two Notepad windows can be 2204 and 5316.  *See also:* [process](#process).  *Lesson:* [0d](0d_processes/README.md).

### least privilege
A core security idea: give every person and every program only the access it needs to do its job, and no more.
Then a mistake or a piece of malware can only do limited damage.

*Example:* The intern can read the calendar, and can't change it.  *See also:* [administrator](#administrator), [permission](#permission).  *Lesson:* [0e](0e_users_and_admin/README.md).

### home folder
Your own folder on the computer, where Documents, Downloads and Desktop live: `C:\Users\<name>` on Windows,
`/home/<name>` on Linux. In PowerShell, Git Bash and Linux, `~` is short for it.

*See also:* [path](#path), [folder](#folder).  *Lesson:* [1c](../course1-terminal/1c_paths/README.md).

### download vs install
**Downloading** copies a file onto your computer. **Installing** runs an installer that puts a program in place so it can be used,
often adding it to the Start menu and the [PATH](#path-environment-variable).

*Example:* `setup.exe` in your Downloads folder is downloaded. The program is installed after you run it.  *See also:* [local and remote](#local-and-remote), [file](#file).  *Lesson:* [0c](0c_local_and_remote/README.md).

## The terminal

### terminal
A window where you control the computer by typing commands instead of clicking. On Windows it's usually **Windows Terminal** or **PowerShell**.

*See also:* [shell](#shell), [prompt](#prompt).  *Lesson:* [1a](../course1-terminal/1a_meet_the_terminal/README.md).

### shell
The program inside the terminal that reads your commands and runs them. PowerShell, Command Prompt (`cmd`), Bash and Zsh are shells.

*See also:* [terminal](#terminal), [command](#command).  *Lesson:* [1a](../course1-terminal/1a_meet_the_terminal/README.md).

### WSL
"Windows Subsystem for Linux": a real Linux system (usually Ubuntu) running inside Windows, in its own terminal window.
Your Windows `C:` drive appears inside it as `/mnt/c`. The C track (trackB-C) uses it to compile and grade C programs.

*See also:* [shell](#shell), [operating system](#operating-system).  *Lesson:* [1g](../course1-terminal/1g_shells/README.md).

### command
One instruction you type into the shell, like `cd courses` or `python add.py`. The first word is the program to run;
the rest are its **arguments** (what to run it on, and how).

*See also:* [argument](#argument), [shell](#shell).  *Lesson:* [1a](../course1-terminal/1a_meet_the_terminal/README.md).

### argument
An extra word after a [command](#command) that tells it what to work on or how. In `py add.py --verbose`, `add.py` and
`--verbose` are the two arguments. Arguments starting with `-` or `--` are often called **options** or **flags**.

*See also:* [command](#command).  *Lesson:* [1a](../course1-terminal/1a_meet_the_terminal/README.md).

### prompt
The text the shell shows when it's waiting for you, like `PS C:\Users\milo>`. It usually shows the [current folder](#current-folder).

*See also:* [shell](#shell), [current folder](#current-folder).  *Lesson:* [1a](../course1-terminal/1a_meet_the_terminal/README.md).

### current folder
The folder the shell is "in" right now. Commands look for files there first, which is why a command can work in one folder and fail in another.
Also called the **working directory**. `pwd` prints it, and `cd` changes it.

*Example:* If the prompt is `PS C:\Users\milo>`, the current folder is `C:\Users\milo`.  *See also:* [path](#path), [prompt](#prompt).  *Lesson:* [1b](../course1-terminal/1b_look_around/README.md).

### PATH (environment variable)
A list of folders the shell searches when you type a program's name. "command not found" (or "is not recognized") usually means the
program isn't installed, or its folder isn't on the PATH yet. Closing and reopening the terminal after an install often fixes it.

*See also:* [command](#command), [current folder](#current-folder).  *Lesson:* [1f](../course1-terminal/1f_path/README.md).

## Writing and running code

### source code
The text of a program, written by a person in a programming language like Python or C. It's saved in ordinary text files (`.py`, `.c`).

*See also:* [program](#program), [interpreter](#interpreter).  *Lesson:* [4a](../course4-devEnvironment/4a_source_code/README.md).

### comment
A note inside code for people to read; the computer skips it. In Python and PowerShell, everything after a `#` on a line is a comment.

*Example:* `# ask for a name` explains the next line, and doesn't do anything.  *See also:* [source code](#source-code).  *Lesson:* [4a](../course4-devEnvironment/4a_source_code/README.md).

### code editor
A text editor made for source code: it colors the code, numbers the lines, and can run programs. This course uses **VS Code** (or Zed).

*See also:* [source code](#source-code), [debugger](#debugger).  *Lesson:* [4b](../course4-devEnvironment/4b_vs_code/README.md).

### Python
The main programming language in this course. Python files end in `.py`.

*Example:* `print("hello")` is a whole Python program.  *See also:* [interpreter](#interpreter), [source code](#source-code).  *Lesson:* [5a](../course5-pythonFromZero/5a_print/README.md).

### interpreter
A program that reads source code and runs it line by line. `python add.py` asks the Python interpreter to run `add.py`.
If you have more than one Python installed, the editor has to be told which interpreter to use.

*See also:* [source code](#source-code), [compiler](#compiler).  *Lesson:* [1e](../course1-terminal/1e_run_programs/README.md).

### compiler
A program that translates source code into a program file the computer can run directly, *before* it runs.
C uses a compiler (`gcc`); Python uses an [interpreter](#interpreter) instead.

*Example:* `gcc` turns `hello.c` into a program that you can start.  *See also:* [interpreter](#interpreter), [source code](#source-code).  *Lesson:* [B1a](../trackB-C/1a_from_python/README.md).

### REPL
"Read, evaluate, print, loop": an interactive mode where you type one line of code and immediately see the result. Type `python` in a terminal to start one, and `exit()` to leave.

*See also:* [interpreter](#interpreter), [Python](#python).  *Lesson:* [5b](../course5-pythonFromZero/5b_numbers_and_text/README.md).

### error message
What a program prints when something goes wrong. It's information, not a disaster. The last line usually says *what* went wrong,
and the lines above say *where* (file name and line number). Read it from the bottom up.

*Example:* `FileNotFoundError: No such file or directory: 'list.txt'`  *See also:* [syntax error](#syntax-error), [bug](#bug).  *Lesson:* [0f](0f_reading_errors/README.md).

### syntax error
The code isn't valid Python, so it can't run at all: a missing `)`, a missing `:`, wrong indentation. The error points at the line where Python got confused (the real mistake is often just before it).

*Example:* `if x > 3` without the `:` at the end.  *See also:* [error message](#error-message), [bug](#bug).  *Lesson:* [0f](0f_reading_errors/README.md).

### bug
A mistake that makes a program do the wrong thing. **Debugging** is finding and fixing it.

*Example:* A shop that adds the discount in place of taking it off.  *See also:* [debugger](#debugger), [error message](#error-message).  *Lesson:* [4h](../course4-devEnvironment/4h_debugger/README.md).

### debugger
A tool that runs your program one line at a time and shows the value of every variable as it goes. In VS Code, press `F5`.

*See also:* [bug](#bug), [code editor](#code-editor).  *Lesson:* [4h](../course4-devEnvironment/4h_debugger/README.md).

### package
Code someone else wrote that you can install and use, like `pytest` or `pandas`. **pip** is the program that installs Python packages.

*See also:* [virtual environment](#virtual-environment), [Python](#python).  *Lesson:* [4f](../course4-devEnvironment/4f_setup_check/README.md).

### virtual environment
A private folder of Python packages for one project, so projects don't fight over package versions. Usually called `.venv`.
"Activating" it makes the terminal use that folder's Python and packages.

*See also:* [package](#package).  *Lesson:* [4f](../course4-devEnvironment/4f_setup_check/README.md).

## Scripts and data

### script
A text file of commands that runs them all, top to bottom, when you run the file. PowerShell scripts end in `.ps1`.
Anything you can type in the terminal can go in a script, so you can repeat a job with one command.

*Example:* `tidy.ps1` puts every file from Downloads in the right folder.  *See also:* [cmdlet](#cmdlet), [source code](#source-code).  *Lesson:* [F1](../trackF-powershell/F1_first_script/README.md).

### execution policy
A Windows PowerShell setting that decides which scripts may run. It's a seatbelt against running a script by accident,
not a security wall: anyone can run PowerShell commands by typing them. trackF's first lesson sets it to `RemoteSigned`.

*See also:* [script](#script).  *Lesson:* [F1](../trackF-powershell/F1_first_script/README.md).

### cmdlet
A PowerShell command, named *verb-noun*: `Get-ChildItem`, `Sort-Object`, `Export-Csv`. Said "command-let".

*See also:* [command](#command), [pipeline](#pipeline).  *Lesson:* [F2](../trackF-powershell/F2_pipeline/README.md).

### variable
A name that holds a value so you can use it later. In PowerShell it starts with `$`: `$name = "Milo"`, then `"Hello $name"`. In Python it doesn't: `name = "Milo"`.

*See also:* [object](#object), [string](#string).  *Lesson:* [F1](../trackF-powershell/F1_first_script/README.md), [5c](../course5-pythonFromZero/5c_variables/README.md).

### object
One thing in a program, together with the facts it knows about itself (and often things it can do). PowerShell commands pass objects, not plain text: a file object knows its `Name`, its
`Length` (size), its `Extension` and more.

*See also:* [property](#property), [pipeline](#pipeline), [class](#class).  *Lesson:* [F2](../trackF-powershell/F2_pipeline/README.md), and in Python [C1a](../trackC-dataStructures/1a_classes/README.md).

### property
One fact stored in an [object](#object), read with a dot: `$file.Name`, `$file.Length`. In a spreadsheet, a property is a column.

*See also:* [object](#object).  *Lesson:* [F2](../trackF-powershell/F2_pipeline/README.md).

### pipeline
Commands joined with `|`: each one hands its output to the next, like stations on an assembly line.
`Get-ChildItem | Sort-Object Length` means "list the files, then sort them by size".

*Example:* `Get-ChildItem | Sort-Object Length` lists files, smallest first.  *See also:* [cmdlet](#cmdlet), [object](#object).  *Lesson:* [F2](../trackF-powershell/F2_pipeline/README.md).

### loop
Code that repeats for each item in a list: `foreach ($file in $files) { ... }` runs the part in `{ }` once per file.
In Python: `for file in files:`, and the indented lines below it are repeated.

*See also:* [condition](#condition), [variable](#variable).  *Lesson:* [F3](../trackF-powershell/F3_tidy_downloads/README.md), [5j](../course5-pythonFromZero/5j_for_loops/README.md).

### condition
A question with a yes/no answer that decides what code runs: `if ($size -gt 100) { ... } else { ... }`.
`-gt` means "greater than", `-lt` "less than", `-eq` "equal". (That's PowerShell. Python writes `if size > 100:`.)

*See also:* [loop](#loop), [function](#function).  *Lesson:* [F3](../trackF-powershell/F3_tidy_downloads/README.md), [5h](../course5-pythonFromZero/5h_if_else/README.md).

### function
A named, reusable piece of a script. You write it once and call it by name, like a cmdlet you made yourself.

*See also:* [script](#script), [variable](#variable).  *Lesson:* [F8](../trackF-powershell/F8_convert_all/README.md).

### CSV
"Comma-separated values": a spreadsheet saved as plain text, one row per line, columns split by commas.
Excel opens it. Every value in a CSV is text, even numbers, until a program converts them.

*Example:* `name,city` on the first line, and `Kim,Oslo` on the next.  *See also:* [file](#file), [table, row and column](#table-row-and-column).  *Lesson:* [F4](../trackF-powershell/F4_csv_filter/README.md).

### log file
A text file where a program writes down what happened, one event per line, with the time. Security work reads a lot of logs.

*Example:* `2026-12-14 08:31:05 login failed kim`  *See also:* [event](#event), [UTC](#utc).  *Lesson:* [3j](../course3-securityFoundations/3j_logs/README.md).

### zip file
A single file that packs several files together, usually compressed. Some file types are zip files in disguise:
`.docx`, `.xlsx` and `.pptx` are zips of XML files.

*See also:* [file](#file), [XML](#xml).  *Lesson:* [F7](../trackF-powershell/F7_docx_to_text/README.md).

### XML
A text format that nests named pieces inside each other with tags, like `<p>text</p>`. Word keeps a document's text in XML.

*See also:* [zip file](#zip-file), [Markdown](#markdown).  *Lesson:* [F7](../trackF-powershell/F7_docx_to_text/README.md).

### Markdown
A way to format plain text: `# Title` is a heading, a blank line starts a new paragraph. This course's README pages are Markdown (`.md`).

*See also:* [file](#file).  *Lesson:* [F8](../trackF-powershell/F8_convert_all/README.md).

## Databases

### database
An organized collection of tables that programs can search quickly. Behind most websites, shops and security tools there's one.

*See also:* [SQL](#sql), [table, row and column](#table-row-and-column).  *Lesson:* [G1](../trackG-sql/G1_select/README.md).

### table, row and column
A table holds one kind of thing, like one sheet of a spreadsheet. A **row** is one of those things; a **column** is one fact about every one of them.

*Example:* In a table of customers, a row is one customer, and a column is `city`.  *See also:* [database](#database), [key](#key).  *Lesson:* [G1](../trackG-sql/G1_select/README.md).

### SQL
The language for asking a database questions ("S-Q-L" or "sequel"). One question is called a **query**.

*Example:* `SELECT name FROM customers;` asks for all names.  *See also:* [database](#database), [table, row and column](#table-row-and-column).  *Lesson:* [G1](../trackG-sql/G1_select/README.md).

### NULL
A database's way of saying "no value here": unknown or missing. It isn't zero or empty text, and nothing is *equal* to it, so you test with `IS NULL`.

*Example:* A customer who never gave a phone number.  *See also:* [table, row and column](#table-row-and-column), [LEFT JOIN](#left-join).  *Lesson:* [G2](../trackG-sql/G2_where_order/README.md).

### GROUP BY
The part of a query that puts rows with the same value together, to get one result row per group. Like a pivot table in Excel.

*Example:* `SELECT city, COUNT(*) FROM customers GROUP BY city;` counts customers per city.  *See also:* [SQL](#sql), [table, row and column](#table-row-and-column).  *Lesson:* [G3](../trackG-sql/G3_group/README.md).

### key
A column that identifies rows. A **primary key** (often `id`) is different for every row. A **foreign key** holds the primary key of a row in another table, so it points at that row.
Not the same as an SSH key or an encryption key.

*See also:* [JOIN](#join), [table, row and column](#table-row-and-column).  *Lesson:* [G4](../trackG-sql/G4_join/README.md).

### JOIN
Combine the rows of two tables that belong together, usually a foreign key with the primary key it points at. Rows without a match are left out.

*Example:* Each repair, next to the name of the car's owner.  *See also:* [key](#key), [LEFT JOIN](#left-join).  *Lesson:* [G4](../trackG-sql/G4_join/README.md).

### LEFT JOIN
A JOIN that keeps every row of the first table. Where the second table has no match, its columns are NULL.

*Example:* All customers, also the ones without a repair.  *See also:* [JOIN](#join), [NULL](#null).  *Lesson:* [G5](../trackG-sql/G5_left_join/README.md).

### CROSS JOIN
Pair every row of one table with every row of another: 3 computers and 2 patches give 6 rows. Useful to list everything that *should* exist.

*See also:* [JOIN](#join).  *Lesson:* [G11](../trackG-sql/G11_patches/README.md).

### CTE (WITH)
A named step at the start of a query (`WITH name AS (...)`), which the rest of the query can use like a table. CTE stands for "common table expression". Nothing is saved.

*See also:* [SQL](#sql).  *Lesson:* [G9](../trackG-sql/G9_fishery/README.md).

### string
A programmer's word for a piece of text.

*Example:* `"Milo"` and `"42"` are both strings.  *See also:* [data type](#data-type), [variable](#variable).  *Lesson:* [G6](../trackG-sql/G6_text/README.md), [5a](../course5-pythonFromZero/5a_print/README.md).

### data type
What kind of value something is, like a whole number, a decimal number or text. The text "10" and the number 10 are different types.

*See also:* [string](#string), [cast](#cast).  *Lesson:* [G7](../trackG-sql/G7_casts/README.md), [5b](../course5-pythonFromZero/5b_numbers_and_text/README.md).

### cast
Turn a value into another data type, like the text "10" into the number 10.

*Example:* `CAST('10' AS INTEGER)`  *See also:* [data type](#data-type), [string](#string).  *Lesson:* [G7](../trackG-sql/G7_casts/README.md), [5f](../course5-pythonFromZero/5f_converting/README.md).

## Networks

### network
Computers that can send data to each other. A **local network** (LAN) is one place, like your home; the internet connects millions of networks.

*See also:* [router](#router), [IP address](#ip-address).  *Lesson:* [2a](../course2-networks/2a_what_is_a_network/README.md).

### client and server
Two roles in a conversation: the client asks, the server waits for requests and answers them. Your browser is a client. The same computer can be both.

*See also:* [network](#network), [port](#port).  *Lesson:* [2a](../course2-networks/2a_what_is_a_network/README.md).

### router
The device that connects one network to another, like your home network to the internet. (A **switch** connects devices inside one network.)

*See also:* [default gateway](#default-gateway), [network](#network).  *Lesson:* [2a](../course2-networks/2a_what_is_a_network/README.md).

### IP address
The number that data is sent to on a network, like 192.168.1.23. IP stands for Internet Protocol.

*See also:* [private address](#private-address), [DNS](#dns).  *Lesson:* [2b](../course2-networks/2b_ip_addresses/README.md).

### private address
An IP address that only works inside a local network. It starts with 10, with 192.168, or with 172.16 up to 172.31. Other addresses are nearly all public.

*Example:* 192.168.1.23 is private, and 203.0.113.9 isn't.  *See also:* [IP address](#ip-address), [router](#router).  *Lesson:* [2b](../course2-networks/2b_ip_addresses/README.md).

### localhost
This computer itself: 127.0.0.1. Data sent there never leaves your PC.

*Example:* `http://127.0.0.1:8080` opens a server that runs on your own PC.  *See also:* [IP address](#ip-address), [port](#port).  *Lesson:* [2b](../course2-networks/2b_ip_addresses/README.md).

### subnet
A network, seen as a group of addresses that belong together. The **subnet mask** (255.255.255.0, or /24) says which part of the address they share.

*Example:* With 255.255.255.0, the addresses 192.168.1.5 and 192.168.1.9 are in the same subnet.  *See also:* [IP address](#ip-address), [default gateway](#default-gateway).  *Lesson:* [2c](../course2-networks/2c_same_network/README.md).

### default gateway
The router that your PC sends everything to that's meant for another network.

*Example:* At home it's often 192.168.1.1.  *See also:* [router](#router), [subnet](#subnet).  *Lesson:* [2c](../course2-networks/2c_same_network/README.md).

### DHCP
The service that gives a device its IP address and network settings when it joins. It stands for Dynamic Host Configuration Protocol.

*Example:* Your phone gets an address by itself when it joins the Wi-Fi.  *See also:* [IP address](#ip-address), [default gateway](#default-gateway).  *Lesson:* [2c](../course2-networks/2c_same_network/README.md).

### DNS
The internet's address book: it finds the IP address that belongs to a name like example.com. It stands for Domain Name System.

*Example:* `nslookup example.com` asks it a question.  *See also:* [domain name](#domain-name), [IP address](#ip-address).  *Lesson:* [2d](../course2-networks/2d_dns/README.md).

### domain name
A name on the internet that somebody registered, like example.com. The owner can put more parts in front, like shop.example.com, so read a name from the right.

*Example:* `microsoft.com.help.example` belongs to the owner of `help.example`.  *See also:* [DNS](#dns), [URL](#url).  *Lesson:* [2d](../course2-networks/2d_dns/README.md).

### port
A number that says which program on a computer the data is for. Websites use 443. If the IP address is a building, the port is a door.

*See also:* [TCP and UDP](#tcp-and-udp), [firewall](#firewall).  *Lesson:* [2e](../course2-networks/2e_ports/README.md).

### protocol
An agreed way for programs to talk to each other: who says what, and when. HTTP and DNS are protocols.

*See also:* [HTTP](#http), [TCP and UDP](#tcp-and-udp).  *Lesson:* [2e](../course2-networks/2e_ports/README.md).

### TCP and UDP
Two ways to send data over a network. TCP checks that everything arrives, and sends lost parts again; UDP just sends, which is faster.

*Example:* A web page uses TCP. A video call often uses UDP, because a lost bit of sound isn't worth waiting for.  *See also:* [port](#port), [protocol](#protocol).  *Lesson:* [2e](../course2-networks/2e_ports/README.md).

### URL
The full address of something on the web, like https://shop.example.com/cart. It has a protocol, a host and a path.

*See also:* [domain name](#domain-name), [HTTP](#http).  *Lesson:* [2f](../course2-networks/2f_http/README.md).

### HTTP
The protocol that browsers and web servers speak: a request, and then a response. It stands for Hypertext Transfer Protocol.

*Example:* `GET /menu` asks for the page "menu".  *See also:* [HTTPS](#https), [status code](#status-code).  *Lesson:* [2f](../course2-networks/2f_http/README.md).

### header
An extra line of information that goes with a web request or response, like the kind of content.

*Example:* `Content-Type: text/html` says that it's a web page.  *See also:* [HTTP](#http), [email headers](#email-headers).  *Lesson:* [2f](../course2-networks/2f_http/README.md).

### status code
The number that says how a web request went. 200 is OK, 404 means there's no such page, and codes starting with 5 are problems on the server.

*See also:* [HTTP](#http).  *Lesson:* [2f](../course2-networks/2f_http/README.md).

### cache
A copy that's kept for a while, so it doesn't have to be fetched again. It's also why you sometimes see an old version of a page.

*Example:* Your PC remembers for a few minutes which address belongs to a name.  *See also:* [DNS](#dns), [HTTP](#http).  *Lesson:* [2i](../course2-networks/2i_open_a_website/README.md).

### firewall
A guard that allows or blocks network traffic, by rules about addresses and ports. Windows has one, and so does your router.

*Example:* "Allow port 443 from anywhere, and block the rest."  *See also:* [port](#port), [control](#control).  *Lesson:* [2h](../course2-networks/2h_firewalls/README.md).

### network name (SSID)
The name of a Wi-Fi network, as you see it in the list on your phone. It proves nothing: anybody can give their own network the same name.

*Example:* `CafeLuna`  *See also:* [evil twin](#evil-twin), [router](#router).  *Lesson:* [2l](../course2-networks/2l_wifi/README.md).

### WPA2 and WPA3
The two good ways to protect a Wi-Fi network: they encrypt what goes through the air, and only let in who knows the password. WPA3 is newer, and harder to guess.

*Example:* An older router that offers only WPA2 is fine with a long password.  *See also:* [encryption](#encryption), [passphrase](#passphrase).  *Lesson:* [2l](../course2-networks/2l_wifi/README.md).

### guest network
A second Wi-Fi network on the same router, for visitors and cheap devices. They get internet, but normally can't reach your own devices.

*See also:* [router](#router), [subnet](#subnet).  *Lesson:* [2l](../course2-networks/2l_wifi/README.md).

### evil twin
A false Wi-Fi network with the name of a real one, so that devices join it by mistake. Everything they send then passes through the attacker.

*Example:* A second "CafeLuna" without a password, next to the café's real one.  *See also:* [network name (SSID)](#network-name-ssid), [HTTPS](#https).  *Lesson:* [2l](../course2-networks/2l_wifi/README.md).

### slash notation (CIDR)
The short way to write a subnet mask: /24 is 255.255.255.0. A bigger number after the slash means a smaller network: each step cuts it in half.

*Example:* A /24 has 256 addresses, a /25 has 128, and a /26 has 64.  *See also:* [subnet](#subnet), [broadcast address](#broadcast-address).  *Lesson:* [2m](../course2-networks/2m_subnets/README.md).

### broadcast address
The last address of a network. What's sent there goes to every device in it, so no device can have it as its own.

*Example:* In 192.168.1.0/24, it's 192.168.1.255.  *See also:* [subnet](#subnet), [slash notation (CIDR)](#slash-notation-cidr).  *Lesson:* [2m](../course2-networks/2m_subnets/README.md).

## Security

### asset
Something worth protecting: data, a computer, money, or a good reputation.

*Example:* For a bicycle shop: the list of customers, and the webshop.  *See also:* [threat](#threat), [risk](#risk).  *Lesson:* [3a](../course3-securityFoundations/3a_what_we_protect/README.md).

### CIA
Confidentiality, integrity and availability, the three things security protects: only the right people can read it, it's still right, and people can use it when they need it.

*Example:* A changed bank account number breaks integrity, even if nobody read a secret.  *See also:* [asset](#asset), [encryption](#encryption).  *Lesson:* [3a](../course3-securityFoundations/3a_what_we_protect/README.md).

### threat
Someone or something that could cause harm: a criminal group, a careless mistake, a fire.

*See also:* [vulnerability](#vulnerability), [risk](#risk).  *Lesson:* [3b](../course3-securityFoundations/3b_risk/README.md).

### vulnerability
A weak spot that can be used to cause harm, like a program with a security hole, or a door that doesn't lock.

*See also:* [exploit](#exploit), [patch](#patch).  *Lesson:* [3b](../course3-securityFoundations/3b_risk/README.md).

### exploit
The trick or tool that uses a [vulnerability](#vulnerability) to get in or do damage.

*See also:* [vulnerability](#vulnerability), [patch](#patch).  *Lesson:* [3b](../course3-securityFoundations/3b_risk/README.md).

### risk
How likely it is that something bad happens, together with how bad it would be. Often written as a score: likelihood × impact.

*Example:* Likelihood 4 × impact 5 = 20: do something about this one first.  *See also:* [threat](#threat), [control](#control).  *Lesson:* [3b](../course3-securityFoundations/3b_risk/README.md).

### control
Anything that makes a [risk](#risk) smaller: a lock, an update, an alarm, a backup, a rule. Also called a mitigation or a safeguard.

*See also:* [risk](#risk), [defense in depth](#defense-in-depth).  *Lesson:* [3c](../course3-securityFoundations/3c_controls/README.md).

### attack surface
All the places where somebody could try to get in: open ports, programs, accounts, devices and people. Fewer is better.

*See also:* [port](#port), [control](#control).  *Lesson:* [3c](../course3-securityFoundations/3c_controls/README.md).

### defense in depth
Several different layers of protection, so that one failure isn't a disaster.

*Example:* A strong password, *and* MFA, *and* an alarm for strange logins.  *See also:* [control](#control), [multi-factor authentication (MFA)](#multi-factor-authentication-mfa).  *Lesson:* [3d](../course3-securityFoundations/3d_layers/README.md).

### authentication
Proving who you are, for example with a password or a fingerprint. It comes before [authorization](#authorization).

*See also:* [authorization](#authorization), [password manager](#password-manager).  *Lesson:* [3e](../course3-securityFoundations/3e_who_are_you/README.md).

### authorization
What you may do once the system knows who you are, for example read a file but not change it.

*See also:* [authentication](#authentication), [permission](#permission).  *Lesson:* [3e](../course3-securityFoundations/3e_who_are_you/README.md).

### encoding
Writing data in another form, like Base64, so it can be sent or stored. Anybody can turn it back, so it keeps nothing secret.

*Example:* `SGVsbG8=` is only "Hello" in Base64.  *See also:* [encryption](#encryption), [hash](#hash).  *Lesson:* [3f](../course3-securityFoundations/3f_encode_hash_encrypt/README.md).

### hash
A short fingerprint of data, made by a function like SHA-256. The same data always gives the same hash, and you can't get the data back from it.

*Example:* Change one letter of a file, and its whole hash is different.  *See also:* [salt](#salt), [baseline](#baseline).  *Lesson:* [3f](../course3-securityFoundations/3f_encode_hash_encrypt/README.md).

### salt
A random text that is added to a password before hashing it, so two people with the same password get different hashes.

*See also:* [hash](#hash), [brute-force attack](#brute-force-attack).  *Lesson:* [3g](../course3-securityFoundations/3g_passwords/README.md).

### multi-factor authentication (MFA)
Proving who you are in two or more different ways: something you know (a password), have (a phone, a security key) or are (a fingerprint).

*See also:* [authentication](#authentication), [password manager](#password-manager).  *Lesson:* [3g](../course3-securityFoundations/3g_passwords/README.md).

### password manager
A program that makes and remembers a different, long password for every site. You only remember one.

*See also:* [passphrase](#passphrase), [multi-factor authentication (MFA)](#multi-factor-authentication-mfa).  *Lesson:* [3g](../course3-securityFoundations/3g_passwords/README.md).

### phishing
A fake message that tries to get your password, your money or a click. It often pretends to be a bank, a boss or a delivery service.

*Example:* "Your parcel is waiting. Pay 1.99 within 24 hours."  *See also:* [social engineering](#social-engineering), [lookalike domain](#lookalike-domain).  *Lesson:* [3h](../course3-securityFoundations/3h_phishing/README.md).

### social engineering
Tricking people instead of computers, for example by pretending to be a colleague in a hurry. [Phishing](#phishing) is one kind.

*See also:* [phishing](#phishing).  *Lesson:* [3h](../course3-securityFoundations/3h_phishing/README.md).

### backup
A separate copy of your files that you can go back to. The 3-2-1 rule: 3 copies, on 2 kinds of storage, 1 of them somewhere else.

*See also:* [ransomware](#ransomware), [incident response](#incident-response).  *Lesson:* [3i](../course3-securityFoundations/3i_patches_and_backups/README.md).

### ransomware
Malware that encrypts your files and asks for money to give them back.

*See also:* [backup](#backup), [incident](#incident).  *Lesson:* [3i](../course3-securityFoundations/3i_patches_and_backups/README.md).

### event
One thing that happened, written as one line in a [log file](#log-file).

*Example:* "08:31:05, kim, login failed" is one event.  *See also:* [log file](#log-file), [incident](#incident).  *Lesson:* [3j](../course3-securityFoundations/3j_logs/README.md).

### incident
Something that harms security or is about to, such as a stolen account, malware or a lost laptop.

*See also:* [event](#event), [incident response](#incident-response).  *Lesson:* [3k](../course3-securityFoundations/3k_incident_response/README.md).

### incident response
The planned way to deal with an [incident](#incident): prepare, detect, contain, remove the cause, recover, learn.

*See also:* [containment](#containment), [incident](#incident).  *Lesson:* [3k](../course3-securityFoundations/3k_incident_response/README.md).

### containment
Stopping an [incident](#incident) from getting worse, for example by taking an infected computer off the network.

*See also:* [incident response](#incident-response).  *Lesson:* [3k](../course3-securityFoundations/3k_incident_response/README.md).

### scope
The list of what a security tester may test, when and how. Everything that isn't on it is forbidden.

*Example:* "Only shop.example.com, only from 1 to 5 March, and no attacks that make it slow."  *See also:* [responsible disclosure](#responsible-disclosure), [permission](#permission).  *Lesson:* [3l](../course3-securityFoundations/3l_law_and_ethics/README.md).

### responsible disclosure
Telling the owner about a weak spot privately and giving them time to fix it, before anybody else hears about it.

*See also:* [vulnerability](#vulnerability), [scope](#scope).  *Lesson:* [3l](../course3-securityFoundations/3l_law_and_ethics/README.md).

### encryption
Scrambling data so that only somebody with the right key can read it.

*See also:* [key (encryption)](#key-encryption), [hash](#hash).  *Lesson:* [2g](../course2-networks/2g_https/README.md).

### key (encryption)
The secret that locks and unlocks [encrypted](#encryption) data. Whoever has the key can read the data.

*See also:* [encryption](#encryption), [public key and private key](#public-key-and-private-key).  *Lesson:* [3f](../course3-securityFoundations/3f_encode_hash_encrypt/README.md).

### HTTPS
HTTP inside an encrypted connection, so nobody in between can read or change it. It doesn't mean that the site itself is honest.

*See also:* [certificate](#certificate), [HTTP](#http).  *Lesson:* [2g](../course2-networks/2g_https/README.md).

### certificate
A digital ID card that ties a website's name to its encryption key, signed by an authority that your browser trusts.

*Example:* Click the icon next to the address of a website to see it.  *See also:* [HTTPS](#https), [self-signed certificate](#self-signed-certificate).  *Lesson:* [2g](../course2-networks/2g_https/README.md).

### brute-force attack
Trying many passwords, usually with a program, until one works. In a log it looks like many failed logins on one account in a short time.

*See also:* [password spraying](#password-spraying), [log file](#log-file).  *Lesson:* [G10](../trackG-sql/G10_login_audit/README.md).

### password spraying
Trying one common password on many different accounts. Each account fails only once or twice, so it's easy to miss.

*Example:* `Winter2026!` tried once on every account of a company.  *See also:* [brute-force attack](#brute-force-attack), [credential stuffing](#credential-stuffing).  *Lesson:* [7g](../course7-practicalSecurity/7g_login_log/README.md).

### patch
An update that fixes a problem in a program, often a security hole. "Patching" means installing them.

*See also:* [vulnerability](#vulnerability), [CVE](#cve).  *Lesson:* [3i](../course3-securityFoundations/3i_patches_and_backups/README.md).

### lookalike domain
A name that's made to look like another one, with a typo, an extra word, or a letter from another alphabet.

*Example:* `coastbnak.example` in place of `coastbank.example`.  *See also:* [domain name](#domain-name), [phishing](#phishing).  *Lesson:* [7a](../course7-practicalSecurity/7a_links/README.md).

### defang
To write a dangerous link so that nobody can click it by accident: `hxxps://bad[.]example`.

*See also:* [URL](#url), [phishing](#phishing).  *Lesson:* [7a](../course7-practicalSecurity/7a_links/README.md).

### email headers
The technical lines above a mail: who it says it's from, where an answer goes, and what the mail server checked.

*Example:* `Reply-To: ruth@quick-post.example`, when Ruth doesn't work there.  *See also:* [phishing](#phishing), [header](#header).  *Lesson:* [7b](../course7-practicalSecurity/7b_email_headers/README.md).

### macro
A small program inside a document, for example in a `.docm` or `.xlsm` file. Attackers use them, so don't enable them in a file you didn't expect.

*See also:* [file extension](#file-extension), [phishing](#phishing).  *Lesson:* [7b](../course7-practicalSecurity/7b_email_headers/README.md).

### passphrase
A password made of several words that were picked by chance. Long, and still easy to remember.

*Example:* `lantern-otter-violin-gravel-moon` (now that it's printed here, don't use it).  *See also:* [password manager](#password-manager), [brute-force attack](#brute-force-attack).  *Lesson:* [7c](../course7-practicalSecurity/7c_passwords/README.md).

### credential stuffing
Trying names and passwords that leaked from one website on many other ones. It works when people use a password twice.

*See also:* [password spraying](#password-spraying), [password manager](#password-manager).  *Lesson:* [7c](../course7-practicalSecurity/7c_passwords/README.md).

### self-signed certificate
A [certificate](#certificate) that was signed by its own maker, so nobody else vouches for it. Normal on your own router, and not on a public website.

*See also:* [certificate](#certificate).  *Lesson:* [7d](../course7-practicalSecurity/7d_certificates/README.md).

### baseline
A record of how things are when all is well, for example a list of [hashes](#hash), to compare with later.

*See also:* [hash](#hash), [false alarm](#false-alarm).  *Lesson:* [7e](../course7-practicalSecurity/7e_did_it_change/README.md).

### permission
What an account may do with a file or folder: read it, change it, delete it, or give rights to others.

*See also:* [group](#group), [least privilege](#least-privilege).  *Lesson:* [7f](../course7-practicalSecurity/7f_permissions/README.md).

### group
A set of accounts that get rights together, so you don't have to give them to each person.

*Example:* Everybody in the group Workshop can change the planning.  *See also:* [permission](#permission), [least privilege](#least-privilege).  *Lesson:* [7f](../course7-practicalSecurity/7f_permissions/README.md).

### false alarm
Something that looks like an attack and isn't, like a program that keeps using an old password.

*See also:* [baseline](#baseline), [log file](#log-file).  *Lesson:* [7g](../course7-practicalSecurity/7g_login_log/README.md).

### developer tools
A part of every browser that shows what a page does behind the screen. Open it with `F12`.

*See also:* [HTTP](#http), [code editor](#code-editor).  *Lesson:* [7h](../course7-practicalSecurity/7h_dns_and_http/README.md).

### beacon
A program that reports to its owner again and again, at fixed times. Malware does it, and some normal programs do too.

*Example:* The same question, exactly every 60 seconds, all night.  *See also:* [DNS](#dns), [log file](#log-file).  *Lesson:* [7h](../course7-practicalSecurity/7h_dns_and_http/README.md).

### CVE
The public number of one security hole, like CVE-2026-12345, so everybody knows which one is meant.

*See also:* [CVSS score](#cvss-score), [patch](#patch).  *Lesson:* [7i](../course7-practicalSecurity/7i_updates/README.md).

### CVSS score
How bad a security hole is by itself, from 0 to 10. It doesn't say how important it is for *you*.

*Example:* A 9.8 in a program that you don't have can wait forever.  *See also:* [CVE](#cve), [risk](#risk).  *Lesson:* [7i](../course7-practicalSecurity/7i_updates/README.md).

### UTC
The world's standard time. It has no summer time, and it's the same everywhere, so logs from different places can be compared.

*Example:* 10:00 in Oslo in winter is 09:00 UTC.  *See also:* [log file](#log-file), [event](#event).  *Lesson:* [7j](../course7-practicalSecurity/7j_timeline/README.md).

### attacker (threat actor)
A person or group that does harm to computers or data, or could: criminals, insiders, activists, states, or somebody bored with a ready-made tool.

*See also:* [threat](#threat), [insider](#insider).  *Lesson:* [3o](../course3-securityFoundations/3o_who_attacks/README.md).

### insider
Somebody who already has access, like an employee or a supplier, and does harm with it. It can be on purpose, and very often it's a mistake.

*Example:* A colleague who emails the list of salaries to the wrong person.  *See also:* [least privilege](#least-privilege), [attacker (threat actor)](#attacker-threat-actor).  *Lesson:* [3o](../course3-securityFoundations/3o_who_attacks/README.md).

### zero trust
The idea that being inside a network isn't a reason to be trusted. Every person and device proves who it is, each time, and gets only what the job needs.

*See also:* [least privilege](#least-privilege), [defense in depth](#defense-in-depth), [authentication](#authentication).  *Lesson:* [3d](../course3-securityFoundations/3d_layers/README.md).

## Cryptography

### cipher
A method to encrypt and decrypt, like Caesar's shift, RSA or [AES](#aes).

*See also:* [plaintext and ciphertext](#plaintext-and-ciphertext), [key (encryption)](#key-encryption).  *Lesson:* [E2](../trackE-crypto/E2_caesar/README.md).

### plaintext and ciphertext
The readable text before encryption, and the scrambled text after it.

*Example:* With Caesar's shift of 3, the plaintext CAT gives the ciphertext FDW.  *See also:* [cipher](#cipher), [encryption](#encryption).  *Lesson:* [E2](../trackE-crypto/E2_caesar/README.md).

### remainder (mod)
What's left after you take away as many whole rounds as you can: 17 mod 5 is 2, because 15 is three rounds of 5. It's how a clock counts.

*See also:* [public key and private key](#public-key-and-private-key).  *Lesson:* [E1](../trackE-crypto/E1_clock/README.md), [5d](../course5-pythonFromZero/5d_operators/README.md).

### frequency analysis
Breaking a [cipher](#cipher) by counting how often each letter (or block) appears.

*Example:* In a long English text, the most common letter is usually E.  *See also:* [cipher](#cipher).  *Lesson:* [E2](../trackE-crypto/E2_caesar/README.md).

### bit
One 0 or 1, the smallest piece of data. Eight bits together are a byte.

*See also:* [XOR](#xor).  *Lesson:* [E3](../trackE-crypto/E3_xor/README.md).

### XOR
Comparing two bits: the same gives 0, different gives 1. Doing it twice with the same key gives back what you had.

*See also:* [bit](#bit), [one-time pad](#one-time-pad).  *Lesson:* [E3](../trackE-crypto/E3_xor/README.md).

### one-time pad
[XOR](#xor) with a random key that is as long as the message, secret, and used only once. It can't be broken, but the key is hard to deliver.

*See also:* [XOR](#xor), [key (encryption)](#key-encryption).  *Lesson:* [E3](../trackE-crypto/E3_xor/README.md).

### key exchange
A way for two sides to end up with the same secret key, over a line that others can listen to. Diffie–Hellman is the best known.

*See also:* [public key and private key](#public-key-and-private-key), [remainder (mod)](#remainder-mod).  *Lesson:* [E4](../trackE-crypto/E4_diffie_hellman/README.md).

### prime number
A number above 1 that can only be divided by 1 and by itself: 2, 3, 5, 7, 11, 13 ...

*See also:* [factoring](#factoring), [public key and private key](#public-key-and-private-key).  *Lesson:* [E5](../trackE-crypto/E5_rsa_keys/README.md).

### public key and private key
A pair of keys that belong together. Everybody may use the public one to lock a message, and only the private one opens it.

*See also:* [key exchange](#key-exchange), [factoring](#factoring).  *Lesson:* [E5](../trackE-crypto/E5_rsa_keys/README.md).

### factoring
Finding the [primes](#prime-number) that were multiplied to make a number. It's easy for small numbers, and nobody can do it for very big ones.

*Example:* 15 is 3 × 5.  *See also:* [prime number](#prime-number).  *Lesson:* [E6](../trackE-crypto/E6_rsa_use_and_break/README.md).

### padding
Extra data that's added to a message before it's encrypted. In RSA it's random, so that the same message never gives the same result twice. With a block cipher, it fills up the last block.

*See also:* [public key and private key](#public-key-and-private-key), [block mode (ECB, CBC)](#block-mode-ecb-cbc).  *Lesson:* [E6](../trackE-crypto/E6_rsa_use_and_break/README.md), [E17](../trackE-crypto/E17_padding_and_cbc/README.md).

### block cipher
A [cipher](#cipher) that cuts the data into blocks of the same size, and encrypts them one by one. DES and AES are block ciphers.

*See also:* [AES](#aes), [block mode (ECB, CBC)](#block-mode-ecb-cbc).  *Lesson:* [E7](../trackE-crypto/E7_shuffles_and_keys/README.md).

### round
A small set of steps that a [block cipher](#block-cipher) repeats, each time with another piece of the key.

*Example:* DES does 16 of them.  *See also:* [block cipher](#block-cipher), [S-box](#s-box).  *Lesson:* [E7](../trackE-crypto/E7_shuffles_and_keys/README.md).

### S-box
A table in a cipher that replaces a few bits with other bits, in a way that can't be undone with simple arithmetic.

*See also:* [round](#round), [XOR](#xor).  *Lesson:* [E8](../trackE-crypto/E8_two_rounds/README.md).

### DES
A block cipher that was the standard from 1977. Its key of 56 bits is too short: a computer can try them all.

*See also:* [AES](#aes), [brute-force attack](#brute-force-attack).  *Lesson:* [E7](../trackE-crypto/E7_shuffles_and_keys/README.md).

### AES
The block cipher that almost everything uses today, with keys of 128, 192 or 256 bits. Everybody may know how it works. Only the key is secret.

*See also:* [block cipher](#block-cipher), [DES](#des).  *Lesson:* [E9](../trackE-crypto/E9_why_des_died/README.md).

### block mode (ECB, CBC)
How a block cipher goes from one block to the next. ECB encrypts every block by itself, so patterns stay visible. CBC mixes each block with the one before it.

*See also:* [block cipher](#block-cipher), [padding](#padding).  *Lesson:* [E10](../trackE-crypto/E10_blocks_and_patterns/README.md).

### collision
Two different things that happen to give the same result, like two people with the same birthday, or two encrypted blocks that are equal.

*See also:* [hash](#hash), [block mode (ECB, CBC)](#block-mode-ecb-cbc).  *Lesson:* [E10](../trackE-crypto/E10_blocks_and_patterns/README.md).

### byte
Eight [bits](#bit) together: a number from 0 to 255. Files, networks and ciphers work with bytes, not with letters.

*Example:* The letter A is the byte 65. In UTF-8, the letter é needs two bytes.  *See also:* [bit](#bit), [hexadecimal (hex)](#hexadecimal-hex).  *Lesson:* [E12](../trackE-crypto/E12_bytes/README.md).

### Base64
A way to write any [bytes](#byte) with 64 harmless characters: letters, digits, `+` and `/`, and sometimes `=` at the end. Everybody can turn it back.

*Example:* `Sun` becomes `U3Vu`.  *See also:* [encoding](#encoding).  *Lesson:* [E12](../trackE-crypto/E12_bytes/README.md).

### repeating key
A key that's shorter than the message, and starts again when it's used up. With [XOR](#xor) it can be broken, even without knowing the message.

*See also:* [one-time pad](#one-time-pad), [known plaintext](#known-plaintext).  *Lesson:* [E13](../trackE-crypto/E13_xor_in_python/README.md), [E15](../trackE-crypto/E15_break_repeating_key/README.md).

### known plaintext
A piece of an encrypted message that the attacker already knows, or can guess, like "Dear" at the start of a letter.

*See also:* [plaintext and ciphertext](#plaintext-and-ciphertext).  *Lesson:* [E13](../trackE-crypto/E13_xor_in_python/README.md).

### score
A number that says how well something fits, so that a program can pick the best one of many.

*Example:* One point for each letter that's common in English.  *See also:* [frequency analysis](#frequency-analysis), [brute-force attack](#brute-force-attack).  *Lesson:* [E14](../trackE-crypto/E14_break_one_byte/README.md).

### slice
A piece of a row in Python: `data[0:16]` is place 0 up to, but not including, place 16. A third number jumps: `data[0::4]` is every fourth one.

*Example:* `"abcdef"[1:3]` is `"bc"`.  *See also:* [byte](#byte).  *Lesson:* [E12](../trackE-crypto/E12_bytes/README.md), [E15](../trackE-crypto/E15_break_repeating_key/README.md).

### start value (IV)
Random bytes that are mixed into the first block of a message, so that the same message looks different every time. It's not secret. English texts call it IV, *initialization vector*.

*See also:* [block mode (ECB, CBC)](#block-mode-ecb-cbc).  *Lesson:* [E17](../trackE-crypto/E17_padding_and_cbc/README.md).

### oracle
In cryptography: a program that answers every question you send it, and gives away a little bit about a secret with each answer.

*Example:* A badge printer that encrypts your name together with a secret code.  *See also:* [block mode (ECB, CBC)](#block-mode-ecb-cbc).  *Lesson:* [E18](../trackE-crypto/E18_ecb_byte_by_byte/README.md).

### HMAC
A [hash](#hash) that's made with a key. It's put behind a message like a seal: without the key, nobody can change the message and make a new seal that fits.

*See also:* [hash](#hash), [authenticated encryption](#authenticated-encryption).  *Lesson:* [E19](../trackE-crypto/E19_flipping_bits/README.md).

### authenticated encryption
Encryption and a seal in one step: nobody can read the message, and nobody can change it without being noticed. The best-known one is AES-GCM.

*See also:* [HMAC](#hmac), [AES](#aes).  *Lesson:* [E19](../trackE-crypto/E19_flipping_bits/README.md).

### TLS
The rules for a safe connection between two programs: agree on a key, check who is at the other end, then encrypt and seal everything. [HTTPS](#https) is HTTP inside TLS. Its old name was SSL.

*See also:* [handshake](#handshake), [certificate](#certificate).  *Lesson:* [E20](../trackE-crypto/E20_tls/README.md).

### handshake
The first messages of a connection, before the real data. In [TLS](#tls), both sides agree on keys, and the website shows its certificate.

*See also:* [key exchange](#key-exchange), [TLS](#tls).  *Lesson:* [E20](../trackE-crypto/E20_tls/README.md).

## Git and GitHub

### Git
A program that records the history of a folder: every saved version of every file, who changed it and why.

*See also:* [repository](#repository), [commit](#commit).  *Lesson:* [6a](../course6-git/6a_history/README.md).

### repository
A folder that Git is tracking, together with its whole history. Short form: **repo**. This course is a repo.

*See also:* [commit](#commit), [clone](#clone).  *Lesson:* [6a](../course6-git/6a_history/README.md).

### commit
A saved snapshot of the repo, with a short message saying what changed. "To commit" is to make one.

*See also:* [push](#push), [repository](#repository).  *Lesson:* [6a](../course6-git/6a_history/README.md).

### GitHub
A website that stores Git repos online, so you can back them up, share them, and run automatic checks on them.

*See also:* [Git](#git), [repository](#repository).  *Lesson:* [6i](../course6-git/6i_github/README.md).

### GitHub Desktop
A GitHub app with buttons for the common Git actions (clone, commit, push, pull). You'll use it first, before typing Git commands.

*See also:* [commit](#commit), [GitHub](#github).  *Lesson:* [6b](../course6-git/6b_commits/README.md).

### fork
Your own copy of someone else's repo on GitHub. You work in your fork; the original stays untouched.

*See also:* [upstream](#upstream), [clone](#clone).  *Lesson:* [6i](../course6-git/6i_github/README.md).

### clone
Downloading a repo from GitHub to your computer, with its history, so you can work on it.

*See also:* [fork](#fork), [pull](#pull).  *Lesson:* [6h](../course6-git/6h_remotes/README.md).

### push
Sending your new commits from your computer up to GitHub.

*See also:* [commit](#commit), [pull](#pull).  *Lesson:* [6b](../course6-git/6b_commits/README.md).

### pull
Bringing new commits down from GitHub to your computer.

*See also:* [push](#push), [merge conflict](#merge-conflict).  *Lesson:* [6h](../course6-git/6h_remotes/README.md).

### upstream
The original repo your fork was copied from (here: `meltingscales/MiloCyberCourse`). New course material appears there first.

*See also:* [fork](#fork), [pull](#pull).  *Lesson:* [6i](../course6-git/6i_github/README.md).

### merge conflict
When the same lines of a file were changed in two places and Git can't tell which version to keep, so it asks you.
See [Getting updates](../../guide/GETTING-UPDATES.md).

*See also:* [pull](#pull), [commit](#commit).  *Lesson:* [6g](../course6-git/6g_conflicts/README.md).

### staging area
The list of what will be in the next commit. In GitHub Desktop it's the checkbox next to each file; in the terminal it's `git add`.

*See also:* [commit](#commit), [diff](#diff).  *Lesson:* [6b](../course6-git/6b_commits/README.md).

### untracked file
A file in the folder that Git sees, but that was never in a commit.

*Example:* `git status` lists a new `notes.txt` under "Untracked files".  *See also:* [.gitignore](#gitignore), [staging area](#staging-area).  *Lesson:* [6c](../course6-git/6c_command_line/README.md).

### diff
The difference between two versions, line by line: `-` was there before, `+` is there now.

*Example:* `-lock 25` and `+lock 29`: the price went up.  *See also:* [commit](#commit), [staging area](#staging-area).  *Lesson:* [6d](../course6-git/6d_diff/README.md).

### revert
A new commit that does the opposite of an old one. The old one stays in the history, so everybody can see what happened.

*Example:* `git revert 9f2c41a`  *See also:* [commit](#commit), [repository](#repository).  *Lesson:* [6e](../course6-git/6e_undo/README.md).

### branch
A line of commits with a name, next to the others. You try something there, while `main` keeps working.

*See also:* [merge](#merge), [HEAD](#head).  *Lesson:* [6f](../course6-git/6f_branches/README.md).

### merge
Bringing the work of one branch into another.

*Example:* On main: `git merge new-colors`  *See also:* [branch](#branch), [merge conflict](#merge-conflict).  *Lesson:* [6f](../course6-git/6f_branches/README.md).

### HEAD
Where you are now in a Git history: the commit that your folder shows.

*See also:* [branch](#branch), [commit](#commit).  *Lesson:* [6f](../course6-git/6f_branches/README.md).

### remote
Another copy of a repository that yours knows by a name, usually on a server. The place that you cloned from is called `origin`.

*Example:* `git remote -v` lists them.  *See also:* [clone](#clone), [upstream](#upstream).  *Lesson:* [6h](../course6-git/6h_remotes/README.md).

### pull request
A question to the owner of a repository on GitHub: here is my change, will you take it? The owner reads the diff, and decides.

*See also:* [fork](#fork), [branch](#branch).  *Lesson:* [6i](../course6-git/6i_github/README.md).

### .gitignore
A file with the names of files that Git should leave alone, one pattern per line.

*Example:* `*.log` stands for every file that ends in .log.  *See also:* [untracked file](#untracked-file), [secret](#secret).  *Lesson:* [6j](../course6-git/6j_secrets/README.md).

### secret
Something that gives access: a password, a private key, a code. It never belongs in a repository.

*See also:* [.gitignore](#gitignore), [password manager](#password-manager).  *Lesson:* [6j](../course6-git/6j_secrets/README.md).

### SSH
A protected way to work on another computer, or to send data to it. It stands for Secure Shell.

*See also:* [SSH key](#ssh-key), [port](#port).  *Lesson:* [6k](../course6-git/6k_ssh_keys/README.md).

### SSH key
A pair of files that proves who you are, in place of a password. The one ending in `.pub` may be public. The other one stays on your PC.

*See also:* [SSH](#ssh), [public key and private key](#public-key-and-private-key).  *Lesson:* [6k](../course6-git/6k_ssh_keys/README.md).

## Linux

### distribution
Linux together with programs and settings, ready to use.

*Example:* Ubuntu, Debian, Fedora and Kali are distributions.  *See also:* [operating system](#operating-system), [WSL](#wsl).  *Lesson:* [8a](../course8-linux/8a_first_steps/README.md).

### root
The administrator account of Linux. It may do everything, and has the user number 0.

*See also:* [sudo](#sudo), [administrator](#administrator).  *Lesson:* [8a](../course8-linux/8a_first_steps/README.md).

### file system
All the folders and files of a computer, and how they're ordered. On Linux it's one tree that starts at `/`.

*See also:* [folder](#folder), [path](#path).  *Lesson:* [8b](../course8-linux/8b_file_system/README.md).

### pipe
The sign `|`: it gives the output of one command to the next one.

*Example:* `sort names.txt | uniq -c`  *See also:* [pipeline](#pipeline), [command](#command).  *Lesson:* [8c](../course8-linux/8c_pipes/README.md).

### chmod
The Linux command that changes who may read, change and run a file.

*Example:* `chmod 640 plan.txt`  *See also:* [permission](#permission), [group](#group).  *Lesson:* [8d](../course8-linux/8d_permissions/README.md).

### sudo
Runs one command as root, if you're allowed to, and writes it in the log.

*Example:* `sudo apt update`  *See also:* [root](#root), [least privilege](#least-privilege).  *Lesson:* [8e](../course8-linux/8e_users_and_sudo/README.md).

### service account
An account for a program and not for a person. Nobody logs in with it.

*Example:* `www-data` runs web servers.  *See also:* [least privilege](#least-privilege), [service](#service).  *Lesson:* [8e](../course8-linux/8e_users_and_sudo/README.md).

### repository (packages)
The place that a Linux distribution gets its programs from, with signed lists. (Not the same as a Git repository.)

*See also:* [package](#package), [patch](#patch).  *Lesson:* [8f](../course8-linux/8f_packages/README.md).

### signal
A short message from Linux to a process, like: please stop.

*Example:* `kill 4711` sends one.  *See also:* [process](#process), [PID](#pid).  *Lesson:* [8g](../course8-linux/8g_processes/README.md).

### environment variable
A named value that programs can read. They get a copy from the program that starts them.

*Example:* `PATH` and `HOME`  *See also:* [variable](#variable), [PATH (environment variable)](#path-environment-variable).  *Lesson:* [8h](../course8-linux/8h_variables_and_scripts/README.md).

### service
A program that runs in the background, without a person, often from the moment the computer starts. Also called a daemon.

*Example:* a web server  *See also:* [process](#process), [systemd](#systemd).  *Lesson:* [8i](../course8-linux/8i_services/README.md).

### systemd
The part of most Linux systems that starts the services and looks after them. You talk to it with `systemctl`.

*See also:* [service](#service), [journal](#journal).  *Lesson:* [8i](../course8-linux/8i_services/README.md).

### cron
The Linux service that starts commands at fixed times. A list of such commands is a crontab.

*Example:* `0 6 * * *` is every day at 06:00.  *See also:* [service](#service), [script](#script).  *Lesson:* [8j](../course8-linux/8j_scheduled_tasks/README.md).

### journal
The log of systemd, that all services write to. You read it with `journalctl`.

*See also:* [log file](#log-file), [systemd](#systemd).  *Lesson:* [8k](../course8-linux/8k_logs/README.md).

### hardening
Making a system safer by closing what nobody needs: ports, accounts, rights.

*See also:* [attack surface](#attack-surface), [defense in depth](#defense-in-depth).  *Lesson:* [8m](../course8-linux/8m_hardening/README.md).

## Inside the computer

### logic gate
A tiny circuit that gets one or two bits, and gives one bit back. All calculating in a computer is made of gates.

*Example:* an AND gate gives 1 only when both inputs are 1.  *See also:* [bit](#bit), [truth table](#truth-table), [XOR](#xor).  *Lesson:* [A2a](../trackA-architecture/2a_gates/README.md).

### truth table
A table with one row for every possible input, and what comes out. Two circuits with the same truth table do the same job.

*See also:* [logic gate](#logic-gate).  *Lesson:* [A2a](../trackA-architecture/2a_gates/README.md).

### binary
Numbers with only the digits 0 and 1. The places are worth 1, 2, 4, 8 and so on.

*Example:* 101 in binary is 4 + 1, so 5.  *See also:* [bit](#bit), [hexadecimal (hex)](#hexadecimal-hex).  *Lesson:* [A2f](../trackA-architecture/2f_numbers/README.md).

### hexadecimal (hex)
Numbers with 16 digits: 0 to 9, then A to F for 10 to 15. One hex digit is exactly four bits, so it's a short way to write bits.

*Example:* `x2F` or `0x2F` is 2 × 16 + 15, so 47.  *See also:* [binary](#binary), [hash](#hash).  *Lesson:* [A2f](../trackA-architecture/2f_numbers/README.md).

### two's complement
The usual way to write negative numbers in bits. Turn every bit around and add 1, and a number becomes negative.

*Example:* in 4 bits, 2 is 0010 and -2 is 1110.  *See also:* [binary](#binary), [overflow](#overflow).  *Lesson:* [A2f](../trackA-architecture/2f_numbers/README.md).

### carry
What you take along to the next column when you add and the sum has two digits.

*Example:* 7 + 5 is 12: write 2, carry 1.  *See also:* [binary](#binary), [overflow](#overflow).  *Lesson:* [A2c](../trackA-architecture/2c_half_adder/README.md).

### overflow
A result that needs more bits than there are. The part that doesn't fit is lost, so the number is wrong.

*Example:* 255 + 1 in 8 bits gives 0.  *See also:* [carry](#carry), [two's complement](#twos-complement).  *Lesson:* [A2e](../trackA-architecture/2e_adder4/README.md).

### LC-3
A small computer that was designed for teaching how a CPU works, with eight registers and only 15 instructions. It isn't sold as a chip, so you run it in a simulator.

*Example:* `ADD R3, R4, #5` is one of its instructions.  *See also:* [register](#register), [assembly language](#assembly-language).  *Lesson:* [A2g](../trackA-architecture/2g_add/README.md), and [what is the LC-3?](../trackA-architecture/README.md#what-is-the-lc-3)

### register
A place inside the CPU that holds one number. There are only a few, and calculating happens there.

*Example:* R0 to R7 in the LC-3.  *See also:* [memory address](#memory-address).  *Lesson:* [A2g](../trackA-architecture/2g_add/README.md).

### memory address
The number of a place in memory. Programs use it to find their data.

*Example:* `x3000`, where LC-3 programs start.  *See also:* [register](#register), [pointer](#pointer).  *Lesson:* [A2g](../trackA-architecture/2g_add/README.md).

### machine code
The instructions of a program as numbers, the way the CPU reads them.

*Example:* `x1867` means `ADD R4, R1, #7` for an LC-3.  *See also:* [assembly language](#assembly-language), [compiler](#compiler).  *Lesson:* [A2g](../trackA-architecture/2g_add/README.md).

### assembly language
The instructions of a CPU written as words, one for each line. A program called an assembler turns them into machine code.

*Example:* `ADD R3, R4, #5`.  *See also:* [machine code](#machine-code), [register](#register).  *Lesson:* [A2g](../trackA-architecture/2g_add/README.md).

### condition codes
Three bits in the LC-3 that say if the last result was negative (N), zero (Z) or positive (P). A jump can depend on them.

*See also:* [condition](#condition), [loop](#loop).  *Lesson:* [A2i](../trackA-architecture/2i_multiply/README.md).

### trap
A call from a program to the operating system, for example to print something or to read a key.

*Example:* `PUTS` prints a text.  *See also:* [operating system](#operating-system).  *Lesson:* [A2j](../trackA-architecture/2j_hello/README.md).

### array
Values that lie next to each other in memory, so you can go from one to the next.

*Example:* the numbers 12, -4, 30 at the addresses x4000, x4001 and x4002.  *See also:* [pointer](#pointer), [memory address](#memory-address).  *Lesson:* [A2k](../trackA-architecture/2k_max/README.md).

### pointer
A value that is the address of something else. You follow it to get to the thing itself.

*Example:* a register that holds x4001, where the number -4 is stored.  *See also:* [memory address](#memory-address), [array](#array).  *Lesson:* [A2k](../trackA-architecture/2k_max/README.md).

## C and memory

### placeholder
A sign in a text, such as `%d` or `%s`, that is replaced by a value when the text is printed.

*Example:* `printf("%d users", 3)` prints "3 users".  *See also:* [string](#string), [data type](#data-type).  *Lesson:* [B3a](../trackB-C/3a_hello/README.md).

### heap
The part of memory where a program can ask for more while it runs. It has to give it back itself.

*Example:* `malloc(100)` asks for 100 bytes.  *See also:* [memory leak](#memory-leak), [pointer](#pointer).  *Lesson:* [B3b](../trackB-C/3b_alloc/README.md).

### memory leak
Memory that a program got and never gives back. A program that runs for a long time uses more and more.

*See also:* [heap](#heap), [process](#process).  *Lesson:* [B3b](../trackB-C/3b_alloc/README.md).

### uninitialized memory
Memory that a program got, but hasn't written to yet. Old values may still be there.

*See also:* [heap](#heap), [undefined behavior](#undefined-behavior).  *Lesson:* [B3b](../trackB-C/3b_alloc/README.md).

### undefined behavior
Something the rules of C don't allow, but nobody checks. Anything can happen: it seems to work, it crashes, or it opens a hole.

*Example:* reading the 11th number of an array with 10.  *See also:* [AddressSanitizer](#addresssanitizer), [buffer overflow](#buffer-overflow).  *Lesson:* [B1b](../trackB-C/1b_addresses/README.md).

### AddressSanitizer
A tool in the compiler that watches every address while a C program runs, and stops at the first wrong one.

*Example:* `gcc -fsanitize=address demo.c`  *See also:* [undefined behavior](#undefined-behavior), [compiler](#compiler).  *Lesson:* [B1b](../trackB-C/1b_addresses/README.md).

### null byte
A byte with the value 0. In C it marks the end of a string, and is written `\0`.

*Example:* "cat" needs 4 bytes: three letters and the null byte.  *See also:* [string](#string), [buffer](#buffer).  *Lesson:* [B3c](../trackB-C/3c_memcpy/README.md).

### buffer
A piece of memory with a fixed size, where data waits until it's used.

*Example:* `char name[16];`  *See also:* [buffer overflow](#buffer-overflow), [array](#array).  *Lesson:* [B3c](../trackB-C/3c_memcpy/README.md).

### function pointer
The address of a function. With it, one function can be given to another one, which then calls it.

*Example:* `qsort` gets your compare function.  *See also:* [function](#function), [pointer](#pointer).  *Lesson:* [B3d](../trackB-C/3d_speed/README.md).

### buffer overflow
Writing more into a buffer than fits. What lies behind it in memory is overwritten, and an attacker can use that.

*See also:* [buffer](#buffer), [exploit](#exploit).  *Lesson:* [B3e](../trackB-C/3e_dangerous/README.md).

### little-endian
Storing a number with its smallest byte first. PCs and phones do it that way.

*Example:* 0x0A0B lies in memory as `0B 0A`.  *See also:* [hexadecimal (hex)](#hexadecimal-hex), [memory address](#memory-address).  *Lesson:* [B3e](../trackB-C/3e_dangerous/README.md).

### command injection
An attack where the input of a program ends up in a shell command, and brings its own command along.

*Example:* a "name" like `Milo; whoami`.  *See also:* [shell](#shell), [allowlist](#allowlist).  *Lesson:* [B3e](../trackB-C/3e_dangerous/README.md).

### allowlist
A list of what's allowed. Everything that isn't on it is refused, so you can't forget something dangerous.

*Example:* letters and spaces only, in a name.  *See also:* [command injection](#command-injection), [control](#control).  *Lesson:* [B3e](../trackB-C/3e_dangerous/README.md), [L20](../trackL-gamesAndGraphics/L20_save_file/README.md).

### struct
Several values under one name, next to each other in memory. The ancestor of the classes in Python.

*Example:* a packet with an id, a size and a kind.  *See also:* [object](#object), [memory address](#memory-address).  *Lesson:* [B3f](../trackB-C/3f_structs/README.md).

## Editor and tools

### plain text
A file with only letters, digits and signs in it: no fonts, no pictures, no layout. Any text editor can open it.

*Example:* `notes.txt`, `demo.py` and `README.md` are plain text, and `letter.docx` isn't.  *See also:* [source code](#source-code), [file extension](#file-extension).  *Lesson:* [4a](../course4-devEnvironment/4a_source_code/README.md).

### syntax highlighting
The colors that an editor gives to source code: one for texts, one for numbers, one for comments. They're only on the screen, not in the file.

*Example:* a missing quote gives half the program the color of a text.  *See also:* [code editor](#code-editor), [syntax error](#syntax-error).  *Lesson:* [4a](../course4-devEnvironment/4a_source_code/README.md).

### panel
The area at the bottom of VS Code, with tabs: the terminal, the problems that the editor found in your text, and messages from VS Code itself.

*Example:* **Ctrl+\`** shows and hides the panel with the terminal.  *See also:* [terminal](#terminal), [code editor](#code-editor).  *Lesson:* [4b](../course4-devEnvironment/4b_vs_code/README.md).

### command palette
A search box for every command that VS Code has. **Ctrl+Shift+P** opens it.

*Example:* type `zoom` to find the commands that make everything bigger or smaller.  *See also:* [code editor](#code-editor).  *Lesson:* [4b](../course4-devEnvironment/4b_vs_code/README.md).

### extension (VS Code)
An add-on that teaches VS Code something new, such as running Python. Anybody can publish one, and it runs with your rights.

*Example:* **Python**, with the identifier `ms-python.python`, by Microsoft.  *See also:* [least privilege](#least-privilege), [attack surface](#attack-surface).  *Lesson:* [4e](../course4-devEnvironment/4e_interpreters/README.md).

### requirements.txt
A list of the Python packages that a project needs, one per line. pip can install them all with one command.

*Example:* the line `pytest>=8` asks for pytest, version 8 or newer.  *See also:* [package](#package).  *Lesson:* [4f](../course4-devEnvironment/4f_setup_check/README.md).

### traceback
Python's report about an error: the file and the line where it happened, and in the last line what went wrong. Read it from the bottom.

*Example:* the last line `NameError: name 'seats' is not defined`.  *See also:* [error message](#error-message), [syntax error](#syntax-error).  *Lesson:* [4g](../course4-devEnvironment/4g_error_messages/README.md).

### breakpoint
A mark on a line of a program that tells the debugger: pause here, before this line is done.

*Example:* the red dot left of a line number in VS Code.  *See also:* [debugger](#debugger).  *Lesson:* [4h](../course4-devEnvironment/4h_debugger/README.md).

## Programming words

### integer and float
The two kinds of numbers in Python. An integer (`int`) is a whole number, and a float has a decimal point.

*Example:* `42` is an integer, `42.0` and `3.5` are floats.  *See also:* [data type](#data-type), [cast](#cast).  *Lesson:* [5b](../course5-pythonFromZero/5b_numbers_and_text/README.md).

### assignment
A line that stores a value under a name: `failed = 3`. Python does the right side first, and then stores the result.

*Example:* `failed = failed + 1` makes the value one bigger.  *See also:* [variable](#variable).  *Lesson:* [5c](../course5-pythonFromZero/5c_variables/README.md).

### f-string
A text in Python with an `f` in front of the quotes. Everything in `{ }` is replaced by its value.

*Example:* `f"Room {room}"` gives `Room 12`, if `room` is 12.  *See also:* [string](#string), [variable](#variable).  *Lesson:* [5c](../course5-pythonFromZero/5c_variables/README.md).

### operator
A sign that does something with two values: `+`, `*`, `//`, but also `==` or `and`.

*Example:* in `17 // 5`, the operator is `//`.  *See also:* [remainder (mod)](#remainder-mod), [boolean](#boolean).  *Lesson:* [5d](../course5-pythonFromZero/5d_operators/README.md).

### input
What a program gets from outside: what somebody types, a file, or data from the network. In Python, `input()` asks the person at the keyboard. A careful program checks it, because it can be anything.

*Example:* `name = input("Name? ")`  *See also:* [string](#string), [command injection](#command-injection).  *Lesson:* [5e](../course5-pythonFromZero/5e_input/README.md).

### method
A [function](#function) that belongs to a value or an [object](#object). You write it behind the value, with a dot and brackets.

*Example:* `"KIM".lower()` gives `"kim"`.  *See also:* [function](#function), [string](#string).  *Lesson:* [5e](../course5-pythonFromZero/5e_input/README.md), [C1a](../trackC-dataStructures/1a_classes/README.md).

### ValueError
Python's message for: the kind of value is right, but I can't do this with it.

*Example:* `int("twelve")`: it's a text, but it doesn't look like a number.  *See also:* [error message](#error-message), [cast](#cast).  *Lesson:* [5f](../course5-pythonFromZero/5f_converting/README.md).

### boolean
A value that is either `True` or `False`. The answer to a yes-or-no question. Python calls the type `bool`.

*Example:* `7 > 5` is `True`.  *See also:* [condition](#condition), [data type](#data-type).  *Lesson:* [5g](../course5-pythonFromZero/5g_comparisons/README.md).

### indentation
The spaces at the start of a line. In Python, they show which lines belong together, for example to an `if` or a loop. Usually it's 4 spaces.

*Example:* the lines below `if failed > 5:` are moved to the right.  *See also:* [condition](#condition), [loop](#loop).  *Lesson:* [5h](../course5-pythonFromZero/5h_if_else/README.md).

### list
Several values in a row under one name, in square brackets. It can grow and shrink.

*Example:* `ports = [22, 80, 443]`  *See also:* [index](#index), [array](#array).  *Lesson:* [5i](../course5-pythonFromZero/5i_lists/README.md).

### index
The number of a place in a list or a text. Counting starts at 0, and -1 is the last one.

*Example:* in `["ada", "ben"]`, `"ben"` has the index 1.  *See also:* [list](#list).  *Lesson:* [5i](../course5-pythonFromZero/5i_lists/README.md).

### range
In Python: a row of numbers to loop over. It stops before the last number that you give it.

*Example:* `range(1, 4)` gives 1, 2 and 3.  *See also:* [loop](#loop).  *Lesson:* [5j](../course5-pythonFromZero/5j_for_loops/README.md).

### infinite loop
A loop that never ends, because nothing changes its condition. `Ctrl+C` in the terminal stops it.

*Example:* `while True:` without a `break`.  *See also:* [loop](#loop), [break](#break).  *Lesson:* [5k](../course5-pythonFromZero/5k_while_loops/README.md).

### break
A word that ends a loop at once. The program goes on with the first line below the loop.

*Example:* leave a loop when the password was right.  *See also:* [loop](#loop), [infinite loop](#infinite-loop).  *Lesson:* [5k](../course5-pythonFromZero/5k_while_loops/README.md).
## More programming words

### call (function)
Using a function: you write its name with brackets behind it, and its lines run. Afterwards the program goes on under the call.

*Example:* `greet()` calls the function greet.  *See also:* [function](#function), [parameter](#parameter).  *Lesson:* [5l](../course5-pythonFromZero/5l_functions/README.md).

### docstring
A text in three quotes at the start of a function or file that says what it's for. It's for people: Python doesn't run it.

*Example:* `"""Say where to get help."""`  *See also:* [function](#function).  *Lesson:* [5l](../course5-pythonFromZero/5l_functions/README.md).

### parameter
A name in the brackets of a function's first line. It stands for a value that the caller gives.

*Example:* in `def left_over(minutes, size):` there are two: minutes and size.  *See also:* [argument](#argument), [return value](#return-value).  *Lesson:* [5m](../course5-pythonFromZero/5m_return_values/README.md).

### return value
The value that a function gives back to the place where it was called.

*Example:* `len("kim")` gives back 3.  *See also:* [parameter](#parameter), [None](#none).  *Lesson:* [5m](../course5-pythonFromZero/5m_return_values/README.md).

### None
Python's word for "no value here". A function without a `return` gives back None.

*Example:* a search that finds nothing can give back None.  *See also:* [return value](#return-value).  *Lesson:* [5m](../course5-pythonFromZero/5m_return_values/README.md).

### type hint
A note in Python code that says what kind of value something should be. Python itself doesn't check it.

*Example:* `def add(a: int, b: int) -> int:` says that two whole numbers go in, and one comes out.  *See also:* [parameter](#parameter).  *Lesson:* [5m](../course5-pythonFromZero/5m_return_values/README.md).

### dictionary
A collection of pairs in Python: you give a key, and get the value that belongs to it. Each key exists only once.

*Example:* `{"printer": "floor 2", "scanner": "floor 1"}`  *See also:* [set](#set), [tuple](#tuple).  *Lesson:* [5n](../course5-pythonFromZero/5n_dictionaries/README.md).

### tuple
A few values that belong together, in a fixed order. It can't be changed, so it can be a key in a dictionary.

*Example:* `("web-01", 443)` is a computer's name with a port.  *See also:* [dictionary](#dictionary), [set](#set).  *Lesson:* [5o](../course5-pythonFromZero/5o_tuples_sets/README.md), [C6b](../trackC-dataStructures/6b_tuples/README.md).

### set
A collection in which everything is there only once, without an order. It's made for the question "is it in there?".

*Example:* a list of blocked addresses.  *See also:* [dictionary](#dictionary), [tuple](#tuple).  *Lesson:* [5o](../course5-pythonFromZero/5o_tuples_sets/README.md).

### exception
An error that happens while a program runs. The program can catch it and go on. If it doesn't, it stops.

*Example:* `int("abc")` raises a ValueError.  *See also:* [error message](#error-message).  *Lesson:* [5p](../course5-pythonFromZero/5p_exceptions/README.md).

### module
A file with Python code that other programs can use, with `import`. Many come with Python.

*Example:* `random` for chance, `datetime` for dates.  *See also:* [package](#package), [function](#function).  *Lesson:* [5q](../course5-pythonFromZero/5q_modules/README.md).

### seed (random numbers)
The start value from which a program calculates its "random" numbers. The same seed gives the same numbers again.

*Example:* a game with a fixed seed can be tested. A password made that way can be guessed.  *See also:* [module](#module).  *Lesson:* [5q](../course5-pythonFromZero/5q_modules/README.md).

### call stack
The list of the functions that are running at the moment. Each one was called by the one below it, and that one waits for its answer.

*Example:* `price`, below it `bill`, below that the main part of the program.  *See also:* [call](#call-function), [debugger](#debugger).  *Lesson:* [5t](../course5-pythonFromZero/5t_debugging/README.md).

### GUI
The part of a program that you click: windows, buttons and menus. Short for *graphical user interface*.

*Example:* VS Code has one. `git` has none: you type its commands.  *See also:* [terminal](#terminal).  *Lesson:* [5v](../course5-pythonFromZero/5v_yesno_gui/README.md).

### callback
A function that you hand over, so that somebody else can call it later.

*Example:* the function that a button calls when you click it.  *See also:* [call](#call-function).  *Lesson:* [5v](../course5-pythonFromZero/5v_yesno_gui/README.md).
## Data structures

### class
The description of a kind of thing in a program: what it remembers and what it can do. From one class you can make many [objects](#object).

*Example:* `class Printer:`, and then `hall = Printer("hall")`.  *See also:* [object](#object), [method](#method), [struct](#struct).  *Lesson:* [5v](../course5-pythonFromZero/5v_yesno_gui/README.md), [C1a](../trackC-dataStructures/1a_classes/README.md).

### Big-O
A short way to write how the number of steps grows when there's more data. O(n) doubles when the data doubles, O(1) stays the same.

*Example:* reading every line of a log is O(n), comparing each line with each other one is O(n²).  *See also:* [binary search](#binary-search).  *Lesson:* [C1b](../trackC-dataStructures/1b_counting_steps/README.md).

### binary search
Finding something in a sorted list by looking in the middle, and throwing away the half where it can't be.

*Example:* a million names need about 20 looks.  *See also:* [Big-O](#big-o), [binary search tree](#binary-search-tree).  *Lesson:* [C1b](../trackC-dataStructures/1b_counting_steps/README.md).

### recursion
A function that solves a problem by calling itself for a smaller part of it.

*Example:* the size of a folder is the size of its files, plus the sizes of the folders in it.  *See also:* [base case](#base-case), [function](#function).  *Lesson:* [C1c](../trackC-dataStructures/1c_recursion/README.md).

### base case
The smallest case of a [recursion](#recursion), solved without another call. Without it, the calls never end.

*Example:* an empty folder has the size 0.  *See also:* [recursion](#recursion).  *Lesson:* [C1c](../trackC-dataStructures/1c_recursion/README.md).

### dynamic array
A list that moves into a bigger block of memory when its block is full.

*Example:* a list in Python works like this.  *See also:* [array](#array), [amortized](#amortized).  *Lesson:* [C6a](../trackC-dataStructures/6a_dynamic_array/README.md).

### amortized
On average over many calls. A few expensive ones are shared out over the many cheap ones.

*Example:* `append` sometimes copies everything, but that's about one copy per call.  *See also:* [dynamic array](#dynamic-array), [Big-O](#big-o).  *Lesson:* [C6a](../trackC-dataStructures/6a_dynamic_array/README.md).

### node
One piece of a [linked list](#linked-list) or a [tree](#tree): it holds a value, and knows where the next ones are.

*Example:* `node.value` and `node.next`.  *See also:* [linked list](#linked-list), [tree](#tree).  *Lesson:* [C6c](../trackC-dataStructures/6c_singly_linked/README.md).

### linked list
Values in a chain of [nodes](#node). Each one only knows the next one (and sometimes the one before).

*Example:* the pages behind the Back button of a browser.  *See also:* [node](#node), [deque](#deque), [array](#array).  *Lesson:* [C6c](../trackC-dataStructures/6c_singly_linked/README.md).

### generator
A function with `yield`: it hands out one value, waits, and goes on when the next one is wanted.

*Example:* `for x in count_down(3)` gets 3, 2 and 1, one after the other.  *See also:* [function](#function), [loop](#loop).  *Lesson:* [C6c](../trackC-dataStructures/6c_singly_linked/README.md).

### deque
A list with two open ends: you can add and remove quickly at the front and at the back. Say "deck".

*Example:* `from collections import deque` in Python.  *See also:* [linked list](#linked-list).  *Lesson:* [C6d](../trackC-dataStructures/6d_doubly_linked/README.md).

### seed
The start value of a random generator. The same seed gives the same "random" numbers, so a test can be repeated.

*Example:* `random.Random(7)`.  Never use one for passwords or keys.  *See also:* [salt](#salt), [cipher](#cipher).  *Lesson:* [C6g](../trackC-dataStructures/6g_snake/README.md).

### tree
[Nodes](#node) that branch: each has children, and there's one root at the top.

*Example:* folders in folders.  *See also:* [node](#node), [binary search tree](#binary-search-tree).  *Lesson:* [C6e](../trackC-dataStructures/6e_bst/README.md).

### binary search tree
A [tree](#tree) where everything smaller is on the left of a node, and everything bigger on the right. A search goes down only one path.

*Example:* looking for 45: right of 40, left of 60.  *See also:* [balanced](#balanced), [B-tree](#b-tree), [binary search](#binary-search).  *Lesson:* [C6e](../trackC-dataStructures/6e_bst/README.md).

### balanced
A [tree](#tree) is balanced when no side is much deeper than the other. Only then is searching it fast.

*Example:* sorted keys turn a simple search tree into one long chain.  *See also:* [binary search tree](#binary-search-tree), [B-tree](#b-tree).  *Lesson:* [C6e](../trackC-dataStructures/6e_bst/README.md).

### B-tree
A search [tree](#tree) with many keys in each node, so it stays very flat. Databases use it, because each level can mean a slow read from the disk.

*Example:* with 199 keys in each node, more than a billion keys fit into 4 levels.  *See also:* [binary search tree](#binary-search-tree), [balanced](#balanced).  *Lesson:* [C6f](../trackC-dataStructures/6f_btree/README.md).
## A whole case

### assumption
Something that you treat as true, although nobody has checked it. Write it down, so that you can check it later.

*Example:* "The clock was just as wrong on the night of the incident as today."  *See also:* [event](#event).  *Lesson:* [10a](../course10-capstone/10a_assignment/README.md).

### manifest
A list of what should be in a package or folder, often with a [hash](#hash) for each file, so that the receiver can check it.

*Example:* `web-access.log, 6b86b273...`  *See also:* [baseline](#baseline), [hash](#hash).  *Lesson:* [10b](../course10-capstone/10b_evidence/README.md).

### jump server
A computer that people log in to first, to go on to others from there. The computers behind it can't be reached directly from outside.

*Example:* From home to REMOTE01, and from there to the program with the records.  *See also:* [SSH](#ssh).  *Lesson:* [10c](../course10-capstone/10c_what_happened/README.md).

### remediation
Repairing the weak spots that somebody found, step by step, until it's proven that they're gone.

*Example:* Switch off the old account, try to log in with it, and write down that it was refused.  *See also:* [retest](#retest), [patch](#patch).  *Lesson:* [10d](../course10-capstone/10d_risks_and_fixes/README.md).

### retest
Trying the bad thing again after the fix, to see that it doesn't work any more.

*Example:* The page is closed now. Is the page for printing closed too?  *See also:* [remediation](#remediation).  *Lesson:* [10d](../course10-capstone/10d_risks_and_fixes/README.md).

### finding
One thing that a review found, with its evidence, how bad it is, and what to do about it.

*Example:* "The door of the archive doesn't lock. Seen on 4 May. Score 12. Repair the lock this week."  *See also:* [risk](#risk), [remediation](#remediation).  *Lesson:* [10e](../course10-capstone/10e_report_and_talk/README.md).
## Data and reports

### mean
The average: add everything up, and divide by how many there are. One very large value pulls it away from the others.

*Example:* the mean of 1, 2 and 9 is 4.  *See also:* [median](#median).  *Lesson:* [9a](../course9-dataAutomation/9a_apples/README.md).

### median
The value in the middle, once all of them are sorted. One strange value hardly changes it.

*Example:* the median of 1, 2 and 9 is 2.  *See also:* [mean](#mean).  *Lesson:* [9a](../course9-dataAutomation/9a_apples/README.md).

### standard deviation
One number for how far the values usually are from their mean. Small: they're all alike. Large: look at them before you trust the mean.

*Example:* `statistics.stdev([4, 6, 5, 7, 48])` gives 19.0.  *See also:* [mean](#mean).  *Lesson:* [9a](../course9-dataAutomation/9a_apples/README.md).

### correlation
A number between -1 and +1 that says if two lists go up and down together. It doesn't say why.

*Example:* ice cream and sunburn go together, because of the summer.  *See also:* [mean](#mean).  *Lesson:* [9a](../course9-dataAutomation/9a_apples/README.md).

### list comprehension
A Python loop that builds a list, written in one line inside square brackets.

*Example:* `[n * 2 for n in [1, 2, 3]]` gives `[2, 4, 6]`.  *See also:* [loop](#loop).  *Lesson:* [9a](../course9-dataAutomation/9a_apples/README.md).

### sort key
The value that a sort compares, instead of the thing itself. In Python it comes from the function that you give to `key=`.

*Example:* `sorted(words, key=len)` sorts words by their length.  *See also:* [lambda](#lambda).  *Lesson:* [9b](../course9-dataAutomation/9b_grades/README.md).

### lambda
A small Python function without a name, written in the place where it's needed.

*Example:* `lambda n: n + 1` adds one.  *See also:* [function](#function), [sort key](#sort-key).  *Lesson:* [9b](../course9-dataAutomation/9b_grades/README.md).

### regular expression
A pattern that describes what a piece of text looks like. Also called a regex. Programs use it to find and take apart text.

*Example:* `\d+` fits one or more digits.  *See also:* [log file](#log-file).  *Lesson:* [9c](../course9-dataAutomation/9c_access_log/README.md).

### datetime
Python's type for a moment: a date and a time that you can sort, compare and calculate with.

*Example:* `datetime(2026, 12, 3, 8, 30)`.  *See also:* [timedelta](#timedelta), [time zone](#time-zone).  *Lesson:* [9c](../course9-dataAutomation/9c_access_log/README.md).

### Counter
A Python dictionary that counts how often each thing comes up. For something that it never saw, it says 0.

*Example:* `Counter(["a", "b", "a"])` has 2 for a.  *See also:* [GROUP BY](#group-by).  *Lesson:* [9c](../course9-dataAutomation/9c_access_log/README.md).

### threshold
The number from which on a rule raises an alarm. Too low, and it rings all the time. Too high, and it misses attacks.

*Example:* 20 failed logins in one minute.  *See also:* [false alarm](#false-alarm), [false negative](#false-negative).  *Lesson:* [9c](../course9-dataAutomation/9c_access_log/README.md).

### running count
A number that you keep up to date while you go through events in their order. So you know how many there were up to this moment.

*Example:* how many failed logins came before this one that worked?  *See also:* [Counter](#counter).  *Lesson:* [9d](../course9-dataAutomation/9d_auth_log/README.md).

### timedelta
Python's type for a length of time. You get one when you subtract two datetimes.

*Example:* `timedelta(minutes=6)`.  *See also:* [datetime](#datetime).  *Lesson:* [9d](../course9-dataAutomation/9d_auth_log/README.md).

### entropy
How hard something is to guess, counted in bits: each bit doubles the possibilities. It's only true for things that were picked at random.

*Example:* a random PIN with 4 digits has about 13 bits.  *See also:* [bit](#bit), [brute-force attack](#brute-force-attack).  *Lesson:* [9e](../course9-dataAutomation/9e_passwords/README.md).

### dictionary attack
Guessing passwords from a list of likely words with small changes, instead of trying every possibility.

*Example:* `coffee`, `Coffee1`, `Coffee2024!`.  *See also:* [brute-force attack](#brute-force-attack), [passphrase](#passphrase).  *Lesson:* [9e](../course9-dataAutomation/9e_passwords/README.md).

### Benford's law
In many real lists of amounts, about 30 percent of the numbers start with a 1, and only about 5 percent with a 9. Invented numbers usually don't.

*Example:* the sizes of all files on a computer.  *See also:* [baseline](#baseline).  *Lesson:* [9f](../course9-dataAutomation/9f_benford/README.md).

### mean absolute deviation
The average distance between what you expected and what you counted, without a plus or minus sign.

*Example:* distances of 0.3, 0 and 0.3 make 0.2.  *See also:* [mean](#mean).  *Lesson:* [9f](../course9-dataAutomation/9f_benford/README.md).

### DataFrame
A table in the Python library pandas, with names for its columns. You calculate with whole columns instead of single values.

*Example:* `df["price"].mean()`.  *See also:* [table](#table-row-and-column).  *Lesson:* [9g](../course9-dataAutomation/9g_pandas/README.md).

### groupby
Splitting a table into groups, calculating something for each group, and putting the answers together. In pandas it's a method, and in SQL it's GROUP BY.

*Example:* the mean price of each kind of bike.  *See also:* [GROUP BY](#group-by), [DataFrame](#dataframe).  *Lesson:* [9g](../course9-dataAutomation/9g_pandas/README.md).

### figure and axes
In the Python library matplotlib: the whole picture (the figure), and the area in it where the data is drawn (the axes).

*Example:* `fig, ax = plt.subplots()`.  *See also:* [legend](#legend).  *Lesson:* [9h](../course9-dataAutomation/9h_charts/README.md).

### legend
The small list in a chart that says which color or line belongs to what.

*Example:* blue: shop, red: office.  *See also:* [figure and axes](#figure-and-axes).  *Lesson:* [9h](../course9-dataAutomation/9h_charts/README.md).

### workbook
An Excel file. It has one or more sheets, and each sheet has cells with an address like B2.

*Example:* `sales.xlsx` with a sheet for each quarter.  *See also:* [formula](#formula), [CSV](#csv).  *Lesson:* [9i](../course9-dataAutomation/9i_excel/README.md).

### formula
A cell in a spreadsheet that calculates its value from other cells. It starts with an equals sign.

*Example:* `=SUM(B2:B8)`.  *See also:* [workbook](#workbook), [CSV injection](#csv-injection).  *Lesson:* [9i](../course9-dataAutomation/9i_excel/README.md).

### normalize
To bring different ways of writing the same thing into one form, so that you can compare them.

*Example:* "U.S.A.", "usa" and "Usa" all become `usa`.  *See also:* [ISO 8601](#iso-8601).  *Lesson:* [9j](../course9-dataAutomation/9j_cleanup/README.md).

### ISO 8601
The international way to write dates and times: year, month, day. Written like this, sorting the text also sorts the time.

*Example:* `2026-04-16` or `2026-04-16T08:30:00Z`.  *See also:* [UTC](#utc), [datetime](#datetime).  *Lesson:* [9j](../course9-dataAutomation/9j_cleanup/README.md).

### JSON
A way to write lists and dictionaries into a text file. Most programs on the web use it to talk to each other.

*Example:* `{"name": "Fjord", "price": 740}`.  *See also:* [CSV](#csv), [XML](#xml).  *Lesson:* [9k](../course9-dataAutomation/9k_my_data/README.md).

### personal data
Everything that says something about a person, or that leads to one. Laws say what companies may do with it.

*Example:* a name, an IP address, or a list of the songs somebody heard.  *See also:* [CIA](#cia).  *Lesson:* [9k](../course9-dataAutomation/9k_my_data/README.md).

### precision
Of all the alarms, how many were right? If it's low, there are many false alarms.

*Example:* 20 alarms, 15 of them real: 0.75.  *See also:* [recall](#recall), [false alarm](#false-alarm).  *Lesson:* [9l](../course9-dataAutomation/9l_phishing/README.md).

### recall
Of all the real attacks, how many were caught? If it's low, attacks get through.

*Example:* 50 attacks, 15 of them caught: 0.3.  *See also:* [precision](#precision), [false negative](#false-negative).  *Lesson:* [9l](../course9-dataAutomation/9l_phishing/README.md).

### false negative
A real attack that raised no alarm. Nobody notices it, so it's the opposite of a false alarm.

*Example:* a phishing mail that lands in the inbox.  *See also:* [false alarm](#false-alarm), [recall](#recall).  *Lesson:* [9l](../course9-dataAutomation/9l_phishing/README.md).

### time zone
How many hours the clocks of a place are ahead of UTC, or behind it.

*Example:* Berlin in winter: one hour ahead.  *See also:* [UTC](#utc), [offset](#offset).  *Lesson:* [9m](../course9-dataAutomation/9m_timeline/README.md).

### offset
The difference between a written time and UTC, at the end of the time itself.

*Example:* `08:30:00+0100` is 07:30:00 in UTC.  *See also:* [time zone](#time-zone), [UTC](#utc).  *Lesson:* [9m](../course9-dataAutomation/9m_timeline/README.md).

### alert fatigue
When there are so many false alarms that nobody looks any more. Then the real one is missed too.

*Example:* the car alarm that rings every night.  *See also:* [false alarm](#false-alarm), [threshold](#threshold).  *Lesson:* [9n](../course9-dataAutomation/9n_monthly_report/README.md).

### CSV injection
A text from a stranger that starts with an equals sign, and becomes a formula when somebody opens the table in a spreadsheet program.

*Example:* an account called `=cmd()` in a list of logins.  *See also:* [formula](#formula), [command injection](#command-injection).  *Lesson:* [9n](../course9-dataAutomation/9n_monthly_report/README.md).
## Web applications

### route
The rule in a web app that says which function answers which address.

*Example:* `GET /notice` belongs to the function `notice`.  *See also:* [HTTP](#http), [URL](#url).  *Lesson:* [D1](../trackD-webSecurity/D1_first_app/README.md).

### HTML
The language of web pages: text with marks around it, such as `<h1>` for a heading. The browser turns it into the page you see.

*Example:* `<p>Hello</p>` is a paragraph.  *See also:* [route](#route), [escaping](#escaping).  *Lesson:* [D1](../trackD-webSecurity/D1_first_app/README.md).

### query string
The part of a web address after the `?`. It holds names and values, with `&` between them.

*Example:* in `/search?text=lamp&page=2`, the text is `lamp` and the page is `2`.  *See also:* [URL](#url), [form](#form).  *Lesson:* [D1](../trackD-webSecurity/D1_first_app/README.md).

### form
Fields on a web page that a visitor fills in and sends to the server, such as a login or an order.

*Example:* a name, a password and a button.  *See also:* [input validation](#input-validation), [HTML](#html).  *Lesson:* [D2](../trackD-webSecurity/D2_forms/README.md).

### input validation
Checking on the server whether something that came in makes sense, before the program uses it.

*Example:* a number of tickets has to be a whole number from 1 to 5.  *See also:* [allowlist](#allowlist), [form](#form).  *Lesson:* [D2](../trackD-webSecurity/D2_forms/README.md), [L20](../trackL-gamesAndGraphics/L20_save_file/README.md).

### cookie
A short text that a website gives your browser. The browser sends it back with every later request to that website, so the website can recognize you.

*Example:* `session=7f3c...` after you log in.  *See also:* [session](#session), [SameSite](#samesite), [header](#header).  *Lesson:* [D3](../trackD-webSecurity/D3_sessions/README.md).

### session
What a server remembers about one visitor, usually from logging in to logging out. The visitor's cookie only holds its number (the session id).

*Example:* the server's list says that `7f3c...` is Ada.  *See also:* [cookie](#cookie), [authentication](#authentication).  *Lesson:* [D3](../trackD-webSecurity/D3_sessions/README.md).

### access control
Deciding, for each request, whether this person may see or change this thing. When the check is missing, people talk about broken access control.

*Example:* you can open your own order, but not your neighbor's.  *See also:* [authorization](#authorization), [session](#session).  *Lesson:* [D4](../trackD-webSecurity/D4_access/README.md).

### OWASP
The Open Worldwide Application Security Project: a group that writes free guides about secure software. Its list of the biggest risks for web apps is the OWASP Top 10.

*Example:* number 1 in 2025 is broken access control.  *See also:* [risk](#risk), [vulnerability](#vulnerability).  *Lesson:* [D4](../trackD-webSecurity/D4_access/README.md).

### SQL injection
An attack where somebody's input becomes a part of an SQL command, and changes what the command does.

*Example:* a "team name" like `x' OR secret = 1 --` shows rows that should stay hidden.  *See also:* [query parameter](#query-parameter), [command injection](#command-injection).  *Lesson:* [D5](../trackD-webSecurity/D5_sql_injection/README.md).

### query parameter
A `?` in an SQL command that stands for a value. The value travels to the database separately, so it can never become a part of the command.

*Example:* `WHERE team = ?`, with the list `["sales"]`.  *See also:* [SQL injection](#sql-injection).  *Lesson:* [D5](../trackD-webSecurity/D5_sql_injection/README.md).

### cross-site scripting (XSS)
An attack where somebody's text gets into a web page and runs as a script in the browsers of other visitors.

*Example:* a message in a guest book that contains `<script>`.  *See also:* [escaping](#escaping), [Content Security Policy (CSP)](#content-security-policy-csp).  *Lesson:* [D6](../trackD-webSecurity/D6_scripts/README.md).

### escaping
Writing signs that have a special meaning in another way, so that they're shown and don't do anything.

*Example:* in a web page, `<` is written as `&lt;`.  *See also:* [HTML](#html), [cross-site scripting (XSS)](#cross-site-scripting-xss).  *Lesson:* [D6](../trackD-webSecurity/D6_scripts/README.md).

### Content Security Policy (CSP)
A header that tells the browser which scripts a page may run. It's a second layer, for the case that a script gets into the page anyway.

*Example:* `Content-Security-Policy: default-src 'self'`.  *See also:* [header](#header), [defense in depth](#defense-in-depth).  *Lesson:* [D6](../trackD-webSecurity/D6_scripts/README.md).

### CSRF
Cross-site request forgery: another website makes your browser send a request to a website where you're logged in, without you wanting it.

*Example:* a page with cats that sends a hidden form to your bank.  *See also:* [CSRF token](#csrf-token), [SameSite](#samesite), [cookie](#cookie).  *Lesson:* [D7](../trackD-webSecurity/D7_csrf/README.md).

### CSRF token
A random secret that a website puts into its own forms. Other websites can't read it, so a form without the right token is refused.

*Example:* a hidden field `token` that belongs to your session.  *See also:* [CSRF](#csrf), [session](#session).  *Lesson:* [D7](../trackD-webSecurity/D7_csrf/README.md).

### SameSite
A word in a cookie that says whether the browser sends it along when the request begins at another website.

*Example:* `SameSite=Lax`: with links, but not with forms.  *See also:* [cookie](#cookie), [CSRF](#csrf).  *Lesson:* [D7](../trackD-webSecurity/D7_csrf/README.md).

### path traversal
An attack where a file name contains `..`, and so leaves the folder that the program meant.

*Example:* `../office/alarm.txt` in place of `concert.txt`.  *See also:* [path](#path), [allowlist](#allowlist).  *Lesson:* [D8](../trackD-webSecurity/D8_files/README.md).

### stack trace
The long error message of a program, with the files and lines it went through before the error. Useful for programmers, and for attackers too.

*Example:* the text that begins with `Traceback` in Python.  *See also:* [log file](#log-file).  *Lesson:* [D9](../trackD-webSecurity/D9_secrets_and_errors/README.md).

### slow hash
A way of hashing that needs time and memory on purpose. It's used to store passwords, because it makes every single guess expensive.

*Example:* scrypt, bcrypt and Argon2.  *See also:* [hash](#hash), [salt](#salt), [brute-force attack](#brute-force-attack).  *Lesson:* [D9](../trackD-webSecurity/D9_secrets_and_errors/README.md).

## Games

### game state
All the values that say how a game stands right now. If you save them, you can go on later at exactly the same point.

*Example:* in tic-tac-toe, the nine squares, and whose turn it is.  *See also:* [variable](#variable), [snapshot](#snapshot).  *Lesson:* [L1](../trackL-gamesAndGraphics/L1_tic_tac_toe/README.md).

### minimax
A way for a program to choose its move: it tries all moves up to the end of the game. In its own turn it takes the best result, and in the other player's turn it expects the worst.

*Example:* a tic-tac-toe program that never loses.  *See also:* [recursion](#recursion).  *Lesson:* [L2](../trackL-gamesAndGraphics/L2_never_loses/README.md).

### collision (games)
Two things in a game want to be in the same place. The program has to notice it, and decide what happens. (For hashes, the word means [something else](#collision).)

*Example:* the player walks against a wall, or the ball hits a brick.  *See also:* [game state](#game-state).  *Lesson:* [L3](../trackL-gamesAndGraphics/L3_crates/README.md), [L6](../trackL-gamesAndGraphics/L6_bricks/README.md).

### snapshot
A copy of everything, as it is at one moment. Whatever happens later doesn't change it.

*Example:* an undo key goes back to the snapshot before the last step.  *See also:* [backup](#backup), [game state](#game-state).  *Lesson:* [L3](../trackL-gamesAndGraphics/L3_crates/README.md).

### flood fill
A way to find everything that hangs together: start at one place, go on to its neighbors, then to theirs, until a border stops you.

*Example:* the paint bucket in a drawing program.  *See also:* [loop](#loop).  *Lesson:* [L4](../trackL-gamesAndGraphics/L4_mines/README.md).

### list of lists
A list whose entries are lists. It's the simplest way to store a table: one inner list for each row.

*Example:* `grid[2][5]` is the row 2, and in it the place 5.  *See also:* [list](#list), [index](#index).  *Lesson:* [L5](../trackL-gamesAndGraphics/L5_falling_blocks/README.md).

### frame (games)
One picture of a game or a film. If about 60 of them are shown in a second, it looks like movement. (In networks and in C, the word means other things.)

*Example:* "60 fps" means 60 frames per second.  *See also:* [velocity](#velocity).  *Lesson:* [L6](../trackL-gamesAndGraphics/L6_bricks/README.md).

### velocity
How fast something moves, and in which direction. On a screen, it's two numbers: one for left and right, and one for up and down.

*Example:* `vx = 200, vy = 0` flies to the right, 200 pixels per second.  *See also:* [frame](#frame-games), [sine and cosine](#sine-and-cosine).  *Lesson:* [L6](../trackL-gamesAndGraphics/L6_bricks/README.md).

### sine and cosine
Two functions that turn an angle into a direction. They say how much of an arrow with the length 1 goes to the side, and how much goes straight on.

*Example:* at 0 degrees, nothing goes to the side (sine 0), and everything straight on (cosine 1).  *See also:* [velocity](#velocity).  *Lesson:* [L6](../trackL-gamesAndGraphics/L6_bricks/README.md).

### wrap-around
What goes out on one side comes in again on the other. In Python, `%` does it.

*Example:* four hours after 22 o'clock it's 2 o'clock: `(22 + 4) % 24`.  *See also:* [cellular automaton](#cellular-automaton).  *Lesson:* [L7](../trackL-gamesAndGraphics/L7_life/README.md).

### cellular automaton
A board of cells with a rule for each cell: it looks at its neighbors, and then all cells change at the same time.

*Example:* Conway's Game of Life.  *See also:* [wrap-around](#wrap-around).  *Lesson:* [L7](../trackL-gamesAndGraphics/L7_life/README.md).

### gravity (games)
A number that a game adds to the speed all the time, so that things fall faster and faster.

*Example:* the speed grows by 30 in each second. After half a second it has grown by 15.  *See also:* [velocity](#velocity), [frame (games)](#frame-games).  *Lesson:* [L18](../trackL-gamesAndGraphics/L18_jump/README.md).

### tunneling (games)
Something moves so fast that it's in front of a wall in one picture, and behind it in the next one. The program never saw it in the wall. The repair: cut the way into short pieces.

*Example:* a step of 3 cells jumps over a floor that's 1 cell thick.  *See also:* [collision (games)](#collision-games), [frame (games)](#frame-games).  *Lesson:* [L18](../trackL-gamesAndGraphics/L18_jump/README.md).

### interpolation
Calculating what lies between two known numbers. The nearer one counts more.

*Example:* 10 degrees at 6 o'clock and 16 degrees at 12 o'clock: at 9 o'clock it was probably about 13.  *See also:* [weights (in a triangle)](#weights-in-a-triangle).  *Lesson:* [L21](../trackL-gamesAndGraphics/L21_hills/README.md).

### reach (games)
How far a ray may fly before the program gives up and says that nothing is there.

*Example:* you can only dig a block that's less than 5 blocks away.  *See also:* [ray](#ray), [ray casting](#ray-casting).  *Lesson:* [L22](../trackL-gamesAndGraphics/L22_digger/README.md).

### shallow copy
A copy of only the outer list. The lists inside aren't copied, so the old list and the new one still share them.

*Example:* after `quick = pack.copy()`, a change to `quick[0][1]` is seen in `pack`, too.  *See also:* [list of lists](#list-of-lists), [snapshot](#snapshot).  *Lesson:* [L19](../trackL-gamesAndGraphics/L19_backpack/README.md).

### transaction
Several steps that count as one: either all of them happen, or none.

*Example:* money leaves one account and arrives in another. If the second step fails, the first one doesn't count either.  *See also:* [database](#database), [shallow copy](#shallow-copy).  *Lesson:* [L19](../trackL-gamesAndGraphics/L19_backpack/README.md).

### raise
To report an error on purpose. The function ends at once, and Python goes back through the callers until one of them catches it.

*Example:* `raise ValueError("4o isn't a number")`.  *See also:* [exception](#exception), [input validation](#input-validation).  *Lesson:* [L20](../trackL-gamesAndGraphics/L20_save_file/README.md), and catching: [5p](../course5-pythonFromZero/5p_exceptions/README.md).

## Graphics

### pixel
One dot of a picture. It has exactly one color, and it's the smallest thing that a screen can change.

*Example:* a picture of 1920 x 1080 has about two million of them.  *See also:* [frame (games)](#frame-games), [byte](#byte).  *Lesson:* [L8](../trackL-gamesAndGraphics/L8_pixels/README.md).

### bitmap (BMP)
A picture file that lists the color of each pixel, one after the other. Before that comes a header, which says how wide and how high the picture is.

*Example:* `cat.bmp`, whose first two bytes are the letters `BM`.  *See also:* [pixel](#pixel), [byte](#byte).  *Lesson:* [L8](../trackL-gamesAndGraphics/L8_pixels/README.md).

### texture
A picture that gets put on something in a game or a film: a wall, a floor, a ball.

*Example:* one small picture of bricks, repeated along a whole street.  *See also:* [u and v](#u-and-v), [sprite](#sprite).  *Lesson:* [L9](../trackL-gamesAndGraphics/L9_textures/README.md).

### u and v
A place in a texture, as two numbers from 0 to 1. u says how far from left to right, v how far from top to bottom. That way, it doesn't matter how many pixels the picture has.

*Example:* `u = 0.5, v = 0.5` is the middle of every picture.  *See also:* [texture](#texture).  *Lesson:* [L9](../trackL-gamesAndGraphics/L9_textures/README.md).

### perspective
What's far away looks smaller. On a screen, you get it by dividing by the distance.

*Example:* two rails that seem to meet in the distance.  *See also:* [ray casting](#ray-casting).  *Lesson:* [L10](../trackL-gamesAndGraphics/L10_wire_cube/README.md).

### weights (in a triangle)
Three numbers that make 1 together. They say how much each corner of a triangle counts at a certain point. With them, you can mix colors or places in a texture. The technical name is *barycentric coordinates*.

*Example:* in the middle of a triangle, all three are 1/3.  *See also:* [u and v](#u-and-v).  *Lesson:* [L11](../trackL-gamesAndGraphics/L11_textured_cube/README.md).

### back side
A side of an object that looks away from you. Drawing it would be wasted work, so a program leaves it out (*backface culling*).

*Example:* three of the six sides of a box, at least.  *See also:* [texture](#texture).  *Lesson:* [L11](../trackL-gamesAndGraphics/L11_textured_cube/README.md).

### ray
A straight line that starts at one point and flies in one direction. Programs use it to find out what you see there.

*Example:* the beam of a laser pointer.  *See also:* [ray casting](#ray-casting), [dot product](#dot-product).  *Lesson:* [L12](../trackL-gamesAndGraphics/L12_planet/README.md).

### dot product
One number that says how much two arrows point the same way. You multiply their parts in pairs, and add up. With arrows of length 1, it's 1 for the same direction, 0 for a right angle and -1 for opposite directions.

*Example:* (1, 2) and (3, 4) give 1 * 3 + 2 * 4 = 11.  *See also:* [ray](#ray), [normal](#normal).  *Lesson:* [L12](../trackL-gamesAndGraphics/L12_planet/README.md).

### normal
An arrow that points straight away from a surface. It says which way the surface looks, and so how much light it gets.

*Example:* a flagpole on flat ground.  *See also:* [dot product](#dot-product).  *Lesson:* [L12](../trackL-gamesAndGraphics/L12_planet/README.md).

### ray casting
A fast way to show a maze in 3D: for each column of the screen, one ray flies over a flat map until it meets a wall. The nearer the wall, the higher it's drawn.

*Example:* *Wolfenstein 3D* (1992).  *See also:* [ray](#ray), [fisheye](#fisheye), [BSP tree](#bsp-tree).  *Lesson:* [L13](../trackL-gamesAndGraphics/L13_maze_rays/README.md).

### fisheye
A picture in which straight lines look bent, as through the peephole in a door. In a ray caster, it comes from taking the length of the ray in place of the distance ahead.

*Example:* a straight wall that bulges in the middle.  *See also:* [ray casting](#ray-casting).  *Lesson:* [L13](../trackL-gamesAndGraphics/L13_maze_rays/README.md).

### sprite
A flat picture that stands in the game world and always turns its face to you.

*Example:* the crystals in L14, or the monsters in games of the 1990s.  *See also:* [texture](#texture).  *Lesson:* [L14](../trackL-gamesAndGraphics/L14_maze_textures/README.md).

### painter's algorithm
Paint what's far away first, and what's near over it. Then what's near covers what's behind it, all by itself.

*Example:* first the mountains, then the house, then the tree in front of it.  *See also:* [BSP tree](#bsp-tree).  *Lesson:* [L15](../trackL-gamesAndGraphics/L15_doom/README.md).

### BSP tree
A tree of walls. Each wall divides the others into those in front of it and those behind it. With that, a program finds the right order for painting from any place, without measuring distances. BSP means *binary space partitioning*.

*Example:* *DOOM* (1993) stores one for each level.  *See also:* [tree](#tree), [recursion](#recursion), [painter's algorithm](#painters-algorithm).  *Lesson:* [L15](../trackL-gamesAndGraphics/L15_doom/README.md).

### voxel
One small cube of a world that's made of cubes, as a [pixel](#pixel) is one small square of a picture. A place is three whole numbers: x, y and z.

*Example:* a world of 48 x 24 x 48 voxels has room for about 55,000 blocks.  *See also:* [pixel](#pixel), [ray](#ray).  *Lesson:* [L16](../trackL-gamesAndGraphics/L16_milocraft/README.md).

### stub
A dull stand-in for a part of a program that isn't finished yet. It gives back something simple, so that everything around it can already run and be tried out.

*Example:* a function `ground_height` that always answers 8, until somebody writes the real hills.  *See also:* [function](#function), [skeleton](#skeleton).  *Lesson:* [L16](../trackL-gamesAndGraphics/L16_milocraft/README.md).

## The stack and its defenses

### stack frame
The slice of the stack that one running function gets, holding its local variables. A new frame appears on each call and disappears when the function returns.

*Example:* `greet`'s frame holds its `char name[8]`.  *See also:* [call stack](#call-stack), [return address](#return-address).  *Lesson:* [B3i](../trackB-C/3i_the_stack/README.md).

### return address
The address a function returns to when it finishes. The CPU saves it on the stack, next to the called function's frame.

*Example:* `main` calls `greet`; the spot in `main` to carry on from is the return address.  *See also:* [stack frame](#stack-frame), [buffer overflow](#buffer-overflow).  *Lesson:* [B3i](../trackB-C/3i_the_stack/README.md).

### stack canary
A secret value the compiler puts just before the saved return address and checks before a function returns. If an overflow changed it, the program aborts with "stack smashing detected".

*Example:* `gcc -fstack-protector` turns it on; `-fno-stack-protector` turns it off.  *See also:* [return address](#return-address), [buffer overflow](#buffer-overflow).  *Lesson:* [B3j](../trackB-C/3j_protections/README.md).

### ASLR
Address space layout randomization: the operating system loads the stack, the program and the libraries at a different address each run, so an attacker can't predict where things are.

*Example:* the same local variable has a different address every time you run the program.  *See also:* [memory address](#memory-address), [stack canary](#stack-canary).  *Lesson:* [B3j](../trackB-C/3j_protections/README.md).

### NX bit
A mark on memory that says "data here may not be run as code". Microsoft calls it DEP (Data Execution Prevention). It stops an attacker's bytes in a buffer from running as instructions.

*Example:* the stack is marked no-execute.  *See also:* [buffer overflow](#buffer-overflow), [return address](#return-address).  *Lesson:* [B3j](../trackB-C/3j_protections/README.md).

## How this course works

### lesson
One small topic: read the explanation, try the demo, practise, then do a graded exercise. Older material calls lessons **items**.

*See also:* [grader](#grader), [track](#track).

### skeleton
A file the course gives you that is partly written, with gaps for you to fill in.

*See also:* [FILLMEIN](#fillmein).

### FILLMEIN
The marker for a gap you need to fill in. While a file still contains `FILLMEIN`, the grader counts that lesson as **TODO**, not as wrong.

*See also:* [skeleton](#skeleton), [grader](#grader).

### grader
The program that checks your work and prints the results table. It runs your code on test inputs and compares the results with the [reference solution](#reference-solution).
See [Checking your work](../../guide/CHECKING-YOUR-WORK.md).

*See also:* [reference solution](#reference-solution), [pytest](#pytest).

### reference solution
A finished, correct answer to a lesson, kept in a separate repo (`MiloCyberCourse-solutions`). The grader compares your results with it.
Please don't read it: working it out yourself is where the learning happens.

*See also:* [grader](#grader).

### pytest
The testing tool the grader is built on. You run the grader with `py check.py` (a shortcut for `py -m pytest`) in the terminal.

*See also:* [grader](#grader), [package](#package).

### CI
"Continuous integration": checks that run automatically on GitHub every time you push. Here, CI runs the grader; the results are under your fork's **Actions** tab.

*See also:* [grader](#grader), [GitHub](#github).

### bootstrap script
A script in `scripts/` that installs all the tools this course needs in one go.

*See also:* [script](#script).

### mentor checkpoint
A planned stop where you go over what you've learned with your mentor before moving on.

*See also:* [lesson](#lesson).

### track
Optional advanced material for after the beginner path, like computer architecture or C. Folder names start with `track`.

*See also:* [lesson](#lesson).
