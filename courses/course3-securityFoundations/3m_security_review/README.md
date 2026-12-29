# 3m: Project: a security review

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3m: project: a security review**

**Time:** 60–90 min · **Before you start:** [3l: the law and the rules](../3l_law_and_ethics/README.md)

**Ready?** Can you give a risk a score, and pick a control for it? If not, reread [3b](../3b_risk/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3l: what do you need before you test somebody's computers?
   <details><summary>Answer</summary>The owner's permission in writing, with a scope.</details>
2. From 3b: how do you calculate a risk score?
   <details><summary>Answer</summary>Likelihood times impact.</details>
3. From 2j: how did you write up a network problem for somebody else?
   <details><summary>Answer</summary>Problem, what I checked, cause, next step.</details>

## Why it matters
This is a small version of real consulting work: look around, find the weak spots, decide what comes first, and explain it to somebody who isn't technical. Then the thing you warned about happens.

## You will be able to
- use the ideas of this course together on one company
- read what happened from a log, and choose the first step
- write a short review that a shop owner understands

## The idea

You don't need anything new. You need a way to go through it, so you don't forget half:

```mermaid
flowchart LR
    A["<b>assets</b><br>what matters?<br>(3a)"] --> W["<b>weak spots</b><br>doors, rights,<br>passwords, updates,<br>backups, logs"] --> R["<b>risks</b><br>score and sort<br>(3b)"] --> C["<b>controls</b><br>prevent, detect,<br>recover (3c)"] --> T["<b>tell the owner</b><br>what first,<br>and why"]
```

In words: first what matters, then the weak spots, then a score for each risk, then a control for the highest ones, and at last a short text for the owner.

For the weak spots, go through the lessons as a checklist: open doors (3c), too many rights (3d), who can log in (3e), password storage and MFA (3g), updates and backups (3i), logs (3j).

**Say it in the owner's language.** Not "RDP is exposed to 0.0.0.0/0", but "anybody in the world can try to log in to your webshop computer". And give *one* first step. A list of thirty problems gets put in a drawer.

## More examples

Before you visit Harbor Bikes, here's the whole method once, in small, for a dog hairdresser with three people. (Made up, and optional.)

**1. From what you see to a weak spot.**

| You see | Lesson | Weak spot? |
|---|---|---|
| the tablet with all appointments has no code | 3e | yes: whoever picks it up can read everything |
| customers use the same Wi-Fi as the cash register | 2l, 3d | yes: nothing is between them |
| the bookkeeping program updates itself | 3i | no. Write it down as a **good** point |

Not everything that you see is a problem. A review that only complains isn't believed.

**2. From weak spots to an order.**

```text
somebody reads or takes the tablet             4 x 3 = 12
somebody on the Wi-Fi reaches the register     2 x 5 = 10
```

They're close. So look at the work as well: a code on the tablet takes five minutes, and a guest network perhaps an hour. Do the tablet today, and the Wi-Fi this week. Both, in that order, and with a date.

**3. From your words to theirs.** Your notes say: "No network segmentation between guests and point of sale." The owner reads:

> Your customers' phones and your cash register are on the same Wi-Fi. A customer with bad intentions could try to get into the register. Your router can make a second Wi-Fi for guests. That takes about an hour.

What can happen, to what, and what does it cost to repair? No difficult word is left.

**4. Now you.** Do the same with this note: "Mobile endpoint lacks screen lock; PII exposure." (PII is personal data, like names and addresses.)

<details><summary>Answer</summary>

For example: "Anybody who picks up your tablet can read the names, addresses and phone numbers of all your customers. Set a code on it. That takes five minutes, and you can do it today." If somebody in your family understands it, it's good.

</details>

## Your turn

**Part 1: the review.** Read **[`company.txt`](company.txt)**, about a bicycle shop called Harbor Bikes. Answer p1 to p7 in [`answers.txt`](answers.txt).

**Part 2: the incident.** Two weeks later, the owner sends you **[`incident-log.txt`](incident-log.txt)**. Answer p8 to p12.

Save, then check: `py check.py 3m`.

**For your portfolio (not graded):** write one page for the owner, who isn't technical.

> * **What matters most:** the two or three most important assets
> * **The biggest risks:** the top three, one sentence each: what can happen, and how bad would that be?
> * **What to do first:** one step for this week, and three for this quarter
> * **What is already good:** there's always something, and it's fair to say it
> * **Timeline of the incident:** one line per event, with the time, and only facts

Harbor Bikes doesn't exist, so you can show this page to anybody. Bring it to your mentor.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| a list of thirty problems | the owner doesn't know where to begin | the top three, and one first step |
| only technical words | the reader stops reading | say what can *happen* |
| forgetting to look at the log for what came after the login | you miss the new account | read to the last line: it has to be removed too |

## Explain it back
The owner says: "We're a small bicycle shop. Who would attack us?" What do you answer?

<details><summary>One good answer</summary>Most attacks don't choose anybody. Programs try every address on the internet, all day. They don't look for famous companies, but for open doors, and this shop has one.</details>

## Stop point
✅ Good place to stop, or carry on with [3n: the assessment](../3n_assessment/README.md).

## Optional challenge
Your review was ignored for two weeks, and then it happened. Write the first two sentences of your message to the owner. (No "I told you so".) (Not graded.)

---
← [3l: the law and the rules](../3l_law_and_ethics/README.md) · Next: **[3n: the assessment →](../3n_assessment/README.md)**
