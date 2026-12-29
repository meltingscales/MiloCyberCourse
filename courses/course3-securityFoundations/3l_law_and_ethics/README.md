# 3l: The law and the rules

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3l: the law and the rules**

**Time:** 20–30 min · **Before you start:** [3k: when it goes wrong: incident response](../3k_incident_response/README.md)

**Ready?** Can you put the steps of an incident in order? If not, reread [3k](../3k_incident_response/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3k: why shouldn't you wipe an infected computer right away?
   <details><summary>Answer</summary>It holds evidence of what happened and how they got in.</details>
2. From 3d: a program has more rights than it needs. Which idea does that break?
   <details><summary>Answer</summary>Least privilege.</details>
3. From 2e: whose computers may you scan for open ports?
   <details><summary>Answer</summary>Your own, or those of somebody who gave permission in writing.</details>

## Why it matters
From here on you learn things that can do harm. The difference between a security professional and a criminal isn't the knowledge: it's permission. One careless evening can cost you a career that hasn't started yet.

## You will be able to
- say when testing is allowed, and when it isn't
- read a scope
- decide what to do when you find a weak spot by accident

## New words
- **[scope](../../course0-computerFoundations/GLOSSARY.md#scope)**: the list of what you may test, how and when.
- **[responsible disclosure](../../course0-computerFoundations/GLOSSARY.md#responsible-disclosure)**: telling the owner about a weak spot privately, so it can be fixed first.

## The idea

*(This is a plain-language introduction, not legal advice. Laws differ per country, so ask somebody who knows when it matters.)*

**1. No permission, no test.** In nearly every country it's a crime to get into a computer without permission. In the United States that's the Computer Fraud and Abuse Act, in the United Kingdom the Computer Misuse Act, and other countries have their own. It mostly doesn't matter that:
* you only wanted to help
* you didn't break or take anything
* it was very easy, or there was no password

An open front door isn't an invitation either.

Permission has to come from the **owner**, in **writing**, *before* you begin. Your friend can't give you permission to test the café's Wi-Fi, and an employee can't always give it for the company.

```mermaid
flowchart TD
    A{"Is it mine, or a lab<br>made for practice?"} -->|"yes"| G["go ahead"]
    A -->|"no"| B{"Do I have the owner's<br>permission in writing?"}
    B -->|"no"| X["<b>don't</b>"]
    B -->|"yes"| C{"Is this system, this time<br>and this method in scope?"}
    C -->|"no"| Q["ask first"]
    C -->|"yes"| G
```

In words: on your own things, or a practice lab, go ahead. On anything else you need the owner's written permission, and what you do must be inside the scope. If you're not sure, ask first.

**2. The scope is the line.** The **scope** says which systems, which days, which methods, and whom to call. Everything that isn't in it is forbidden, even if it looks interesting. (That's "default deny" again, from 2h.) Professionals carry this paper with them.

Practicing is easy without breaking any rule: your own machines, this course, and websites that were built to be attacked.

**3. When you find something by accident,** stop there. Don't look how far you can get. Tell the owner privately, say what you saw, and give them time to fix it. This is called **responsible disclosure**. Many companies have a page or a file (`security.txt`) that says whom to write to. Never ask for money first: that's blackmail.

**4. Can isn't may.** In a security job you'll be *able* to read a lot: mail, files, logs, salaries. You only look when the job needs it, only as far as needed, and you don't talk about it at dinner. People's data belongs to people.
And when you make a mistake, say so. Being trusted *is* the job.

## More examples

Four more situations, with the diagram above next to you. Optional.

**1. Read a permission.** A library (made up) allows you a test:

```text
In scope:   catalog.library.example
When:       weekdays, 08:00 to 10:00
Method:     looking for old software. No guessing of passwords
```

| You'd like to | Allowed? | Why |
|---|---|---|
| look at the catalog's version on Tuesday at 09:00 | yes | system, time and method all fit |
| finish the last bit at 10:20 | no | the time is over, also when you're "nearly done" |
| try the password `library` once | no | right system, right time, wrong method |

All three have to fit. If you need more time, ask for it, and get it in writing.

**2. "It's my laptop."** You use a laptop from work every day, also at home. May you try out attack tools on it? You use it, but the *owner* is your employer. So it's not "mine" in the sense of the diagram. Ask first, or practice on a machine that you bought yourself.

**3. A good message.** As a customer, you click on "my invoices", and the site shows a list with the names of other customers too. You close the page, and write:

```text
On 3 December at 14:10 I opened "my invoices" on your website.
I saw a list with names of other customers. I didn't open any of their invoices.
I can explain how I got there. Please tell me when it's fixed.
```

It says what you saw, when, and where you *stopped*. No threat, no price, and no copy of the list.

**4. Now you.** You're repairing a colleague's PC. On the screen is a letter from the colleague's doctor, and you've already read the first line. What do you do now? What do you say in the canteen?

<details><summary>Answer</summary>

Don't read on. Minimize the letter, or better: ask your colleague to save and close their things before you begin. Next time, ask that first. In the canteen you say nothing, not even "I'm not allowed to talk about it". Your job needed the PC, not the letter.

</details>

## Try it

Many companies tell you whom to write to when you find a problem. This only reads a public page, as any visitor would:

```powershell
curl.exe https://www.google.com/.well-known/security.txt
```

Look for the line that starts with `Contact:`.

The questions use a (short) permission for a test: **[`scope.txt`](scope.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3l`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I'm only looking" | trying the door is already testing | ask for permission first |
| "my boss said it's fine" | is your boss the owner, and is it in writing? | get it on paper, with a scope |
| going on a little, to have better proof | after the first find you know enough | stop, write down what you saw, and report it |

## Explain it back
Two people do exactly the same test on a webshop. One gets paid, the other gets arrested. What's the difference?

<details><summary>One good answer</summary>Permission: the first one has it from the owner, in writing, with a scope, and stays inside it.</details>

## Stop point
✅ Good place to stop, or carry on with [3m: project: a security review](../3m_security_review/README.md).

## Optional challenge
Talk about this one with your mentor: you find out that a colleague reads other people's mail for fun. What do you do? (Not graded.)

---
← [3k: when it goes wrong: incident response](../3k_incident_response/README.md) · Next: **[3m: project: a security review →](../3m_security_review/README.md)**
