# 3c: Controls and the attack surface

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3c: controls and the attack surface**

**Time:** 25–35 min · **Before you start:** [3b: threats, weak spots and risk](../3b_risk/README.md)

**Ready?** Can you explain what a risk is made of? If not, reread [3b](../3b_risk/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3b: what is the difference between a threat and a vulnerability?
   <details><summary>Answer</summary>A threat could do harm (a burglar). A vulnerability is the weak spot that lets it (a window that doesn't close).</details>
2. From 3a: a website is down. Which part of CIA is broken?
   <details><summary>Answer</summary>Availability.</details>
3. From 2e: which command shows the ports your PC listens on?
   <details><summary>Answer</summary><code>netstat -ano</code>, and look for LISTENING.</details>

## Why it matters
You found the risks. Now you do something about them. This lesson gives you a simple way to see what a company has, and what it's missing: many have five locks and not one alarm.

## You will be able to
- say whether a control prevents, detects or helps you recover
- find what can be closed or removed, to make the attack surface smaller

## New words
- **[control](../../course0-computerFoundations/GLOSSARY.md#control)**: anything that makes a risk smaller: a lock, a rule, a backup. Also called a mitigation or a safeguard.
- **[attack surface](../../course0-computerFoundations/GLOSSARY.md#attack-surface)**: all the places where somebody could try to get in.

## The idea

**1. Controls work before, during or after.** A **control** is anything you do to make a risk smaller. (**Mitigation** means nearly the same: making a problem less bad.) Every control has a main job:

```mermaid
flowchart LR
    P["<b>prevent</b><br>before<br>a lock, a firewall,<br>an update"] --> D["<b>detect</b><br>during<br>an alarm, a log<br>that somebody reads"] --> R["<b>recover</b><br>after<br>a backup, a spare<br>laptop, a plan"]
```

In words: some controls stop trouble before it starts, some tell you that it's happening, and some get you back on your feet.

You need all three. Preventing fails sometimes, and if you can't detect that, you find out months later, from somebody else.

Controls aren't only technical. "Two people must sign payments above 1,000" is a control. So is a training, and so is a lock on the server room.

**2. The attack surface: how many doors do you have?** The **attack surface** is every place where somebody could try: each open port (2e), each program, each account, each device, and also each person who answers the phone.

```mermaid
flowchart TD
    W["the internet"] --> A["website, port 443<br><b>needed</b>"]
    W --> B["remote desktop, port 3389<br><b>needed by 2 people,<br>open to everybody</b>"]
    W --> C["old photo gallery<br><b>used by nobody</b>"]
    A --> D["keep it, and<br>keep it updated"]
    B --> E["let only those<br>two people reach it"]
    C --> F["remove it"]
```

In words: for every door, ask who needs it. If nobody does, remove it. If a few people do, let only them reach it. If everybody does, keep it in good shape.

Removing something is the best control there is: what isn't there can't be hacked, needs no updates, and costs nothing.

**3. When you can't fix it.** Sometimes there's no update for an old machine, and nobody can do without it. Then you put something *around* it: its own network (2c), a stricter firewall (2h), or somebody who watches its log.

## More examples

Optional practice in sorting controls, before you look at the small office below.

**1. One risk, three moments.** A company keeps old contracts in a cellar that sometimes floods.

| Moment | Control |
|---|---|
| prevent | put the shelves half a meter up |
| detect | a sensor on the floor that sends a text message |
| recover | scans of all the contracts, in another place |

Each one helps when the one before it fails. The water rises too high: the sensor warns. Nobody reads the message: the scans are still there.

**2. What is a camera?** People buy it as if it were a lock. But a camera doesn't stop anybody. It *shows* something, so its main job is to detect, and only if somebody looks. Without that, it's good for one thing: finding out afterwards what happened. (Some thieves stay away when they see one, so it prevents a little too. Name the main job first.)

**3. Which doors can go?** A small medical practice makes a list:

| Door | Who needs it | What to do |
|---|---|---|
| page to book an appointment | all patients | keep it, and keep it updated |
| a test page from when the site was built | nobody | remove it |
| access for the company that repairs the X-ray machine | one technician, twice a year | switch it on for the visit, and off again |

The third one is the interesting one. "They need it" is true, but not on the other 363 days.

**4. Now you.** A sports club has a good lock, a firewall, strong passwords, and automatic updates. The board says: "We've done everything." What's missing?

<details><summary>Answer</summary>

All four *prevent*. Nothing detects: how would they notice that somebody got in? And nothing recovers: how do they get the list of members back? For example, somebody could look at the logins once a week, and there should be a copy of the files that they've tried out.

</details>

## Try it

Look at your own attack surface. On your PC, open **Settings → Apps → Installed apps**, and sort by date. How many programs didn't you use this year? Each of them can have a weak spot.

You don't have to remove anything now. If you do, only remove programs that you installed yourself and recognize.

The questions use a small office: **[`office.txt`](office.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3c`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "we have a firewall, so we're done" | that's one control, and it only prevents | ask: how would we notice? how would we recover? |
| "nobody uses it, so it does no harm" | nobody watches or updates it either | remove it |
| an alarm that nobody listens to | a detecting control needs a person | decide who reads it, and when |

## Explain it back
Why is a backup a security control, although it doesn't stop a single attacker?

<details><summary>One good answer</summary>Because it makes the damage smaller. You can get your files back, so the impact of the risk goes down.</details>

## Stop point
✅ Good place to stop, or carry on with [3d: least privilege and layers](../3d_layers/README.md).

## Optional challenge
Walk through your home. Write down one control of each kind: one that prevents, one that detects, one that helps you recover. (Not graded.)

---
← [3o: who attacks, and why](../3o_who_attacks/README.md) · Next: **[3d: least privilege and layers →](../3d_layers/README.md)**
