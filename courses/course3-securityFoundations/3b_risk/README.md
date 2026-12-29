# 3b: Threats, weak spots and risk

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3b: threats, weak spots and risk**

**Time:** 30–45 min · **Before you start:** [3a: what security protects](../3a_what_we_protect/README.md)

**Ready?** Can you name the three goals: C, I and A? If not, reread [3a](../3a_what_we_protect/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3a: what are the three questions of CIA?
   <details><summary>Answer</summary>Can only the right people read it? Is it still right? Can people use it when they need it?</details>
2. From 2h: what does "default deny" mean?
   <details><summary>Answer</summary>Everything that isn't allowed on purpose is blocked.</details>
3. From 2e: why is a listening program a possible weak spot?
   <details><summary>Answer</summary>It's a door that somebody can knock on, and the program behind it may have a mistake in it.</details>

## Why it matters
Nobody has the time or money to fix everything. Risk is how security people decide what comes first, and how they explain that to a boss.

## You will be able to
- tell an asset, a threat, a vulnerability and an exploit apart
- give a risk a score, and sort a list of risks
- name the four things you can do with a risk

## New words
- **[threat](../../course0-computerFoundations/GLOSSARY.md#threat)**: someone or something that could cause harm.
- **[vulnerability](../../course0-computerFoundations/GLOSSARY.md#vulnerability)**: a weak spot.
- **[exploit](../../course0-computerFoundations/GLOSSARY.md#exploit)**: the trick or tool that uses a weak spot.
- **[risk](../../course0-computerFoundations/GLOSSARY.md#risk)**: how likely harm is, together with how bad it would be.

## The idea

**1. Four words that people mix up.** Think of a house:

| Word | The house | A computer |
|---|---|---|
| **asset**: what you protect | the jewelry | the customer list |
| **threat**: who or what could do harm | a burglar | a criminal group |
| **vulnerability**: the weak spot | a window that doesn't close | a program that was never updated |
| **exploit**: how the weak spot is used | a crowbar, and knowing where to push | a small program that uses the hole |

```mermaid
flowchart LR
    T["threat<br>a burglar"] -->|"uses an exploit:<br>a crowbar"| V["vulnerability<br>a weak window"] -->|"to reach"| A["asset<br>the jewelry"]
```

In words: a threat uses an exploit on a vulnerability, to reach an asset. Take one of them away, and nothing happens. You can't remove burglars from the world, but you can fix the window.

**2. Risk = how likely, and how bad.** Give both a number from 1 (low) to 5 (high), and multiply:

> **risk score = likelihood × impact**

![A grid with likelihood from left to right and impact from bottom to top. Three risks are drawn in it: coffee on a keyboard at the bottom, a fire at the top left, and a hacked webshop at the top right.](risk-matrix.svg)

In words: coffee on a keyboard happens often but costs little (score 4). A fire would be a disaster, but it's rare (score 5). A hacked webshop is likely *and* bad (score 20), so it comes first.

The numbers are estimates, not science. Their use is that you can *compare*, and that two people who disagree can see why.

**3. Four things you can do with a risk:**
* **reduce** it: fix the window, or make the damage smaller
* **avoid** it: stop doing the risky thing (don't store card numbers at all)
* **transfer** it: let somebody else carry the cost, like an insurance company
* **accept** it: decide, on purpose, to live with it. Write down who decided that, and why.

Ignoring a risk isn't on the list. Accepting is a decision; ignoring is hoping.

## More examples

More risks to take apart and to calculate. Skip what you don't need.

**1. The four words, once more.** A dentist's phone, with all the appointments in it, stays behind in a taxi.

| Word | Here |
|---|---|
| asset | the appointments, with names and phone numbers |
| threat | a dishonest finder |
| vulnerability | the phone has no code |
| exploit | picking it up and looking |

An exploit doesn't have to be clever. If the weak spot is big enough, looking is enough.

**2. Two scores are equal.** (Likelihood × impact.)

| Risk | L | I | Score |
|---|---|---|---|
| the printer at the counter breaks | 4 | 2 | 8 |
| water gets into the cellar with the paper archive | 2 | 4 | 8 |
| the whole staff shares one password | 4 | 4 | 16 |

The password comes first. After that, the numbers can't decide, so *people* do. What does each repair cost? Can you live with the worst case? Moving the archive one floor up costs an afternoon, and lost paper never comes back. That's a good reason to do it before the printer.

**3. What does a repair change?** Laptops are stolen from cars: likelihood 3, impact 5, so 15.

| What you do | L | I | Score |
|---|---|---|---|
| never leave them in the car | 1 | 5 | 5 |
| encrypt the disks, so a thief can't read them | 3 | 2 | 6 |
| both | 1 | 2 | 2 |

The first makes it less *likely*. The second makes it less *bad*. Ask of every idea which of the two it does.

**4. Now you.** Reduce, avoid, transfer or accept? (a) A shop stops asking for customers' dates of birth. (b) The owner writes: "The radio in the kitchen may break. We'll live with that. Signed, 3 May." (c) Everybody knows that the roof leaks, and nobody talks about it.

<details><summary>Answer</summary>

(a) Avoid: what you don't have can't be stolen. (b) Accept: somebody decided it, on purpose, and wrote it down. (c) None of the four. That's ignoring.

</details>

## Try it

You know spreadsheets, and this is a real job for one. Open [`risks.csv`](risks.csv) in Excel (or another spreadsheet program): right-click it in File Explorer, then **Open with**.

1. In cell E1, type `score`.
2. In cell E2, type `=C2*D2` and press Enter. Copy it down to the other rows.
3. Sort the table by the score, from high to low.

You've made a **risk register**. Close it without saving, or save it as a copy somewhere else.
No spreadsheet program? There are only five rows, so a pocket calculator works too.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "the hacker is the vulnerability" | the hacker is the threat | the vulnerability is on *your* side: it's what you can fix |
| sorting by impact only | rare disasters push out the things that happen every week | multiply, then sort |
| trusting the score blindly | it's built on guesses | talk about the guesses, not only about the result |

## Explain it back
Why do we multiply likelihood and impact, instead of looking at only one of them?

<details><summary>One good answer</summary>Something terrible that never happens isn't your first problem, and neither is something harmless that happens every day. The first problem is what's likely and bad.</details>

## Stop point
✅ Good place to stop, or carry on with [3o: who attacks, and why](../3o_who_attacks/README.md).

## Optional challenge
Make a list of five risks for your own digital life (phone lost, account hacked, photos gone...), and give them a score. (Not graded.)

---
← [3a: what security protects](../3a_what_we_protect/README.md) · Next: **[3o: who attacks, and why →](../3o_who_attacks/README.md)**
