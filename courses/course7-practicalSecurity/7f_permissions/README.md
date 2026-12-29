# 7f: Who can open what?

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7f: who can open what?**

**Time:** 35–50 min · **Before you start:** [7e: did this file change?](../7e_did_it_change/README.md)

**Ready?** Can you tell authentication from authorization? If not, reread [3e](../../course3-securityFoundations/3e_who_are_you/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7e: how do you see that a file is new in a folder?
   <details><summary>Answer</summary>Its name isn't in the baseline.</details>
2. From 3e: what's the difference between authentication and authorization?
   <details><summary>Answer</summary>Authentication: who are you? Authorization: what may you do?</details>
3. From 3d: what is an access review?
   <details><summary>Answer</summary>Going through who has which rights, and taking away what isn't needed any more.</details>

## Why it matters
Most data leaks inside companies need no hacking at all: the folder was simply open to everybody. Reading a list of permissions is how you find that before somebody else does.

## You will be able to
- read the permissions of a folder
- work out what one person can really do
- tell a login problem from a rights problem

## New words
- **[permission](../../course0-computerFoundations/GLOSSARY.md#permission)**: what an account may do with a file or folder: read it, change it, and so on.
- **[group](../../course0-computerFoundations/GLOSSARY.md#group)**: a set of accounts that get rights together.

## The idea

> 🎫 **From Omar, the administrator:** "I made these shared folders in a hurry, two years ago. Can you look at who can do what?"

**1. Read a list of permissions.** Windows writes a folder's list like this:

```
S:\Finance     HARBOR\Finance:(M)
               HARBOR\Directors:(RX)
```

Before the colon is *who*: an account or a **group**. After it is *what*:

| Letter | Means | May read | May change and delete | May give rights away |
|---|---|---|---|---|
| **R** | read | ✓ | | |
| **RX** | read and open (or run) | ✓ | | |
| **M** | modify | ✓ | ✓ | |
| **F** | full control | ✓ | ✓ | ✓ |

Rights are given to groups, because people come and go. If Tom leaves, you take him out of one group, not out of two hundred folders.

**2. What can one person do?** Collect all the groups that the person is in, and add up their rights. Then two rules:
* **No line, no access.** If none of your groups is on the list, you can't get in.
* **(DENY) wins.** If one group allows and another one denies, the answer is no.

```mermaid
flowchart TD
    P["a person wants to<br>change a file"] --> G["look up all<br>their groups"] --> D{"a DENY for<br>one of them?"}
    D -->|"yes"| N["no"]
    D -->|"no"| A{"M or F for<br>one of them?"}
    A -->|"yes"| Y["yes"]
    A -->|"no"| N
```

In words: look up the person's groups. A deny for one of them means no. Otherwise, one group with M or F is enough. Without that, it's no.

What to look for in a review: **Everyone** with more than read, single persons on a list (why aren't they in a group?), and rights that somebody needed for an old job.

**3. Two kinds of "no".** When something doesn't work, find out which question failed (3e):

| You see | Question | What to do |
|---|---|---|
| wrong password, expired password, wrong code, **401** | *who are you?* (authentication) | help with the login |
| access denied, no permission, **403** | *what may you do?* (authorization) | the login worked. Should this person have the right? |

This difference saves a lot of time. A new password never repairs an "access denied". (And 401 is badly named: it's called "Unauthorized", but it means that the site doesn't know who you are.)

In a log, both can be interesting. Many authentication failures: somebody is guessing. Many authorization failures: somebody is inside, and looking around.

## More examples

Extra practice with another network, called `MUSEUM`. Everything in it is made up.

```
S:\Exhibits     MUSEUM\Curators:(M)
                MUSEUM\Guides:(RX)
                MUSEUM\Admins:(F)
```

**1. Two groups at once.** Paula is in `Guides` *and* in `Curators`. Guides may only read, Curators may change. What may she do? Add it up: she may change files. The stronger right counts, as long as there's no DENY. "But she's a guide!" doesn't matter to Windows.

**2. No group, no access.** Ravi starts today. His account works and he can log in, but `S:\Exhibits` says "access denied". There's no DENY for him either. He just isn't in any of the three groups. The repair is one line: put Ravi in `Guides`. Not a new password, and not a line with his own name on the folder. Next year nobody would remember why it's there.

**3. Read a small log.** Made up, from the file server:

```
08:01:12  ravi   login failed: password expired
08:03:40  ravi   login ok
08:04:05  ravi   open S:\Exhibits\plan.docx: access denied
```

Two problems in three minutes, and they're different ones. The first was *who are you?*, and he solved it himself with a new password. The third line is *what may you do?*. If he calls and says "my password still doesn't work", you know better: it did, at 08:03:40.

**4. Now you.** Interns mustn't see `S:\Exhibits`. A colleague wants to be on the safe side, and adds this line. (Everybody with an account is in `Everyone`.) What happens on the next morning, and what's the right way?

```
                MUSEUM\Everyone:(DENY)(F)
```

<details><summary>Answer</summary>

Nobody can open the folder any more: no curator, no guide, no administrator. They're all in `Everyone` too, and DENY wins against every right that they have.

The right way is to do nothing. The interns aren't in one of the three groups, so they had no access in the first place. "No line, no access" is already the safe side, and DENY is for rare exceptions.

</details>

## Try it

Look at your own home folder:

```powershell
icacls $HOME
```

You'll see your own account and two others: `SYSTEM` (Windows itself) and `Administrators`. No other person is on that list, so another ordinary user of this PC can't open your files. (The letters `(OI)(CI)` mean that it also counts for everything *inside* the folder.)

Or with the mouse: right-click a folder, **Properties**, then the tab **Security**. Look, but don't change anything there.

(On a Mac or Linux, `ls -l` shows something similar in another way. That's for course8.)

## Your turn

Omar's list is in [`permissions.txt`](permissions.txt), and five lines from two logs are in [`denied.txt`](denied.txt). Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7f`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "they're in Workshop, so they can change it" | somebody can be in a second group too | look up *all* groups, and look for DENY |
| "RX, so she can change it" | X is only for opening or running | changes need M or F |
| giving somebody Admin, to make a problem go away | now they can do everything | give the one right that's missing |

## Explain it back
Somebody says: "I can't open the file, can you reset my password?" What do you ask?

<details><summary>One good answer</summary>What exactly do you see? If it's "access denied", the login is fine and a new password won't help. Then the question is whether they should have that right.</details>

## Stop point
✅ Good place to stop, or carry on with [7g: a week of logins](../7g_login_log/README.md).

## Optional challenge
Which groups is your own account in? Try `whoami /groups`. Do you find Administrators there? (Not graded.)

---
← [7e: did this file change?](../7e_did_it_change/README.md) · Next: **[7g: a week of logins →](../7g_login_log/README.md)**
