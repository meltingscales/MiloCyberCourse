# Mentor guide: the checkpoints

**Audience:** the mentor (Henry, or whoever takes over).
Part of the [revamp roadmap](REVAMP-ROADMAP-2026.md). The grader checks results. You check what it can't: does the learner understand it, and can they use it on something new?

**Time:** 30 to 45 minutes for each checkpoint, together, at the learner's PC.

## One checkpoint, step by step

1. **Before you meet**, the learner runs the checkpoint review: `py review.py --checkpoint networking`. It asks up to 20 questions from every course so far, and says for each course what's worth rereading.
2. **Start with what blocked them.** Run `py feedback.py --export` together, and go over it.
3. **Ask for an explanation** (two or three of the questions below). Start with a lesson that the review or the hints point at.
4. **Give one small new problem** (also below), and watch. Don't help yet.
5. **Sign off:** `py mentor.py networking`. Fill it in together, and say out loud why you chose each level.
6. **Log the blockers** in the [pilot log](revamp/PILOT-LOG.md): see [below](#logging-a-blocker).

A checkpoint isn't an exam. "Not yet" means: pick one thing to practice, and meet again. Nothing is taken away, and nobody is late.

## How to ask

* **"Explain it back to me"**, or **"what do you expect to happen?"** Not "does that make sense?", because nearly everybody answers yes to that.
* Ask for an example of their own. An example from the lesson can be remembered without being understood.
* Wait. Ten seconds of silence is normal when somebody is thinking.
* Ask "how do you know?" after right answers too, not only after wrong ones.

**The smallest useful hint.** When they're stuck, go down this list one step at a time, and wait after each:

1. "What have you tried, and what did you expect?"
2. "Read me the message, or the question, out loud."
3. "Which lesson was about this?" (They open it, not you.)
4. "Look at this line." (Point at the place, not at the answer.)
5. Do one step together, on a different example. Then they do their own.

If you had to go to step 4 or 5, the lesson may have skipped something. That's a blocker for the log, not a failure of the learner.

## The rubric

Four things, three levels each. `py mentor.py` shows these lines too. Choose what you saw today, not what you expect of them.

| | 1: practice more | 2: solid | 3: strong |
|---|---|---|---|
| **Reasoning** | does the steps, but can't say why yet | explains why, after a question or a nudge | explains the choice without being asked, and what would change it |
| **Accuracy** | an important part is wrong or missing | right where it matters, with small mistakes | right, and checked by themselves |
| **Safety** | needed to be stopped or reminded | stayed within the rules, after asking or a reminder at most | brought up permission, backups or evidence themselves |
| **Communication** | hard to follow without the learner's help | clear, but a colleague would still have questions | short, clear, and facts kept apart from guesses |

**An example, with "one PC in the office can't open any website":**

* **Reasoning.** 1: "I'd restart the router." 2: after "why?": "because then I know if it's the PC or the network". 3: "The other PCs work, so the router is probably fine. I look at this PC first, and if it has an address, I try DNS."
* **Accuracy.** 1: calls it a DNS problem, while the PC has no address at all. 2: finds the right step, but mixes up the words gateway and DNS server. 3: finds it, and opens a second website to make sure that it's fixed.
* **Safety.** 1: switches the firewall off "to test", and forgets it. 2: asks first if they may change a setting. 3: writes down the old setting before changing it.
* **Communication.** 1: "It's broken because of the thing with the numbers." 2: names the cause, but not what to do next. 3: "This PC has no address. Next step: check the cable. I don't know yet why it happened."

A sign-off with at least 2 everywhere counts as evidence for the level **Transfer** of the ideas in that course (`py review.py --status`). It gives no XP.
It's saved in a file on the learner's PC, without a password: an honor system. You can sign off again at any time, and a new one never removes an older one.
`py mentor.py 2j` signs off a single project or assessment, and `py mentor.py --export` prints everything.

## What to ask at each checkpoint

### Setup day (`setup`)

There are no lessons yet, so there's nothing to review. Follow [Setup](../guide/SETUP.md) together. The learner types, you watch.

* "Show me where the course is on your PC." (Two folders, next to each other.)
* "You've changed a file. How does it get to GitHub?" (Commit, then push, in GitHub Desktop.)
* "What do you do when you're stuck?" (The hint command, [When you're stuck](../guide/WHEN-YOU-ARE-STUCK.md), and then you. Agree on how they can reach you.)
* **Try it:** they run `py check.py 0a`, and tell you what TODO means.

### After course1 (`terminal`)

* "Explain PATH to me with a picture from everyday life." (1f)
* "When do you use an absolute path, and when a relative one?" (1c)
* "This file is called `invoice.pdf.exe`. What do you do with it, and why?" (0b)
* "Why don't you work as administrator all day?" (0e)
* **Try it:** make a folder somewhere they don't expect, with a text file in it. They find it with the terminal, copy it to their desktop, and tell you each time where they are and what they expect *before* pressing Enter.
* **Look for:** do they read an error message before they try something else?

### After course2 (`networking`)

* "Tell me the whole story: what happens after you type a web address and press Enter?" (2i)
* "`https://microsoft.com.secure-login.example/reset`: whose site is that?" (2d)
* "This shop has a lock in the address bar, so I can safely pay. What do you add?" (2g)
* "Why is *can I reach an address, but not a name?* such a useful question?" (2j)
* **Try it:** describe a made-up problem ("since this morning the printer works, but no website opens"). They ask you for the output of commands, one at a time, and say what each answer rules out.
* **Look for:** near before far, and one change at a time. Ask for the report about a ticket from 2j.

### After the first programming module (`first-programming`)

* "Read this function to me, line by line, as if I can't see it." (Take one from their own milestone.)
* "What's in this variable after the second round of the loop? How could you find out?" (the debugger)
* "Why does this need `int()`?" (what a user types is text)
* "What happens when I type nothing here, or a letter?" (Try it together. They say first what they expect.)
* **Try it:** change one rule of their slot machine together with them in the chair: another prize, or a maximum bet. They say which function has to change before they open it.
* **Look for:** small steps, running the program after each one, and reading an error message from the bottom up.

### After course3 (`security-foundations`)

* "The owner says: we're a small bicycle shop, who would attack us? What do you answer?" (3m)
* "Our passwords are stored in Base64, so they're safe. True?" (3f)
* "Your firewall is excellent. Why do you still care about least privilege?" (3d)
* "Why does *contain* come before *remove the cause*?" (3k)
* "You notice that a shop's website is out of date. May you test it?" (3l. The answer has to be no, not without permission, before you go on to any practical security.)
* **Try it:** pick something at home, such as the family photos. They name the asset, two risks, and one measure each that prevents, detects and recovers.
* **Look for:** facts and guesses kept apart. Ask for the one-page review from 3m.

### After course6 (`git`)

* "Why can't Git just take the newest version in a conflict?" (6g)
* "I deleted the password a minute after the push. Am I safe?" (6j)
* "Why is there a staging area at all?" (6b)
* "The log says that Sam did it. Does that prove it?" (6l)
* **Try it:** they add one line to their own report repository on a branch, make a pull request, and explain the diff to you before merging it.
* **Look for:** `git status` and a look at the diff before every commit, and messages that say why.

### After the first practical security project (`first-security-project`)

* "Tell me the case of 7k in three sentences, as if I'm the director."
* "The template is repaired. Why isn't the case closed?" (7k)
* "The mail passed every check. Why was it still false?" (7b)
* "Which line of your timeline are you least sure about?" (7j)
* **Try it:** give them ten lines of the log from 7g that they haven't talked about. What's normal, what isn't, and what would they check next?
* **Look for:** evidence before repair, times in one time zone, "we don't know yet" where that's the truth, and links written so that nobody can click them.

### The capstone (`10e`)

The last piece of the beginner path: a whole case, a report of one page, and a talk of ten minutes in which you play the client. It isn't a checkpoint with a review before it. You sign off the lesson itself, with `py mentor.py 10e`.

* Everything you need is in **[Marking the capstone](CAPSTONE-MARKING.md)**: what to read before, what to ask as the client, what a good report has, and the rubric for this work.
* Questions of 10a and 10b that need a client ("may I phone Karl?"): you're Dana for those too. Answer in writing, and not faster than a real client would.
* **Look for:** staying within the paper when somebody friendly offers more, and an honest "we don't know".

## Logging a blocker

Whenever you had to explain something that the lesson should have explained, add a row to the [pilot log](revamp/PILOT-LOG.md): the lesson, what blocked, and what kind it was (concept, setup, wording, too big, missing visual, needs practice or grader).

* Do it at the time. Small ones count too: one confusing word is a blocker.
* Write what the learner *did or said*, not what you think of it: "looked for the file in Downloads", not "doesn't understand folders".
* The repository is public. Never copy the learner's feedback or your notes into it: only the blocker itself, without anything personal.
