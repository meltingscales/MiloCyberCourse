# 7k: Project: the wrong bank account

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7k: project: the wrong bank account**

**Time:** 75–120 min · **Before you start:** [7j: one timeline from three clocks](../7j_timeline/README.md)

**Ready?** Can you bring times from two clocks to one? If not, reread [7j](../7j_timeline/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7j: what do you do with the times of different computers, before you sort them?
   <details><summary>Answer</summary>Turn them all into UTC, and correct clocks that are wrong.</details>
2. From 7f: which group had the right to change files in S:\Templates?
   <details><summary>Answer</summary>Everyone.</details>
3. From 3k: which step comes first after you've found out that something is wrong?
   <details><summary>Answer</summary>Contain: stop it from getting worse.</details>

## Why it matters
This is a real kind of crime, and one of the most expensive ones: no virus, no broken computer, only one changed line in a document. You have everything you need to solve it.

## You will be able to
- work through a whole case, from the first mail to the report
- combine what you find in different sources
- write a report that a director can use

## The idea

> 🎫 **From Tom, in the workshop, 15 December, 08:20:** "Bay Cycling just called. They ask why our bank account number is new. We didn't change anything!"

You don't need anything new. You need a way to work, so that you don't jump to an answer:

```mermaid
flowchart LR
    A["<b>1. the way in</b><br>mail, link,<br>certificate<br>(7a, 7b, 7d)"] --> B["<b>2. inside</b><br>logins, files<br>(7g, 7h, 7f)"] --> C["<b>3. the damage</b><br>hashes: what<br>was changed?<br>(7e)"] --> D["<b>4. now what?</b><br>contain, tell,<br>repair (3k)"]
```

In words: first, how did they get in? Then, what did they do inside? Then, what did they change? And last, what do we do now?

Three habits of a good investigator:
* **Write down each fact with its source** when you find it, and not afterwards.
* **Look for what does *not* fit.** An address that isn't from the office. A file that changed at a strange moment.
* **Ask "and then?"** after every step, until the log ends.

## More examples

A much smaller case, to see the way of working once before you start. It's made up, and it has another kind of beginning and end than Tom's.

> 🎫 **From the City Museum, 10 March, 09:00:** "On our website it says that we're closed all week. We aren't!"

**1. Facts, one by one, each with its source.** All times are UTC, and the museum's own addresses start with `10.8.1.`.

| Time | Fact | Source |
|---|---|---|
| 9 March 20:14:02 | login ok, account `eva`, from 198.51.100.9 | log of the website |
| 9 March 20:16:45 | the page `hours.html` changed, by `eva` | log of the website |
| 9 March 20:17:30 | logout, `eva` | log of the website |
| 10 March 09:00 | the museum calls | the ticket |

**2. What does not fit?** The address isn't one of the museum's. No failed logins before it, so nobody was guessing: whoever it was *knew* the password. And one question to the office changes everything: Eva was a volunteer, and she left in January. Her account still works.

**3. "And then?"** After the change there's only a logout. No other page changed, no file was read. That's a result too, and it belongs in the report: "In this log, there are no other actions by this account on 9 March." It's better than "nothing else happened", because you only know this one log.

**4. Now you.** A colleague writes in the report: "Eva took revenge, because she had to leave." Rewrite the sentence so that it's a fact. Then write one line for *what we don't know*, and one for *what has to change*.

<details><summary>Answer</summary>

Fact: "On 9 March at 20:16:45 UTC, the account `eva` changed `hours.html`, from the address 198.51.100.9 (source: log of the website)."

Don't know: "Whether it was Eva herself, or somebody else who has her password. Why the page was changed."

Has to change: "When somebody leaves, their account is turned off on the same day, and one person is responsible for that." The system allowed it, whoever it was.

</details>

## Your turn

**Part 1: the way in.** Pia remembers a mail from yesterday: [`mail.txt`](mail.txt). A colleague saved the certificate of the page behind the link: [`certificate.txt`](certificate.txt). Questions q1 to q3 in [`answers.txt`](answers.txt).

**Part 2: inside.** [`log.txt`](log.txt) has the lines of two days, all in UTC. Questions q4 to q8.

**Part 3: the damage.** The hashes of the folder with templates, two weeks ago and today: [`hashes.txt`](hashes.txt). You'll also need [`permissions.txt`](../7f_permissions/permissions.txt) from 7f. Questions q9 to q11.

**Part 4: now what?** Questions q12 to q15.

Save, then check from the main course folder: `py check.py 7k`.

**For your portfolio (not graded): the report.** One or two pages for Ruth, the director:

> * **In three sentences:** what happened, how bad it is, and what has been done
> * **Timeline:** time in UTC, fact, source. About ten lines, from the mail to the phone call
> * **How they got in, and why it worked:** the mail, the missing second factor, the folder that everybody could change
> * **What we don't know yet:** there's always something
> * **What to do:** today, this week, this quarter. One owner for each step
> * **Dangerous links:** written safely (7a)

Nothing in it is real, so you can show it to anybody, also in a job interview. **Bring it to your mentor: this is the checkpoint of this course.**

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| the case is solved after "Pia clicked" | that's only the beginning | go on: login, files, change, invoices |
| Pia gets the blame | then nobody reports the next one | write what the *system* allowed: no MFA, an open folder |
| repairing the template first | the attacker still has the password, and customers are still paying | block the account, stop the invoices, call the customers |

## Explain it back
The template is repaired. Why isn't the case closed?

<details><summary>One good answer</summary>The attacker still knows Pia's password, the folder is still open to everybody, two customers have a false invoice, and the file with customers was read. Each of those needs its own step.</details>

## Stop point
✅ Good place to stop, or carry on with [7l: the assessment](../7l_assessment/README.md).

## Optional challenge
Write the short text that Ruth can read out to Bay Cycling on the phone: honest, clear, and in four sentences. (Not graded.)

---
← [7j: one timeline from three clocks](../7j_timeline/README.md) · Next: **[7l: the assessment →](../7l_assessment/README.md)**
