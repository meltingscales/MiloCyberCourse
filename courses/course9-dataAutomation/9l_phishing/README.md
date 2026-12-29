# 9l: Phishing triage

[README](../../../README.md) › [Courses](../../README.md) › [course9](../README.md) › **9l: phishing triage**

**Time:** 75–120 min in two sittings · **Before you start:** [9j: cleaning up messy data](../9j_cleanup/README.md) (9k is optional)

**Ready?** Can you say which part of `https://www.example.com/login` is the domain? If not, reread [7a](../../course7-practicalSecurity/7a_links/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 9j: when do you look for rows that are there twice, before or after the cleaning?
   <details><summary>Answer</summary>After it. Before that, the same address in two ways of writing looks like two.</details>
2. From 7a: who owns <code>paypal.com.login-help.example</code>?
   <details><summary>Answer</summary>Whoever has <code>login-help.example</code>. You read a domain from the right.</details>
3. From 9f: why isn't a flag a proof?
   <details><summary>Answer</summary>It only says that something is unusual. There can be a harmless reason, so a person looks at it.</details>

## Why it matters
In 7a and 7b you judged single mails by eye. A company gets thousands a day. Every mail filter began with the idea of this lesson: rules that give points. And every filter has the same problem: it's wrong in two different ways, and you have to choose.

## You will be able to
- turn what you know about phishing into rules with points
- count caught, missed and false alarms
- choose a threshold, and say what it costs

## New words
- **[precision](../../course0-computerFoundations/GLOSSARY.md#precision)**: how many of the alarms were right.
- **[recall](../../course0-computerFoundations/GLOSSARY.md#recall)**: how many of the real attacks were caught.
- **[false negative](../../course0-computerFoundations/GLOSSARY.md#false-negative)**: a real attack that raised no alarm.

## The idea

Parts 1 and 2 are for the first sitting (the rules), and part 3 for the second one (measuring).

**1. A computer reads addresses from the right, too.** `urlparse(url).hostname` gives you the host of a link, without the path. (A link that's only text gives `None`.) Now you want to know if it belongs to a brand. Searching for the name isn't enough:

| Host | contains `harborbikes.example` | ends with `.harborbikes.example` |
|---|---|---|
| `files.harborbikes.example` | yes | yes: really theirs |
| `harborbikes.example.files-share.test` | yes | **no**: an imitation |

So the real test is: it's exactly the domain, or it ends with a **dot** and the domain. The dot matters. Without it, `evilharborbikes.example` would pass.

Both together make the rule for a [lookalike](../../course0-computerFoundations/GLOSSARY.md#lookalike-domain): the name is in there, but the domain isn't theirs.

**2. Points instead of yes and no.** No single sign is a proof. A real shop writes "urgent" sometimes, and an old club has a link without encryption. So each rule gives points, strong signs more than weak ones, and the sum decides:

```python
found = []
if url.startswith("http://"):
    found.append(("not encrypted", 1))
```

Return the *reasons* and not only the sum. When somebody asks "why was my mail blocked?", you can answer.

☕ Good place for a break. The grader's first two checks should pass now.

**3. How good is it?** For practice, the data says which mails were really bad (the column `label`). So you can compare, and there are four cases:

![Four boxes. Flagged and really phishing: caught. Flagged and harmless: a false alarm. Not flagged and phishing: missed. Not flagged and harmless: left alone. The row of flagged ones is marked for precision, and the column of phishing for recall](four-boxes.svg)

In words, with two questions:
* **[Precision](../../course0-computerFoundations/GLOSSARY.md#precision):** of everything we flagged, how much was right? `tp / (tp + fp)`. If it's low, people lose real mails, and stop trusting the filter.
* **[Recall](../../course0-computerFoundations/GLOSSARY.md#recall):** of all real phishing mails, how many did we catch? `tp / (tp + fn)`. If it's low, attacks get through.

An example: 10 alarms, 8 of them right, and 8 more attacks that nobody saw. Precision is 8 / 10 = 0.8. Recall is 8 / 16 = 0.5.

**One number isn't enough.** If you flag *everything*, recall is perfect, and nobody gets any mail. If you flag only the single clearest mail, precision is perfect, and you miss the rest. And accuracy ("how many of all mails were judged right?") fools you if attacks are rare: with 1 bad mail in 1,000, a filter that never flags anything is right 99.9 percent of the time.

Move the threshold up, and you usually get fewer false alarms and more misses. Down, it's the other way round. What's better depends on what a mistake costs. For a mail, a wrong flag means somebody looks into the spam folder. For an alarm that wakes a person at night, it means something else.

## Demo

**Where:** this lesson's folder. **Goal:** see rules, points and the four boxes on six downloads. Run `py demo.py`. **You should see:**

```text
files.harborbikes.example | contains: True | ends with: True
203.0.113.9 | contains: False | ends with: False
harborbikes.example.files-share.test | contains: True | ends with: False

0 good []
3 bad [('not encrypted', 1), ('program', 2)]
3 bad [('imitates us', 3)]
2 good [('program', 2)]
1 good [('not encrypted', 1)]
0 bad []

threshold 1: caught 2, false alarms 2, missed 1, left alone 1 | precision 0.50, recall 0.67
threshold 2: caught 2, false alarms 1, missed 1, left alone 2 | precision 0.67, recall 0.67
threshold 3: caught 2, false alarms 0, missed 1, left alone 3 | precision 1.00, recall 0.67
```

The file with macros, `report.docm` (7b), got 0 points. No threshold can catch it; only a new rule can. Add one: 3 points for `.docm` at the end. What happens to the recall?

## Guided practice

[`guided.py`](guided.py) has the four boxes, the two shares, and the check for a domain. The first three help you in the second sitting, and `is_ours` in the first one.

## Your turn

[`emails.csv`](emails.csv) has 240 made-up mails, each with a label: `phish`, or `ham` for harmless. Nothing in there works as a link; the bad domains end in `.example` and `.test`, which nobody can own.

Fill in [`phishing.py`](phishing.py):

* **First sitting:** `domain_of`, `is_brand_domain`, `reasons` and `score`. `any(...)` helps with "one of the links" and "one of the words" (9e).
* **Second sitting:** `evaluate`. Think about the case where nothing was flagged: you can't divide by 0.

Run `py phishing.py`, and compare with the output at the top of the file. Then check: `py check.py 9l`.

Look at the table once more. Which threshold would you take for your family's mailbox, and why?

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ZeroDivisionError` | nothing was flagged, or there was no phishing | return `0.0` in that case |
| `TypeError: argument of type 'NoneType' is not iterable` | a link without a host | `urlparse(url).hostname or ""` |
| `paypal-help.example` counts as PayPal | you only looked if the name is in it | exactly the domain, or `.endswith("." + domain)` |
| a rule fires twice | you add it for every link | one `if any(...)` per rule, and not a loop that appends |
| precision and recall are mixed up | the names sound alike | precision asks about the *alarms*, recall about the *attacks* |

If you've been at this for more than 240 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `py check.py 9l`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A salesperson says: "Our filter catches 100 percent of all phishing mails!" What do you ask?

<details><summary>One good answer</summary>How many good mails does it flag? A filter that blocks everything also catches 100 percent. I'd like to know both numbers, precision and recall, and on which mails they were measured.</details>

## Stop point
✅ Good place to stop, or carry on with [9m: an incident timeline from three logs](../9m_timeline/README.md).

## Optional challenge
Write one more rule that catches some of the missed mails, and measure again. Does the precision at threshold 4 stay at 1.0? (Not graded.)

---
← [9k: your own data](../9k_my_data/README.md) · Next: **[9m: an incident timeline from three logs →](../9m_timeline/README.md)**
