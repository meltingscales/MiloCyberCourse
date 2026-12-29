# 8c: Small commands, put together

[README](../../../README.md) › [Courses](../../README.md) › [course8](../README.md) › **8c: small commands, put together**

**Time:** 40–60 min · **Before you start:** [8b: where everything is](../8b_file_system/README.md)

**Ready?** Can you find a file, and read it with `less`? If not, reread [8b](../8b_file_system/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 8b: where are the logs on a Linux system?
   <details><summary>Answer</summary>In <code>/var/log</code>.</details>
2. From 7g: how do you begin with a log of thousands of lines?
   <details><summary>Answer</summary>With counting and questions: how many, which account, from where, when. Every answer makes the pile smaller.</details>
3. From 2f: what does the status code 404 mean?
   <details><summary>Answer</summary>The server didn't find that page.</details>

## Why it matters
In 7g you clicked through a spreadsheet. On a server there's no Excel, and the log has two million lines. With five small commands you get the same answers, in seconds.

## You will be able to
- connect commands with a pipe
- search, cut, sort and count
- save the result in a file

## New words
- **[pipe](../../course0-computerFoundations/GLOSSARY.md#pipe)**: the sign |, which gives the output of one command to the next.

## The idea

**1. Small tools.** Linux has many small commands that each do one thing. The **pipe**, `|`, connects them: what comes out of the left one goes into the right one.

| Command | Does |
|---|---|
| `grep word file` | only the lines with that word (`-c` counts them, `-v` gives the lines *without* it) |
| `head -5`, `tail -5` | the first or last 5 lines |
| `wc -l` | counts lines |
| `cut -d" " -f2` | cuts each line at the spaces, and keeps the 2nd piece |
| `sort` | sorts. `-n` by number, `-r` backwards |
| `uniq -c` | puts equal lines together, and counts them |

(On most keyboards, `|` is near Enter or left of Z, with Shift or AltGr.)

**2. The recipe that you'll use most:** *which one is there most often?* Say that `sales.txt` has a day and a product on every line:

```mermaid
flowchart LR
    A["mon bell<br>mon lock<br>tue bell"] -->|"cut -d' ' -f2"| B["bell<br>lock<br>bell"] -->|"sort"| C["bell<br>bell<br>lock"] -->|"uniq -c"| D["2 bell<br>1 lock"] -->|"sort -nr"| E["2 bell<br>1 lock<br><i>(biggest first)</i>"]
```

In words: cut out the column that you want, sort it so equal lines stand together, count them, and sort by number, the biggest first. The first `sort` is needed because `uniq` only compares a line with the one before it.

```bash
cut -d" " -f2 sales.txt | sort | uniq -c | sort -nr | head -3
```

Build such a line **step by step**: first only the `cut`, look, then add the next one.

**3. Keep the result.** `>` writes the output to a file. **If the file exists, the old text is gone**, without a question. `>>` adds at the end. So never write to the file that you're reading from.

## More examples

Would you like to see a pipe grow, step by step? This small log is made up: the time, a person, and the door that they opened. The outputs are real.

```
07:58 ines front
08:01 karl front
08:03 ines cellar
08:15 omid front
09:40 ines cellar
12:02 karl garden
12:31 karl front
13:05 ines cellar
17:10 omid front
18:22 karl cellar
```

**1. With, and without.** `grep cellar doors.log` gives the four lines with that word. `grep -v front doors.log | wc -l` gives `5`: all lines *without* "front", counted. That's the cellar and the garden together.

**2. What happens without `sort`?** Which door is used most?

```
$ cut -d" " -f3 doors.log | uniq -c
      2 front
      1 cellar
      1 front
      1 cellar
      1 garden
      ...
```

"front" comes again and again. `uniq` only saw the first two together. Now with both sorts:

```
$ cut -d" " -f3 doors.log | sort | uniq -c | sort -nr
      5 front
      4 cellar
      1 garden
```

If a name is in your result twice, you forgot the first `sort`.

**3. Why `-n`?** A file has the numbers 9, 120 and 30. `sort` gives `120`, `30`, `9`: it compares letter by letter, and 1 comes before 3. `sort -n` gives `9`, `30`, `120`: it compares them as numbers. That's the same trap as with versions (4e).

**4. Now you.** "Who goes into the cellar most often?" Build the line in your head, one piece after the other. What does each piece do?

<details><summary>Answer</summary>

```
$ grep cellar doors.log | cut -d" " -f2 | sort | uniq -c | sort -nr
      3 ines
      1 karl
```

First only the lines about the cellar, then only the second column (the person), then sort, count, and put the biggest first. The filter comes first: after the `cut`, the door isn't in the line any more, so you couldn't search for it.

</details>

## Try it

Make the practice folder. In Ubuntu:

```bash
cd ~/course/courses/course8-linux
python3 linux_lab.py start 8c
```

The last lines tell you where it is. Go there with the `cd` line that you see.

```bash
head -3 visits.log
grep contact visits.log | head -3
grep -c contact visits.log
cut -d" " -f3 visits.log | sort | uniq -c | sort -nr | head -5
```

**You should see** lines with a time, an address, the word GET, a page and a status (2f). Then how often somebody looked at the contact page. The last line counts the *third* column, and that's boring: it's GET everywhere. You need other columns.

## Your turn

Mia asks: *"Who looks at our website all the time? And what do people look for that we don't have?"*

1. Answer q1 to q5 with commands.
2. Make a file `not-found.txt` with all lines that have the status 404.
3. Make a file `top3.txt` with the three addresses that visited most, with their numbers, the biggest first.

**Check the folder** as often as you like, from inside it: `./check`. When everything has an `x`, you get a code.

Write the answers in [`answers.txt`](answers.txt), save, and check in PowerShell, from the main course folder: `py check.py 8c`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `grep 404` gives too much | 404 can also be a part of something else | search for `" 404"`, with the space in front |
| `uniq -c` shows the same address many times | the lines weren't sorted | `sort` before `uniq` |
| the terminal waits, and does nothing | you forgot the file name, so the command waits for your keyboard | `Ctrl+C`, and again |
| the log is empty | you wrote to it with `>` | `python3 linux_lab.py again 8c` in `~/course/courses/course8-linux` |

## Explain it back
Explain the pipe to somebody who cooks.

<details><summary>One good answer</summary>One person washes the vegetables, gives them to the next one who cuts them, and the third one cooks. Everybody does one thing, and passes it on.</details>

## Stop point
✅ Good place to stop, or carry on with [8d: who may do what with a file](../8d_permissions/README.md).

## Optional challenge
At what time did the suspicious address come? Make a list of its first and last line, with `grep`, `head -1` and `tail -1`. (Not graded.)

---
← [8b: where everything is](../8b_file_system/README.md) · Next: **[8d: who may do what with a file →](../8d_permissions/README.md)**
