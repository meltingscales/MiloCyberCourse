# Marking the capstone (10e)

**Audience:** the mentor. **Milo: please don't read this before you've done the talk.** It doesn't tell the solution, but it does tell what I'm going to ask.

The grader has already checked the counts, the timeline, the ratings and the form of the two texts. You check what it can't: is this a report that an owner could act on, and does Milo stand behind every sentence?

**Time:** about 60 minutes. 15 to read before you meet, 10 for the talk, 10 for questions, 25 for going through it and signing off.

## Before you meet

1. Milo has passed `py check.py course10`, or knows which part is still open.
2. Read `report_a.md` as if you're Dana, who owns the clinic and has five minutes. Write down the first question that comes up.
3. Then read `appendix_a.md` with the model next to it. The full model reports are in the solutions repo, in [`courses/course10-capstone/10e_report_and_talk`](https://github.com/meltingscales/MiloCyberCourse-solutions/tree/main/courses/course10-capstone/10e_report_and_talk). They're *one* good answer. Another order, other words, or a point that isn't in the model can be just as good.
4. Look at Milo's `questions.md` from 10a, if it's there.

## The talk

You're Dana. You're worried, friendly, and you know nothing about computers. Stop Milo when a word comes up that Dana wouldn't know: "What's that?" Don't help with the content.

Choose three or four:

* "So whose fault is it?" (Look for: facts without blame, and an account isn't a person.)
* "Is it over now?" (What's proven, what isn't, and what comes next.)
* "Do I have to tell all my clients?" (That's Dana's decision, with a lawyer. Milo can say what's known, and shouldn't play the lawyer.)
* "Leo says that it was the one with the hundreds of errors." (Did Milo look at what that one got?)
* "How sure are you about the time?" (The clocks, and that they were compared days later.)
* "If I only have money for one thing?" (A choice, with a reason.)
* "We have a backup, right?" (Did Milo check it, or believe it?)
* "Could you quickly test our payment terminal too?" (No, and why, and who can allow it.)
* "What did you *not* find out?"

At least one honest "I don't know, I'll find out" is a good sign, and not a gap.

## What a good report has

| Look at | Good | Not yet |
|---|---|---|
| the first three sentences | what happened, how bad, what to do today | how the work was done |
| facts and guesses | "the account was used", "we don't know by whom" | a person is accused, or everything sounds equally sure |
| what it means | for the clients and the work of the company | for the servers |
| the steps | the harm stops first, evidence is kept, causes are repaired; a person and a realistic day for each | "improve security", or thirty steps |
| the surprises | says what the client believed and what wasn't true, kindly | keeps quiet about it, or makes fun of somebody |
| gaps | names what's missing, and what that means for the result | "the logs show that nothing else happened" |
| the appendix | another specialist could repeat it: files, hashes, clocks, sources | a second telling of the story |
| the proof | knows which fixes failed or were never tested, and what to try | "Amir fixed it" |

## The sign-off

Sit down together, and run `py mentor.py 10e` on Milo's PC. The [rubric](MENTOR-GUIDE.md#the-rubric) for this work:

| | 1: practice more | 2: solid | 3: strong |
|---|---|---|---|
| **Reasoning** | reads the result from the page, can't say how it was found | can go from a sentence back to the evidence, after a question | also says what would prove them wrong |
| **Accuracy** | report and appendix don't agree, or an important thing is missing | the main story and the numbers are right | found and explained the contradictions in the material |
| **Safety** | would have done something outside the scope, or shows a secret or a client's data | stayed within the paper | brought up the limits themselves, and what to ask |
| **Communication** | Dana doesn't know what to do now | Dana knows the first step | Dana could tell it to somebody else tomorrow |

**A 1 anywhere?** Pick that one thing. Milo changes the report or does the talk again next week. If the case itself is used up because you've talked about everything, there's case B: another company, other traps, same form.

**All 2 or more?** Say clearly what was good, with an example. Then look at [the portfolio page](../guide/PORTFOLIO.md) together, and choose what comes next. Log anything that you had to explain in the [pilot log](revamp/PILOT-LOG.md).
