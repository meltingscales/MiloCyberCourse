# 3i: Updates and backups

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3i: updates and backups**

**Time:** 25–35 min · **Before you start:** [3h: phishing and social engineering](../3h_phishing/README.md)

**Ready?** Can you say what a vulnerability is? If not, reread [3b](../3b_risk/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3h: how do you check a strange message from your boss?
   <details><summary>Answer</summary>In another way: call the number that you already know. Never use the number or the link in the message.</details>
2. From 3c: which job does a backup do: prevent, detect or recover?
   <details><summary>Answer</summary>Recover.</details>
3. From 3a: ransomware encrypts all your files. Which part of CIA is broken first?
   <details><summary>Answer</summary>Availability: you can't use them.</details>

## Why it matters
These two are boring, cheap, and stop more disasters than any expensive product. When a company loses everything, one of the two was usually missing.

## You will be able to
- decide which update goes first
- explain the 3-2-1 rule
- say when a copy isn't a backup

## New words
- **[patch](../../course0-computerFoundations/GLOSSARY.md#patch)**: an update that fixes a problem, often a security hole.
- **[backup](../../course0-computerFoundations/GLOSSARY.md#backup)**: a separate copy that you can go back to.
- **[ransomware](../../course0-computerFoundations/GLOSSARY.md#ransomware)**: malware that encrypts your files and asks for money.

## The idea

**1. Updates close known holes.** Programs have mistakes, and some of those are security holes (**vulnerabilities**, 3b). When the maker finds one, they publish a **patch**. From that day on, *everybody* knows about the hole, attackers too. They compare the old and the new version, see what was fixed, and look for computers that didn't update yet.

So it's a race. A company with 500 computers can't do everything at once, so it asks three questions:

```mermaid
flowchart TD
    A{"Does it fix<br>a security hole?"} -->|"no"| Z["later"]
    A -->|"yes"| B{"Do attackers<br>use it already?"}
    B -->|"yes"| N["<b>now</b>"]
    B -->|"not yet"| C{"Can the internet<br>reach the machine?"}
    C -->|"yes"| S["this week, first"]
    C -->|"no"| W["this week, after that"]
```

In words: a hole that attackers already use comes first. After that come the machines that the internet can reach, then the rest. Updates without security fixes can wait. That's risk again: how likely, and how bad (3b).

For your own PC it's simpler: turn on automatic updates, and restart when it asks. When a system gets no updates anymore, replace it, or keep it off the internet.

**2. Backups save you when everything else failed.** The rule to remember is **3-2-1**:

* **3** copies of your data (the original counts as one)
* on **2** different kinds of storage (your PC, and an external disk or the cloud)
* **1** of them somewhere else, in case of a fire or a burglar

```mermaid
flowchart LR
    O["your files<br>on your PC"] --> D["an external disk,<br>unplugged when it's done"]
    O --> C["a copy in the cloud<br>or in another building"]
```

In words: your own files, a copy on a disk that you unplug, and a copy in another place.

Three ways in which a "backup" turns out not to be one:
* **It's always connected.** **Ransomware** encrypts everything it can write to, the backup disk included. At least one copy has to be out of its reach.
* **It's only a sync.** OneDrive, Google Drive and Dropbox copy your *mistakes* too. Many keep old versions for some weeks. That helps, but you have to know how long.
* **Nobody ever tested it.** You only have a backup when you've put a file back from it, and opened it.

## More examples

Four short cases about races and copies, for who wants to try the rules first. Optional.

**1. Not on the internet, and still first.** Two updates with security fixes:

| For | Used by attackers? | Who can reach it? |
|---|---|---|
| the video doorbell | not seen yet | the whole internet |
| the PDF reader on all PCs | yes, since last week | nobody directly |

The doorbell looks more urgent, because it's on the internet. But follow the diagram: "do attackers use it already?" comes *before* "can the internet reach it?" So the PDF reader goes first. Nobody has to reach that PC: a mail with a bad PDF comes in by itself.

**2. Count again.** Somebody says: "I have three copies of my photos: on my laptop, in a second folder on my laptop, and on a USB disk in the drawer."

| Rule | Here |
|---|---|
| 3 copies | yes, but two of them die with the same laptop |
| 2 kinds of storage | yes: the laptop and the USB disk |
| 1 somewhere else | **no**: everything is in one house |

The second folder adds nearly nothing. Take the disk to somebody else's house, or add a copy in the cloud.

**3. Thirty days.** A synced folder keeps old versions for 30 days. On 1 March, somebody overwrites the price list with a wrong one. On 15 April, somebody notices. That's 45 days later, so the good version is gone. "It keeps old versions" is only half an answer. Ask: for how long? And how fast do we notice?

**4. Now you.** Every night at 02:00, a program copies all files over the copy of the night before, to a computer in another building. On Tuesday at 18:00, ransomware encrypts the files. On Wednesday at 09:00, the first person comes in. What's in the backup?

<details><summary>Answer</summary>

The encrypted files. At 02:00 the program did its job, and wrote them over the last good copy. "In another building" was fine. What's missing is *several* versions: Tuesday's copy shouldn't replace Monday's.

</details>

## Try it

See which programs on your PC have an update waiting. This only shows a list, and installs nothing:

```powershell
winget upgrade
```

(It may ask you to agree to the terms of the source first. No `winget`? Look at **Settings → Windows Update** instead.)

Then test a "backup": delete a file that you don't need from a synced folder, and find out how to get it back.

The questions use a list of waiting updates: **[`updates.txt`](updates.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3i`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I'll update when I have time" | the race started without you | turn on automatic updates |
| "it's in OneDrive, so it's backed up" | deleted here is deleted there | check how long old versions are kept, and make a real copy |
| the backup disk stays plugged in | malware can write to it too | unplug it, or use a service that keeps old versions |

## Explain it back
Why does a published update make an old computer *less* safe than the day before?

<details><summary>One good answer</summary>Because now everybody can see where the hole is. The computer didn't change, but the number of people who know how to get in did.</details>

## Stop point
✅ Good place to stop, or carry on with [3j: logs: what happened?](../3j_logs/README.md).

## Optional challenge
Do you have a 3-2-1 for your own photos? Write down where the three copies are. If one is missing, you know what to do this weekend. (Not graded.)

---
← [3h: phishing and social engineering](../3h_phishing/README.md) · Next: **[3j: logs: what happened? →](../3j_logs/README.md)**
