<!--
Plain-text extraction of docs/Milo_Cyber_Course_Curriculum_Feedback.docx, kept so AI agents can read it.
The .docx is the original. The wording is unchanged; only the formatting was converted to Markdown.
The roadmap that answers this feedback is docs/REVAMP-ROADMAP-2026.md.
-->

# Feedback and Development Recommendations for the Milo Cyber Course

*A proposed beginner-to-advanced curriculum sequence*

Prepared by Milo Dixon
December 17, 2026
Repository reviewed: MiloCyberCourse

Henry,

First, I want to say that I am genuinely impressed by how much thought and work you have put into this. The autograding system, hands-on exercises, cyber-related datasets, and overall ambition are all really cool. I can see the shape of something that could become an excellent personalized course.

I have been trying to understand why I feel so overwhelmed by it, and I think I have identified the main issue: the current course is designed for someone who already has the foundations of a junior programmer or first-year computer-science student, even though I have asked you to assume that I am beginning with basic everyday computer literacy.

That does not mean I think the eventual standard should be lowered. I am interested in learning difficult material, and I understand that cybersecurity will require it. What I need is a more gradual path to the existing material.

## Executive Summary

- The current repository is strongest as a hands-on lab and assessment framework, but it does not yet function as a complete beginner course.
- The onboarding process requires several developer skills before those skills have been taught.
- The programming sequence introduces too many new concepts at once and frequently relies on outside research to supply the instruction.
- The next development stage should add computer, terminal, networking, security, and programming foundations before the current advanced material.
- The rigor and long-term destination can remain unchanged; the course needs a staircase to that destination.

## What the Current Course Already Does Well

The underlying design has several real strengths that are worth preserving. The improvements I am proposing are intended to make those strengths accessible to a true beginner, not to replace them.

- **Hands-on practice.** The course expects the learner to create, run, test, and revise work instead of only reading about concepts.
- **Immediate feedback.** The autograder provides a clear way to confirm whether an exercise produces the expected result.
- **Relevant projects.** The log analysis, phishing, password, data, and automation exercises connect programming to practical security work.
- **Safe practice data.** The synthetic logs, reserved domains, and documentation IP ranges create a responsible environment for security exercises.
- **Long-term ambition.** The progression toward programming, computer architecture, exploitation, and data structures could eventually create unusually deep technical knowledge.
- **Personal investment.** The course is being designed specifically for me, which gives it the potential to connect new concepts to work and projects I already understand.

## Where the Current Baseline Becomes Overwhelming

Before I can complete the first substantive lesson, I am already expected to interact with many tools and concepts that are normally taught as part of the foundation:

- GitHub repositories, forks, and Actions
- Cloning, commits, branches, merges, remotes, and HEAD
- Command-line navigation and shell commands
- SSH key pairs and the SSH agent
- VS Code and its integrated terminal
- Python installations and interpreters
- pip, virtual environments, and pytest
- Administrator or sudo access
- Eventually WSL, GCC, Java, Logisim, and LC-3 tools

Many of these subjects are mentioned somewhere in the repository, but the course environment requires me to use several of them before I have developed a mental model for what they are.

### The Onboarding Is Circular

Course 0 is intended to teach Git, but I already need to fork, clone, open, navigate, edit, commit, push, and understand the repository structure in order to complete Course 0. For someone familiar with development, those are routine setup steps. For me, they are part of the subject matter.

### The Programming Jumps Are Too Large

The Python progression illustrates the same problem. Lesson 1a begins gently with entering expressions in the REPL. Lesson 1b then asks me to implement functions involving dictionaries, exceptions, loops, tuple handling, type introspection, truthiness, parameters, and return values. By the slot-machine exercise, I am encountering type annotations, randomness, sets, validation, exception handling, environment variables, loops, and multiple interacting functions.

All of these concepts are learnable. The difficulty is that the course often presents them as things I need to research in order to finish an exercise instead of concepts that have first been explicitly taught, demonstrated, and practiced.

### An Autograder Cannot Diagnose Every Beginner Problem

The autograder can tell me whether the result is correct, but it cannot necessarily tell me which kind of problem I am experiencing:

- I misunderstood the programming concept.
- I am working in the wrong directory.
- My environment was configured incorrectly.
- I misread the assignment.
- I made a syntax error.
- I am missing a prerequisite concept.
- The exercise is simply too advanced for my current stage.

The advice to skip an exercise and return later is useful for an experienced learner, but a beginner does not yet know what should be skipped, what is expected knowledge, or what needs to be learned before returning.

## Recommended Development Direction

For the next development stage, I suggest treating the current repository primarily as the eventual lab and assessment system, then building a more explicit instructional layer underneath it. The advanced exercises can remain, but they should be reached through a defined beginner path.

### Recommended Curriculum Sequence at a Glance

| Stage | Focus | Intended outcome |
|---|---|---|
| Course −1 | Computer Foundations | Build a basic mental model of computers, operating systems, files, programs, users, and troubleshooting. |
| Course 0 | Terminal and Filesystem Foundations | Learn to navigate and control a computer through the shell without assuming command-line experience. |
| Course 1 | Internet and Network Foundations | Understand clients, servers, IP addresses, DNS, ports, protocols, and web requests. |
| Course 2 | Security Foundations | Learn the language and reasoning model of cybersecurity before performing technical security work. |
| Course 3 | Editor and Development Environment | Learn VS Code, source files, interpreters, execution, and basic error reading. |
| Course 4 | Programming From Zero | Develop Python skills one concept at a time through explanation, demonstration, guided practice, and assessment. |
| Course 5 | Git and GitHub | Learn version control after creating ordinary files and programs worth tracking. |
| Course 6 | Practical Beginner Cybersecurity | Apply foundational knowledge to recognizable security tasks and build early confidence. |
| Course 7 | Linux, Systems, and Administration | Understand users, permissions, services, processes, logs, SSH, and system hardening. |
| Course 8 | Data and Security Automation | Use Python and spreadsheets for logs, reports, incident timelines, and security analysis. |
| Later tracks | Technical Specialization | Move into architecture, assembly, C, exploitation, data structures, web security, cryptography, and other advanced areas. |

## Detailed Proposed Learning Sequence

### Course −1: Computer Foundations

This section should assume only ordinary PC use. Its purpose is to give me a mental model of what the computer is doing before asking me to control it through developer tools.

- What an operating system does
- Files, folders, extensions, and applications
- The difference between a file and a program
- Local versus remote resources
- Downloads versus installations
- Processes and running programs
- User accounts and administrator privileges
- Basic troubleshooting and how to read an error without treating it as total failure
- A glossary of recurring technical terms

### Course 0: Terminal and Filesystem Foundations

Before Git, I need a small course devoted entirely to the terminal. Exercises should happen in a disposable practice folder so I can experiment without worrying that I will damage something important.

- What a terminal and shell are
- What the prompt means
- Commands and arguments
- The current working directory
- Absolute and relative paths
- pwd, ls, cd, mkdir, cp, and mv
- Opening a file and running a program from the terminal
- What PATH means at a basic level
- Why command not found happens
- Why a command may work in one directory but not another
- The differences among PowerShell, Command Prompt, Git Bash, WSL, and a Linux shell

### Course 1: How the Internet and Networks Work

This should come early because it gives cybersecurity a concrete context. Exercises can use familiar scenarios such as opening a website, connecting to Wi-Fi, or troubleshooting why a service is unreachable.

- Clients and servers
- Local networks versus the internet
- IP addresses and routers
- DNS
- Ports and protocols
- TCP and UDP at a conceptual level
- HTTP and HTTPS
- URLs and domain names
- What happens after I enter a website address
- Requests and responses
- Public versus private IP addresses
- Firewalls and basic traffic concepts

### Course 2: Security Foundations

Before exploitation or security programming, I need the language and reasoning model of cybersecurity so I can understand why later exercises matter.

- Assets, threats, vulnerabilities, exploits, and risk
- Controls and mitigations
- Attack surfaces
- Authentication versus authorization
- Confidentiality, integrity, and availability
- Least privilege and defense in depth
- Encryption versus encoding versus hashing
- Password storage and multifactor authentication
- Patching and backups
- Phishing and social engineering
- Logs and why they matter
- Basic incident-response thinking
- Legal and ethical boundaries

### Course 3: Editor and Development Environment

The development tools should be introduced independently before they are required for graded programming assignments.

- What source code is
- What VS Code does
- Opening an entire folder versus a single file
- The file explorer, editor, terminal, and output panels
- Creating and saving a file
- File extensions
- Running one program
- Selecting the correct Python interpreter
- Installing an extension
- Reading a simple error message
- Syntax highlighting and line numbers
- Breakpoints and debugging after basic execution makes sense

A guided setup verification would also help confirm that every component is installed and working before I continue.

### Course 4: Programming From Zero

Python should be taught one concept at a time, with small exercises between concepts. A possible order is:

- print()
- Numbers and strings
- Variables
- Basic operators
- User input
- Converting between strings and numbers
- Comparisons
- Booleans
- if and else
- Lists
- Loops
- Functions
- Parameters and return values
- Dictionaries
- Tuples and sets
- Errors and exceptions
- Imports and modules
- Reading and writing files
- Breaking a larger problem into functions
- Debugging a small program

Each programming lesson could follow the same learning cycle:

1. Explain the concept in plain language.
2. Show a tiny working example.
3. Ask me to predict what a second example will do.
4. Give me a partially completed guided exercise.
5. Give me a small independent exercise.
6. Run the autograder.
7. Explain common failure messages.

The current addition program, slot machine, debugger work, and GUI projects would then become excellent milestones after their required concepts have been taught.

### Course 5: Git and GitHub

Git will make more sense after I have created ordinary files and programs worth tracking. The course should first explain the problem version control solves, then introduce its working model.

- A repository as a project with recorded history
- The working directory, staging area, and commit history
- git status, git add, git commit, git log, and git diff
- Branches and merging
- Local versus remote repositories
- push and pull
- GitHub forks
- Merge conflicts
- SSH keys

I would also suggest allowing GitHub Desktop or VS Code's source-control interface during the first few lessons. The command line can become the expected method later, once I understand the underlying model. Using a GUI first would not prevent me from learning industry tools; it would let me see the concepts before memorizing commands. The current Git course could then become the final assessment for this section.

### Course 6: Practical Beginner Cybersecurity

I would like to encounter recognizably cyber-focused work relatively early. That would give me early victories connected to the actual subject I am trying to learn.

- Identify suspicious URLs
- Compare secure and insecure passwords
- Examine browser certificate information
- Interpret a simple login log
- Recognize repeated failed-login attempts
- Review basic file permissions
- Identify phishing indicators
- Explain why a software update matters
- Create a basic incident timeline
- Distinguish authentication from authorization failures
- Use hashes to verify that a file changed
- Observe DNS and HTTP requests with beginner-friendly tools

### Course 7: Linux, Systems, and Administration

After the terminal and networking foundations, WSL, Linux virtual machines, and remote systems would have enough context to become educational rather than simply another layer of setup.

- Linux filesystem layout
- Users and groups
- File permissions
- Processes and services
- Package managers
- Environment variables
- Logs
- SSH
- Basic system configuration
- Ports and listening services
- Service accounts
- Scheduled tasks
- Basic hardening

### Course 8: Data and Security Automation

The current Python and Excel material fits especially well here. This stage could become a bridge between my existing process, operations, spreadsheet, and automation experience and more technical cybersecurity work.

- CSV files
- Log parsing
- Counters and summaries
- Authentication-log analysis
- Password-dataset analysis
- Phishing scoring
- Charts
- Excel reports
- Incident timelines

### Later Specialization Tracks

The existing advanced material does not need to disappear. It should be clearly labeled as later computer-science or specialization work rather than part of the immediate beginner path.

- Logic gates and computer architecture
- LC-3 assembly
- C and memory management
- Buffer overflows and command injection
- Data structures and Big-O
- Web application security
- Cryptography
- Reverse engineering
- Malware analysis
- Cloud security
- Detection engineering
- Penetration testing

LC-3, C, and B-trees may be valuable for particular security paths, but they do not need to be immediate prerequisites for determining whether cybersecurity interests me or for building useful beginner skills.

## Recommended Lesson Structure

Each lesson would be easier to use if it consistently included the following elements:

- **Assumed knowledge.** State exactly what I should already understand before beginning.
- **Learning objectives.** State what I should understand or be able to do afterward.
- **New vocabulary.** Define the terms introduced in the lesson.
- **Concept explanation.** Teach the subject directly instead of relying primarily on external links.
- **Demonstration.** Show a completed example and explain why it works.
- **Guided practice.** Provide a partially completed exercise with prompts.
- **Independent exercise.** Use the graded task to test understanding after practice.
- **Common errors.** Explain likely failure messages and what they usually mean.
- **Estimated time.** Help me distinguish normal effort from being stuck.
- **Stop point.** Give me a clear indication that I have completed enough for one session.
- **Optional challenge.** Offer advanced exploration without making it block progression.

### Separate Instruction, Practice, and Assessment

The course should explicitly distinguish among three different functions:

- Instruction that teaches and explains the concept
- A guided lab where I practice the concept with support
- An independent assessment where I prove that I understand it

The repository currently handles the third function especially well and contains the beginnings of useful labs, but a true beginner needs more of the first function before being evaluated.

### Make the Default Path Explicit

Instead of telling a beginner that most items can be completed in any order, the course should identify a clear default path and make prerequisite relationships visible. Optional exploration can remain flexible, but I need to know when one concept depends on another.

### Add Progress and Mentor Checkpoints

A simple progress map could show:

- Where I am in the curriculum
- What I have completed
- Which concepts I have learned
- What the current lesson unlocks
- Which lessons are core and which are optional
- When I should stop and review the material with you

Short mentor checkpoints would be especially useful after environment setup, terminal foundations, networking, the first programming module, Git, and the first practical security project.

## Suggested Priorities for the Next Development Stage

If the full redesign is too large to do at once, I think the next development stage could focus on the following priorities in order:

1. Write a precise learner profile that assumes ordinary computer use but no programming, terminal, Git, Linux, or networking knowledge.
2. Build Course −1 and the terminal foundations course before adding more advanced material.
3. Create a guided setup check that verifies each required tool individually and explains its purpose.
4. Break the current Python course into smaller lessons with only one or two new concepts per exercise.
5. Move Git behind the initial computer, terminal, editor, and programming orientation, or provide a no-Git onboarding route.
6. Add early practical security exercises so the course feels connected to cybersecurity before assembly and C.
7. Label LC-3, C, exploitation, and data structures as later or specialized tracks.
8. Add assumed knowledge, objectives, vocabulary, estimated time, common errors, and stop points to every lesson.
9. Test the beginner path by watching me attempt it without silently filling in missing steps for me, then revise wherever I get blocked.

## Closing Perspective

I am giving you this much detail because I do want to learn from you and because I think the project is worth developing. I am not asking you to make the material less rigorous or avoid difficult subjects. I am asking for the curriculum to begin at the entrance and build a staircase to the level you want me to reach.

I think you are accurately judging what I could eventually become capable of. The disconnect is that the current course assumes I already know much of what I am coming to you to learn.

— Milo
