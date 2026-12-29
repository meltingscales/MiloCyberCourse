# course8: Linux, systems and administration

[README](../../README.md) › [Courses](../README.md) › **course8: Linux, systems and administration**

A real Linux on your own PC, from the first prompt to a server that somebody broke into. You learn how it's built, how to look after it, and how to see that something is wrong.

**Before you start:** [course6: Git](../course6-git/README.md) and [course7: practical security](../course7-practicalSecurity/README.md). You don't need to know how to program.
**Total time:** about 11–17 hours, spread over several sessions.
**With your mentor:** the installation in 8a (every PC is a little different), and your report from 8n.

```mermaid
flowchart LR
    A["8a, 8b, 8c<br>find your way,<br>read a log"] --> B["8d, 8e<br>permissions<br>and users"] --> C["8f, 8g, 8h<br>programs, processes,<br>scripts"] --> D["8i, 8j<br>services and<br>tasks"] --> E["8k, 8l<br>logs and SSH"] --> F["8m, 8n<br>make it safer,<br>investigate"] --> G["8o<br>assessment"]
```

In words: first find your way and read what's there. Then who may do what. Then how programs are installed, run and written. Then what runs by itself. Then who comes in from outside. 8m and 8n need all of it, and 8o checks what stuck.

| # | Lesson | You'll learn | Time |
|---|--------|--------------|------|
| 8a | [Linux on your own PC](8a_first_steps/README.md) | installing Ubuntu in WSL, reading the prompt, the bridge between Windows and Linux | 45–90 min |
| 8b | [Where everything is](8b_file_system/README.md) | one tree, `/etc`, `/home`, `/var/log`, hidden files, `find` | 30–45 min |
| 8c | [Small commands, put together](8c_pipes/README.md) | `grep`, `cut`, `sort`, `uniq`, the pipe: a log without a spreadsheet | 40–60 min |
| 8d | [Who may do what with a file](8d_permissions/README.md) | reading `rwxr-x---`, `chmod`, and why never 777 | 40–60 min |
| 8e | [Users, groups and sudo](8e_users_and_sudo/README.md) | `/etc/passwd`, groups, a shared folder, `sudo`, service accounts | 35–50 min |
| 8f | [Installing programs](8f_packages/README.md) | `apt`, signed packages, security updates | 25–40 min |
| 8g | [Processes, and how to stop them](8g_processes/README.md) | `ps`, `kill`, and a false part of the system | 30–45 min |
| 8h | [Variables and a first script](8h_variables_and_scripts/README.md) | `$PATH`, `export`, quotes, a script of four lines | 40–60 min |
| 8i | [Services and ports](8i_services/README.md) | `systemctl`, a service that doesn't start, who can reach a port | 45–70 min |
| 8j | [Scheduled tasks](8j_scheduled_tasks/README.md) | `cron`, five fields, and a task that doesn't belong there | 30–45 min |
| 8k | [Reading a server's logs](8k_logs/README.md) | `auth.log` and the journal: loud or dangerous? | 40–60 min |
| 8l | [Your own SSH server](8l_ssh_server/README.md) | keys on your own server, no passwords, not locking yourself out | 45–70 min |
| 8m | [Making a server safer](8m_hardening/README.md) | a list of questions, and an old server to tidy up | 45–70 min |
| 8n | [Project: somebody was on the server](8n_project/README.md) | a break-in: the way in, the ways back, a repair and a report | 75–120 min |
| 8o | [The assessment](8o_assessment/README.md) | 18 questions and a server to repair, in two versions | 60–100 min |

## How it works

* **Two windows.** In **Ubuntu** you do the exercises. In **PowerShell** (or VS Code) you write `answers.txt`, and check with `py check.py 8b`, as always. Both look at the same course folder. (On Linux or a Mac: `python3 check.py 8b`.)
* The program [`linux_lab.py`](linux_lab.py) makes small practice folders in your Linux home folder, in `~/linux-practice`. It works offline, and never uses sudo.
  ```bash
  cd ~/course/courses/course8-linux
  python3 linux_lab.py start 8d     # make the practice folder of a lesson
  python3 linux_lab.py again 8d     # start over. Your old folder is kept
  ```
* In a practice folder, `./check` (or `../check`) looks at what you did, and says what's still missing. When it's right, you get a code for the lesson's `answers.txt`.
* In 8e, 8f, 8i, 8j and 8l you change your *real* Ubuntu: a user, a program, a service. That's fine: it's your own system for practising. The lessons say how to clean up. **Don't do them on a computer that somebody needs.**
* Did you break it completely? Your work is safe in the course folder, on the Windows side. In PowerShell, `wsl --unregister Ubuntu` deletes this Ubuntu **with everything in it**, and then 8a starts again.

**Next course:** [course9: data and security automation](../course9-dataAutomation/README.md), once you've also done [course5](../course5-pythonFromZero/README.md). Or an optional track: [trackB (C)](../trackB-C/README.md) uses the same Ubuntu, after course5.

## Connects to

* **[course1](../course1-terminal/README.md):** the same ideas in PowerShell. 1g's table is the dictionary between the two.
* **[course2](../course2-networks/README.md):** 2e's ports and 2b's localhost decide in 8i who can reach a service.
* **[course3](../course3-securityFoundations/README.md):** 8m is 3c and 3d on a real system, and 8n follows 3k.
* **[course6](../course6-git/README.md):** 6k's key opens your own server in 8l. Settings in Git make every change on a server visible.
* **[course7](../course7-practicalSecurity/README.md):** 7f's permissions, 7g's patterns and 7j's time zones come back in 8d and 8k, by typing.
* **[trackF (PowerShell)](../trackF-powershell/README.md):** its pipeline passes objects, and Linux passes text. The idea is the same.
* **[trackB (C)](../trackB-C/README.md)** compiles and breaks programs in this Ubuntu.
* **[course9](../course9-dataAutomation/README.md)** lets a program do 8c's counting: 9c reads a web server's log, and 9d is 8k as a program.
* The [concept map](../../docs/CONCEPT-MAP.md) shows every link between courses.
