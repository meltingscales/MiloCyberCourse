# 3a: What security protects

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3a: what security protects**

**Time:** 20–30 min · **Before you start:** [course2: networks](../../course2-networks/README.md)

**Ready?** Can you say what a client and a server do? If not, reread [2a](../../course2-networks/2a_what_is_a_network/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2j: a colleague says "nothing works". How do you find the cause?
   <details><summary>Answer</summary>Go from near to far, one step at a time: my address, the router, the internet, names, the service. The first step that fails is where the problem is.</details>
2. From 2g: what does the lock in the address bar prove?
   <details><summary>Answer</summary>That the connection is encrypted, and goes to the name in the address bar. Not that the site is honest.</details>
3. From 0e: what is least privilege?
   <details><summary>Answer</summary>Every person and program gets only the access needed for the job, and no more.</details>

## Why it matters
"Make it secure" means nothing until you know what you're protecting, and from what kind of harm. Every report, job interview and certification in this field starts with the three words in this lesson.

## You will be able to
- name the assets in a situation
- say which of the three goals (CIA) is broken
- explain why security isn't only about secrets

## New words
- **[asset](../../course0-computerFoundations/GLOSSARY.md#asset)**: something worth protecting: data, a machine, money, a good name.
- **[CIA](../../course0-computerFoundations/GLOSSARY.md#cia)**: confidentiality, integrity and availability: the three things that security protects.

## The idea

**1. Start with what matters.** An **asset** is anything that would hurt to lose: the customer list, the webshop, the money in the bank, the trust of your customers. In security work, the first question is always "what do we have that's worth protecting?"

You do this at home already. You lock the front door, but not the garden shed with the old flowerpots.

**2. Three ways to be harmed.** For each asset, ask three questions. Together they're called **CIA** (nothing to do with the American agency):

| | The question | Broken when... |
|---|---|---|
| **C**onfidentiality | Can only the right people read it? | a stranger reads your medical file |
| **I**ntegrity | Is it still right, and not secretly changed? | somebody changes the account number on an invoice |
| **A**vailability | Can the right people use it when they need it? | the website is down on the busiest day |

```mermaid
flowchart TD
    A["something happened<br>to an asset"] --> C{"Could somebody read it<br>who shouldn't?"}
    A --> I{"Was it changed<br>when it shouldn't be?"}
    A --> V{"Can't people use it<br>when they need it?"}
    C -->|"yes"| C1["confidentiality"]
    I -->|"yes"| I1["integrity"]
    V -->|"yes"| V1["availability"]
```

In words: ask all three questions about every event. One event can break more than one of them. A stolen laptop breaks availability (you can't use it) and maybe confidentiality (the thief can read it).

**3. It isn't always an attack.** A broken disk, a spilled coffee and a power cut break availability just as well as a criminal does. And a typo in a price list breaks integrity. Security people care about the harm, not only about hackers.

**4. The three pull against each other.** A file in a safe at the bottom of the sea is very confidential, and not at all available. Good security finds the balance that fits the asset: a hospital's emergency system must *work*, and a diary must stay *private*.

## More examples

Optional. Four events, each with the three questions of CIA.

**1. The list in the café.** Somebody from a gym prints the list of members, and leaves the paper in a café.

| Question | Answer |
|---|---|
| Could somebody read it who shouldn't? | yes: every guest |
| Was it changed? | no |
| Can't the gym use it? | it can: the file is still on the PC |

So only **confidentiality** is broken. No computer was attacked, and it's still a security problem.

**2. Half a calendar.** By accident, a colleague deletes half of the appointments at a hairdresser's. Availability is broken: the appointments aren't there when somebody needs them. But look again. The calendar now shows *free* time at 11:00, and that's wrong. People will trust it and book a second customer. So **integrity** is broken as well, and that part does its damage more quietly.

**3. Too safe.** A clinic locks all its files so well that only one person can open them. She's ill on Monday. Confidentiality is perfect, and nobody can treat a patient. More protection for one letter took away another one. The repair isn't "no lock", but a second person with a key.

**4. Now you.** A bakery's price list is on its public website. (a) A competitor copies the whole list. (b) Somebody changes the price of a cake from 40 to 4. Which part of CIA is broken in each?

<details><summary>Answer</summary>

(a) None. The list was public, so everybody was allowed to read it. It may be annoying, but nothing that needed to be secret got out. (b) Integrity: the price isn't right anymore. Before you choose a letter, ask what the asset was supposed to be.

</details>

## Try it

Take five things you used today: your phone, your email, your bank app, a shared document, the front door. For each one, say which of the three matters most to you, and what would be the worst thing to happen.

There's often no single right answer. The reason you give is what counts.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3a`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "security = keeping secrets" | that's only confidentiality | ask the other two questions as well |
| "it was an accident, so it isn't security" | availability and integrity can break by accident | look at the harm, not at who did it |
| choosing one letter too quickly | an event can break two or three | go through all three questions |

## Explain it back
Explain to a friend what integrity means, without the word "integrity".

<details><summary>One good answer</summary>It means that the information is still right: nobody changed it, by accident or on purpose, without you knowing.</details>

## Stop point
✅ Good place to stop, or carry on with [3b: threats, weak spots and risk](../3b_risk/README.md).

## Optional challenge
Find a news story about a hack or an outage. Which of the three was broken, and for whom? (Not graded.)

---
← [course3](../README.md) · Next: **[3b: threats, weak spots and risk →](../3b_risk/README.md)**
