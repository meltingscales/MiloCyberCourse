# 3o: Who attacks, and why

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3o: who attacks, and why**

**Time:** 25–35 min · **Before you start:** [3b: threats, weak spots and risk](../3b_risk/README.md)

**Ready?** Can you explain the difference between a threat and a vulnerability? If not, reread [3b](../3b_risk/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3b: which two numbers make a risk score?
   <details><summary>Answer</summary>How likely it is, and how bad it would be (the impact). You multiply them.</details>
2. From 2h: what can't a firewall stop?
   <details><summary>Answer</summary>An attack that comes in through a port that's open on purpose, or malware that somebody opens inside. It checks the door, not what's carried through it.</details>
3. From 0e: why does it matter which rights an account has, when malware runs in it?
   <details><summary>Answer</summary>The malware gets the same rights as the account.</details>

## Why it matters
"Who would attack *us*? We only sell shoes." Many small companies say that until it happens. When you know who's out there and what they want, you can say what's likely, and that's half of a risk score.

## You will be able to
- name five kinds of attackers, and what each one wants
- say what that changes in a defense
- be careful with the question "who did it?"

## New words
- **[attacker (threat actor)](../../course0-computerFoundations/GLOSSARY.md#attacker-threat-actor)**: a person or group that does harm to computers or data, or could.
- **[insider](../../course0-computerFoundations/GLOSSARY.md#insider)**: somebody who already has access, like an employee, and does harm with it.

## The idea

**1. Five kinds of attackers.** In 3b, a threat was "who or what could do harm". This lesson is about the *who*. In reports you'll see the words **threat actor**.

| Who | Wants | Skill, money, patience | What it looks like |
|---|---|---|---|
| **criminals** | money | from little to a lot. Many work like a company, with a helpdesk and holidays | they lock your files and ask for money ([ransomware](../../course0-computerFoundations/GLOSSARY.md#ransomware)), send false invoices, sell passwords |
| **insiders**, on purpose | money, revenge, or a good start at the next job | they don't need much: they have a key | a colleague reads or takes things that aren't for their work |
| **insiders**, by mistake | nothing: it's an accident | – | an email to the wrong person, a lost laptop, a folder open to everybody |
| **activists** | attention for a cause | mixed | a website that shows their message, or that's kept offline; published emails |
| **states** | secrets, influence, or a way in for later | a lot of everything. They can wait for years | quiet, in places that matter: governments, energy, technology |
| **bored people with ready-made tools** | fun, or showing off | little: somebody else made the tool | noisy and random attacks on whatever is easy |

![Outside the firewall stand four kinds of attackers, from little to a lot of skill, money and patience: bored people with ready-made tools, activists, criminals and states. Insiders are on the other side of the firewall and already have a key.](attackers.svg)

In words: four of the five are outside, and have to get past your firewall and your login screen. The insider is already past them.

The order on the arrow is a rule of thumb. There are clumsy criminals, and very good activists.

**2. Aimed at you, or at everybody?** This matters as much as the kind. Most attacks aren't about you: a program tries thousands of addresses, all day, and goes in where a door is open. It doesn't know that you sell shoes.
An attack that's *aimed* at you is much rarer. The attacker reads about your company first, and tries again when it fails.

So "we're too small to be interesting" is wrong for the first sort: nobody chose you. It's nearly true for the second.

**3. What that changes in your defense.** Start at the top of this list, whoever you're afraid of:

* **Against attacks on everybody** (most criminals, and the bored): updates, a different password for each account, few open ports, and a [backup](../../course0-computerFoundations/GLOSSARY.md#backup) that you can put back. They look for something easy. Don't be it.
* **Against insiders:** least privilege (0e), closing the accounts of people who leave, and two people for large payments. For the mistakes: a system that asks "are you sure?", and a boss who doesn't shout.
* **Against activists:** a plan for when the website is down, and somebody who knows what to say.
* **Against states:** you probably won't keep them out forever. So you need people who look at what happens *inside*, and separate networks (2c). A shoe shop leaves this one to others, and that's a decision: 3b called it *accepting* a risk.

Expensive protection against states doesn't help if the backup has never been tested.

**4. Who did it? Usually, you don't know.** You see what happened: an address, a tool, a time. All three can be false or borrowed, and a criminal who logs in with a stolen password looks exactly like an insider.

```mermaid
flowchart TD
    A["what happened?"] --> Q1{"did it use access<br>that somebody had?"}
    Q1 -->|"yes"| I["an insider, OR somebody<br>with a stolen password"]
    Q1 -->|"no"| Q2{"what did they<br>want?"}
    Q2 -->|"money"| C["probably criminals"]
    Q2 -->|"attention for a cause"| H["probably activists"]
    Q2 -->|"secrets, quietly,<br>for a long time"| S["perhaps a state"]
    Q2 -->|"nothing clear"| B["perhaps somebody<br>with a ready-made tool"]
```

In words: first ask whether existing access was used, and then what the attacker wanted. Notice how careful the answers are: "or", "probably", "perhaps".

So write down what you saw, and say how sure you are. "The files were locked at 02:14, and the message asks for money" is a fact. "It was country X" is a big claim, and usually nobody needs it to repair things.

## More examples

Four more stories, if the table still feels abstract. All made up.

**1. One event, two stories.** At 03:00, the account of Eva, a bookkeeper, opened the customer database.

| | It was Eva | It was somebody with Eva's password |
|---|---|---|
| Fits with | she's allowed in there | the strange time |
| You'd like to know | does she sometimes work at night? | from which address was it? |

With only that one line, both are possible. So ask Eva in a friendly way, and look for more facts, before anybody writes the word "insider".

**2. Aimed or not?** Two emails reach the same office.

| Mail | Clue | So |
|---|---|---|
| "Dear customer, your package is waiting" | could be sent to anybody, and the office ordered nothing | sent to everybody |
| "Hi Ravi, about the Lisbon project: here's the new contract for Eva" | knows two names and a project | aimed at this office |

The second one is rarer, and needs a call to somebody right away: this attacker did some reading, and will probably try again.

**3. Use it in a score.** The shoe shop fills in 3b's table (likelihood × impact):

```text
criminals lock all files         4 x 5 = 20
a colleague mails a wrong list   4 x 2 =  8
a state wants its secrets        1 x 5 =  5
```

The state would be the most *impressive* enemy, and it comes last. The tested backup comes first.

**4. Now you.** The heating of an office jumps to 30 degrees every night. It turns out that somebody uses the account of a technician whose company lost the contract a year ago. Which kind of attacker is this, most likely? How sure are you? And what would have stopped it?

<details><summary>Answer</summary>

It looks like an insider, on purpose: somebody with access that they once got for their work. But you're not sure, because another person may have that old password. The defense is the same either way: close an account on the day that the work ends. You don't need to know who it was to do that.

</details>

## Try it

Think of a place you know: a school, a dentist, a sports club. For each of the five kinds, finish this sentence: "They could want ... from us."

For most places, you'll find that two or three of them have no reason at all. That's useful to know.

## Your turn

Read the six short stories in **[`cases.txt`](cases.txt)**. For each one: who was it, most likely?
Then open [`answers.txt`](answers.txt), answer every question, save, and check: `py check.py 3o`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "hackers are geniuses in hoodies" | most attacks use a ready-made tool and an old hole | do the basics first: they stop most of it |
| "nobody wants our data" | your computers, your money and your unlocked files are enough | ask what an attacker gets, not only who you are |
| "insiders are bad people" | many of them made a mistake | make mistakes harder to make, and easy to report |

If you've been at this for more than 70 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
A small bakery asks: "Do we need protection against hackers from another country's government?" What do you say?

<details><summary>One good answer</summary>Probably not: they'd want nothing from a bakery. Criminals who attack everybody are much more likely. Updates, good passwords and a tested backup protect you from most of those.</details>

## Stop point
✅ Good place to stop, or carry on with [3c: controls and the attack surface](../3c_controls/README.md).

## Optional challenge
Find a news story about a break-in at a company. Which of the five was it, and how does the writer know? Look for words like "probably" and "according to". (Not graded.)

---
← [3b: threats, weak spots and risk](../3b_risk/README.md) · Next: **[3c: controls and the attack surface →](../3c_controls/README.md)**
