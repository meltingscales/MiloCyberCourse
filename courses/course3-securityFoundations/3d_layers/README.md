# 3d: Least privilege and layers

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3d: least privilege and layers**

**Time:** 25–35 min · **Before you start:** [3c: controls and the attack surface](../3c_controls/README.md)

**Ready?** Can you give an example of a control that prevents something? If not, reread [3c](../3c_controls/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3c: which three jobs can a control have?
   <details><summary>Answer</summary>Prevent, detect, and help you recover.</details>
2. From 0e: why shouldn't you work as administrator all day?
   <details><summary>Answer</summary>Every program you start gets your rights. A bad one would get administrator rights.</details>
3. From 2c: why does a company put its machines on separate networks?
   <details><summary>Answer</summary>If one network gets infected, the others are harder to reach.</details>

## Why it matters
Every control fails one day. The two ideas in this lesson decide whether that day is a small nuisance or the end of the company.

## You will be able to
- find accounts and programs that have too much access
- explain why several different layers beat one strong one

## New words
- **[defense in depth](../../course0-computerFoundations/GLOSSARY.md#defense-in-depth)**: several different layers of protection, so that one failure isn't a disaster.
- **[least privilege](../../course0-computerFoundations/GLOSSARY.md#least-privilege)**: only the access that the job needs. (You know this one from 0e.)
- **[zero trust](../../course0-computerFoundations/GLOSSARY.md#zero-trust)**: nobody is trusted just because they're inside the network.

## The idea

**1. Least privilege, for a whole company.** In 0e you saw it on one PC. The same idea works everywhere: every person, every *program* and every device gets only the access that its job needs, only for as long as it needs it.

Three things go wrong in nearly every company:
* somebody got more rights "because it was easier", and kept them
* somebody changed jobs, or left, and the old access is still there
* a program runs with far more rights than it needs, so whoever breaks the program gets them too

That's why companies go through the list of accounts a few times a year. It's called an **access review**, and you're about to do one.

An administrator also has *two* accounts: a normal one for email and websites, and a second one that's only used for administration.

**2. Defense in depth: assume that each layer fails.** Old castles had a moat, *and* a wall, *and* guards, *and* a tower. Nobody thought "the moat is enough". Here's how that looks when a bad email arrives:

```mermaid
flowchart TD
    A["a mail with malware"] --> L1["the mail filter"]
    L1 -->|"misses it"| L2["the person<br>who gets it"]
    L2 -->|"opens it"| L3["a normal account:<br>it can't install much"]
    L3 -->|"it still runs"| L4["separate networks:<br>it can't reach everything"]
    L4 -->|"some files are lost"| L5["the backup:<br>the files come back"]
```

In words: the mail filter stops most of it. If it misses one, the person may notice it. If not, a normal account limits what the malware can do, separate networks limit where it can go, and the backup brings the files back. All five have to fail before it's a disaster.

**Zero trust** is a word you'll hear for these two ideas together, taken one step further: being *inside* the office network isn't a reason to be trusted. Every person and every device proves who it is, each time, and gets only what the job needs.

**3. The layers have to be different.** Two locks that open with the same key are really one lock. Good layers fail for *different* reasons: a program, a person, a network, a copy.

## More examples

Four short cases around "just enough" and "one more layer". Read them if you want to warm up for the access review.

**1. A screen in the hall.** A screen shows today's appointments. Its program has an account that can read *and change* the calendar. What does a screen need? Reading. So take "change" away. If somebody breaks into that screen one day, they can see what every visitor sees, and nothing more.

**2. Too little isn't good either.** A nurse can't open the emergency file, and asks for access. "Least privilege!" says somebody, and refuses. So the nurse borrows a doctor's password, every day.
*Least* means what the job needs, not less. If the job needs the emergency file, the nurse should have it, with an account of her own. Then the log shows the truth, too.

**3. Do these layers fail together?**

| Layers | One event that breaks all of them? |
|---|---|
| the papers, and a photocopy in the same cabinet | yes: a fire |
| a lock on the laptop bag, a code on the screen, an encrypted disk | not easily: a thief needs to beat three different things |
| three websites, all with the same password | yes: one leak |

For each row, the question is the same: what's the *one* thing that all of them depend on?

**4. Now you.** The list of salaries opens without a login for every computer in the building. "That's fine," says the owner, "strangers can't get into the building's network." Name two ways in which that goes wrong. What would zero trust ask for instead?

<details><summary>Answer</summary>

A PC inside can have malware, and a visitor or a temp can be inside with a laptop. Every colleague can read the list, too, although hardly anybody needs it. Zero trust: being inside proves nothing. Everybody logs in, and only the people who do the salaries get the list.

</details>

## Try it

See which rights your own account has. In the terminal:

```powershell
whoami
net localgroup Administrators
```

The first line is you. The second command lists who is an administrator on this PC. Is your account in it? On a PC at home that's common. Windows still asks before it uses those rights (the UAC window from 0e): that's a layer too.
(Not on Windows? `id` shows your groups; look for `sudo`, `wheel` or `admin`.)

Then do the access review: **[`access.txt`](access.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3d`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| only looking at people | programs have accounts too, and often too many rights | review both |
| "we trust Leo" | it isn't about trust: Leo's password can be stolen | rights follow the job, not the person |
| three layers of the same product | one mistake breaks all three | choose layers that fail for different reasons |

## Explain it back
Your firewall is excellent. Why would you still care about least privilege?

<details><summary>One good answer</summary>Because some attacks go through what the firewall allows, like an email. Then the rights of the account decide how much damage is possible.</details>

## Stop point
✅ Good place to stop, or carry on with [3e: who are you, and what may you do?](../3e_who_are_you/README.md).

## Optional challenge
Which apps on your phone may use your location, your camera or your contacts? Take away one permission that an app doesn't need. (Not graded.)

---
← [3c: controls and the attack surface](../3c_controls/README.md) · Next: **[3e: who are you, and what may you do? →](../3e_who_are_you/README.md)**
