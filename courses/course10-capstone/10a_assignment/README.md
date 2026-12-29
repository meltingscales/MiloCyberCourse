# 10a: The assignment

[README](../../../README.md) › [Courses](../../README.md) › [course10](../README.md) › **10a: the assignment**

**Time:** 60–90 min · **Before you start:** [course9](../../course9-dataAutomation/README.md)

**Ready?** Can you say what "in scope" means, with an example? If not, reread [3l](../../course3-securityFoundations/3l_law_and_ethics/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3l: who can give you permission to test a computer, and in what form?
   <details><summary>Answer</summary>The owner, in writing, before you begin.</details>
2. From 7k: when do you write down the source of a fact?
   <details><summary>Answer</summary>At the moment when you find the fact, and not afterwards.</details>
3. From 9d: a server's log has hundreds of failed logins. Which lines are more important?
   <details><summary>Answer</summary>The ones with <code>Accepted</code>: a login that worked. Then you look at who it was, and from where.</details>

## Why it matters
Most mistakes in security work are made in the first hour. Somebody tests a system that wasn't theirs to test, or believes the first story that they hear. Both are hard to repair later.

## You will be able to
- read a permission, and decide what's allowed, forbidden, or a question
- tell what you know from what you were told
- ask a client a question that gets an answer

## New words
- **[assumption](../../course0-computerFoundations/GLOSSARY.md#assumption)**: something that you treat as true, although nobody has checked it.

## The idea

**1. The paper decides.** Before every step, you ask 3l's question: is this system, this moment and this method on the paper? There are three answers, and not two:

```mermaid
flowchart TD
    S["something that<br>you'd like to do"] --> A{"what does the<br>paper say?"}
    A -->|"it's on the list"| Y["<b>yes</b><br>do it, and note it down"]
    A -->|"it sends you to<br>somebody first"| Q["<b>ask</b><br>in writing, and wait"]
    A -->|"it's forbidden, or<br>not on the list"| N["<b>no</b><br>tell the client if<br>it seems important"]
```

In words: if it's on the list, do it and write down that you did. If the paper says that you have to ask somebody first, ask and wait for the answer. If it's forbidden or not on the list, don't do it. You may always *tell* the client that something seems to be missing in the scope.

Friendly people will offer you more than the paper does. "Just use my password" is meant well. But Leo can't give away what isn't his, and only the person who signed can change the paper. A kind answer: *"Thanks! I'm not allowed to, and it protects both of us. I'll ask Dana if I need it."*

**2. Every source has an owner and an age.** You get papers from different people, and they don't agree. That's normal. For each one, ask:

| Ask | Because |
|---|---|
| Who wrote this, and how could they know? | an office manager knows the phone calls, and not the settings of a server |
| When? | a map of the network from last year shows last year's network |
| Did they *see* it, or do they *think* it? | "I think", "it's clear that" and "as far as I know" are signs |

Don't correct people, and don't pick the one that you like best. Write both versions down, and look for something that decides it.

**3. When something is missing.** You'll never have everything. So keep three lists from the first minute on:

| List | Example (from another case) |
|---|---|
| **What we know** (with the source) | the door was opened at 07:58 (log of the door) |
| **What we assume** | the clock of the door was right. *Check it on Monday* |
| **What we have to ask** | who has card 17? |

Then go on with the rest, and say in your report what was missing. Never wait in silence, and never fill a hole with a guess.

**A good question** asks for *one* thing, says *why*, and *by when*:

> "Was card 17 still in use on 4 May? It opened the door at 07:58, and I'd like to know if that was normal. Could you tell me by Thursday?"

"Can you send me everything about the doors?" gets you either nothing or four hundred pages.

## Try it

**Where:** the folder [`case-a`](../case-a/). **Goal:** know the client before you touch the evidence. Read in this order, with a piece of paper for the three lists:

1. [`scope.txt`](../case-a/scope.txt): twice. Underline the days, the hours, and every "not".
2. [`mail.txt`](../case-a/mail.txt): two mails, from Leo and Amir. Put a mark at everything that somebody *thinks*.
3. [`network.txt`](../case-a/network.txt): the computers. Look at its date.
4. [`earlier-report.txt`](../case-a/earlier-report.txt): what somebody else found half a year ago. Only read it. You'll check it in 10b.

This is the client's network:

```mermaid
flowchart LR
    I["the internet"] --> W["WEB01<br>the website"]
    H["people who<br>work at home"] --> R["REMOTE01<br>the door"]
    R --> E["REC01<br>the records"]
    P["PCs in<br>the clinic"] --> E
    E -->|"every night"| B["BACKUP"]
    T["PAY01, the payment<br>terminal of Till Partners"]
```

In words: everybody can reach the website. Who works at home goes through REMOTE01, and from there to REC01, the program with the records. The PCs in the clinic reach REC01 directly. A copy goes to BACKUP every night. The payment terminal belongs to another company, and nothing in the drawing leads to it.

**You should have** at least five points on "What we have to ask" at the end.

## Your turn

1. Answer the questions in [`answers_a.txt`](answers_a.txt), with the papers next to you. Save, and check from the main course folder: `py check.py 10a`.
2. **For your mentor (not graded):** make a file `questions.md` in this folder. Write your three lists in it, and the **three** questions that you'd send first: to whom, why, and by when.

For a retake, do the same with [`case-b`](../case-b/) and [`answers_b.txt`](answers_b.txt).

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "Leo works there, so he may allow it" | he isn't the one who signed | last lines of `scope.txt`: who can change the paper? |
| "yes, because it's harmless" | you're judging the danger, and not the paper | days and hours count too |
| everything on the list of facts comes from a mail | those are words of a person, and not evidence | write: "Leo says that ..." |
| you open the folder `evidence` and begin to count | that's 10b and 10c. It's tempting | finish the three lists first: they tell you what to look for |

If you've been at this for more than three hours, stop and ask your mentor. That's information, and not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 10a`.

## Explain it back
Leo is annoyed: "I'm the office manager! Why can't you just look at the payment terminal for five minutes?" What do you say?

<details><summary>One good answer</summary>The terminal belongs to another company, and Dana's paper doesn't cover it. If I touch it, that could be a crime, also when I mean well. But I'll write down that it's slow, and Dana can ask Till Partners about it.</details>

## Stop point
✅ Good place to stop, or carry on with [10b: checking the evidence](../10b_evidence/README.md).

## Optional challenge
Write the mail to Dana in which you ask if you may phone Karl Stone. Four sentences at most. (Not graded.)

---
← [course9](../../course9-dataAutomation/README.md) · Next: **[10b: checking the evidence →](../10b_evidence/README.md)**
