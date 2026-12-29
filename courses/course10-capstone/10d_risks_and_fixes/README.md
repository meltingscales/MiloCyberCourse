# 10d: Risks, fixes and proof

[README](../../../README.md) › [Courses](../../README.md) › [course10](../README.md) › **10d: risks, fixes and proof**

**Time:** 60–100 min · **Before you start:** [10c: what happened?](../10c_what_happened/README.md)

**Ready?** Can you say which of the versions 2.10 and 2.9 is newer? If not, reread [7i](../../course7-practicalSecurity/7i_updates/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 10c: somebody asked for page 8 twice and got it both times. How many pages got out?
   <details><summary>Answer</summary>One. You count different pages that really came back, and not requests.</details>
2. From 3b: which two numbers make a risk score, and what do you do with them?
   <details><summary>Answer</summary>Likelihood and impact. You multiply them.</details>
3. From 7i: a warning about a very bad hole comes in. What's the first question?
   <details><summary>Answer</summary>Do we have this program, in a version with the hole?</details>

## Why it matters
"It's fixed" is one of the most expensive sentences in security. Somebody changed a setting, and nobody looked if it works. In half a year, the same door is open again, and now the attackers know the way.

## You will be able to
- rate risks with a guide, so that somebody else gets the same result
- write a plan that people can follow
- say if a fix is proven

## New words
- **[remediation](../../course0-computerFoundations/GLOSSARY.md#remediation)**: repairing the weak spots that somebody found, step by step, until it's proven that they're gone.
- **[retest](../../course0-computerFoundations/GLOSSARY.md#retest)**: trying the bad thing again after the fix, to see that it doesn't work any more.

## The idea

**1. Rate with a guide, and with evidence.** In 3b you gave numbers by feeling. A company writes down what each number means, so that two people come to the same result. Ours is [`rating-guide.txt`](../case-a/rating-guide.txt). You go down the list and take the **first** line that's true.

An example from another company: *"The notes of all patients are on a shelf in the hallway. One folder disappeared in May."*

| | Going down the list | Result |
|---|---|---|
| likelihood | "The harm has already been done: the evidence shows it." Yes, a folder disappeared | 5 |
| impact | "Data of many clients gets out." One folder is gone, but all of them are on the shelf | 5 |

Without the second sentence, the likelihood would be 2: only people inside the building can reach the shelf. So the *evidence* changes the number. That's why every finding tells you where to look.

**2. A plan has names and days.** From a list of risks to **remediation**:

* **What removes the cause?** Blocking one attacker's address doesn't close a door. The next one has another address.
* **In which order?** First stop the harm (3k: contain), without destroying evidence. Then repair the cause. Then the rest, by score.
* **Who, and by when?** A step without a name belongs to nobody, and isn't done.
* **What stays?** Sometimes the owner decides to live with a small risk. That's fine, when it's written down.

**3. "Changed" isn't "fixed".** After a fix comes a **retest**. A good one tries three things:

| Try | What should happen |
|---|---|
| **the bad thing**, exactly as before | it's refused |
| **a way around it**: another page, another account, another door to the same thing | refused too |
| **the good thing** that has to go on working | it works |

And it ends with one of three results:

```mermaid
flowchart TD
    F["somebody says:<br>it's fixed"] --> A{"was the thing itself<br>tried again?"}
    A -->|"no, only a setting,<br>a note or a message"| N["<b>not proven</b><br>try it"]
    A -->|"yes"| B{"does the bad thing<br>still work somewhere?"}
    B -->|"yes"| X["<b>failed</b><br>repair it again"]
    B -->|"no"| P["<b>proven</b><br>write down how"]
```

In words: if nobody tried the thing itself again, the fix is *not proven*, however sure everybody is. If it was tried and the bad thing still works somewhere, the fix *failed*. Only if it was tried and refused is it *proven*, and then you write down how and when.

It works for good things too. "The backup finished" is a message of a program. The proof is a file that you got back (3i). For an update, the proof is the version number that's there now, compared with the one that you need.

One more thing: the evidence of the old problem has to be kept. If you delete the account *and* its logs, you can never answer the next question.

## Demo

**Where:** this lesson's folder. **Goal:** see a hole, a bad fix and a good fix. The program starts a tiny website on your own PC, asks it for pages, and stops it again.

```powershell
cd courses\course10-capstone\10d_risks_and_fixes
py demo_retest.py
```

**You should see:**

```text
BEFORE
  the bad thing:  somebody else's parcel     wanted 403  got 200  NOT OK
  the way around: the same, by /print        wanted 403  got 200  NOT OK
  the good thing: your own parcel            wanted 200  got 200  ok
  the fix is NOT PROVEN
BAD FIX
  the bad thing:  somebody else's parcel     wanted 403  got 403  ok
  the way around: the same, by /print        wanted 403  got 200  NOT OK
  the good thing: your own parcel            wanted 200  got 200  ok
  the fix is NOT PROVEN
GOOD FIX
  the bad thing:  somebody else's parcel     wanted 403  got 403  ok
  the way around: the same, by /print        wanted 403  got 403  ok
  the good thing: your own parcel            wanted 200  got 200  ok
  the fix is PROVEN
```

Now open the program, and find the function `allowed`. In the bad fix, one page was forgotten. Whoever only tests the first line would have written "fixed" in the report. (In your exercise, this second result would be called `failed`.)

## More examples

Optional: the Larch Library again (made up). It rates its risks with the same guide as your client.

**1. Two findings.** *"The printer in the hall can be reached from the internet. Strangers could waste paper."* And: *"The list of all 3,000 readers lies on paper in an office that isn't locked."*

| | Likelihood | Impact | Score |
|---|---|---|---|
| printer | 4: anybody on the internet, without an account | 2: annoying, but the work goes on | 8 |
| list on paper | 2: only people inside the building | 5: data of many clients | 10 |

"From the internet" sounds worse, and the paper still comes first. That's why you multiply, and don't go by the sound.

**2. New evidence, new number.** On Tuesday morning, 40 strange pages lie in the printer. Now the first line of the guide is true: the harm has already been done. The printer gets 5 x 2 = 10. The list has 10 too. The same score? The guide says: then the higher impact comes first. So the list stays on place 1. You didn't have to argue about it, because somebody wrote the rule down before.

**3. A step that nobody will do.** From a first draft: *"The printer should be secured soon."* What's missing? Who, by when, and what exactly. The better line:

| What | Who | By when | We know that it's done when |
|---|---|---|---|
| Block the way from the internet to the printer in the router | Ravi | 8 May | a phone *without* the library's Wi-Fi gets no answer from it |

The last column is the retest, planned before the work starts. And look at the words "without the library's Wi-Fi". Ravi's own PC is inside. If he tests from there, he tests another way in, and not the one that the strangers used.

**4. Now you.** A week later. `proven`, `failed` or `not proven`?

* A: "The office with the list is locked now." *The new lock is ordered, and comes on Monday.*
* B: "Strangers can't print any more." *Tried with a phone, without the Wi-Fi: no answer, on both of the printer's addresses. Printing from the front desk works.*
* C: "The old door code doesn't work any more." *Tried at the front: refused. Tried at the back: the door opens.*

<details><summary>Answer</summary>

A: **not proven**. Nobody tried the door, and there's nothing to try yet. An order isn't a lock.

B: **proven**. The bad thing was tried from where the strangers are, the second way too, and the good thing goes on working.

C: **failed**. It was tried, and the old code still opens a door. That's not Ravi's shame, that's what the test is for.

</details>

## Your turn

**Part 1: the risks.** Fill in [`risks_a.csv`](risks_a.csv): `likelihood`, `impact`, `score`, and `place` (1 is the first one to do). For every line, first look at the evidence that it names, then at [`rating-guide.txt`](../case-a/rating-guide.txt). Your answers of 10c help. Leave the column `finding` as it is.

**Part 2: the plan.** Answer q1 to q6 in [`answers_a.txt`](answers_a.txt), with [`programs.csv`](../case-a/programs.csv) and [`warnings.csv`](../case-a/warnings.csv). For the order, use 7i's questions: do we have it, is it used by attackers now, and can they reach it from the internet? (Only WEB01 and REMOTE01 can be reached.) After those, the score decides.

**Part 3: the proof.** A week later, Amir sends you [`retest.txt`](../case-a/retest.txt). For each of T1 to T6, the sentence between the quotes is what he believes. Write `proven`, `failed` or `not proven` behind t1 to t6.

Save, and check from the main course folder: `py check.py 10d`.

**For your mentor (not graded):** for every T that isn't proven, what exactly would you ask Amir to try?

For a retake: `case-b`, `risks_b.csv` and `answers_b.txt`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| your likelihood is a 4, and the grader disagrees | the first true line counts, and there may be one above it, or you didn't look at the evidence | was the harm done already? 10c knows |
| all risks are a 5 | you rate how much you dislike it | take the words of the guide literally |
| "Amir is good at his job, so it's proven" | that's trust, and not a test | what was tried, and what came out? |
| `failed` and `not proven` get mixed up | failed: tried, and it still works. Not proven: nobody tried | look for the test, then for its result |
| the grader says "too many commas" | the text of a finding lost its quotes | Discard changes, or put the quotes back |

If you've been at this for more than three hours, stop and ask your mentor. That's information, and not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py 10d`.

## Explain it back
Dana asks: "Why did you test it again? Amir already said that it's fixed." What do you say?

<details><summary>One good answer</summary>Amir did the work, and a second pair of eyes is part of it, for everybody. It's easy to forget a second way in, or to test only the setting and not the door. That happens easily when you've looked at the same thing all day.</details>

## Stop point
✅ Good place to stop, or carry on with [10e: the report and the talk](../10e_report_and_talk/README.md).

## Optional challenge
Add a fourth test to `demo_retest.py`: a visitor without any code. What should happen? (Not graded.)

---
← [10c: what happened?](../10c_what_happened/README.md) · Next: **[10e: the report and the talk →](../10e_report_and_talk/README.md)**
