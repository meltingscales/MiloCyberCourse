# D10: Project: a shop with seven holes

[README](../../../README.md) › [Courses](../../README.md) › [trackD](../README.md) › **D10: project: a shop with seven holes**

**Time:** 4–6 hours, over several sessions · **Before you start:** [D5: SQL injection](../D5_sql_injection/README.md) and [D9: secrets](../D9_secrets_and_errors/README.md)

> **Only at home.** You attack a small practice app on your own computer, which was written for this. Trying the same on somebody else's website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From D9: what does a visitor see when an app crashes, and what do you see?
   <details><summary>Answer</summary>The visitor sees a friendly sentence and a number. The details stand in the log, with the same number.</details>
2. From D4: what is the last question before a page with somebody's data may be shown?
   <details><summary>Answer</summary>If this person may see this one: is it theirs, or does their role allow it?</details>
3. From 3b: how do you decide which risk to work on first?
   <details><summary>Answer</summary>How likely times how bad. The highest number first.</details>

## Why it matters
This is the work of an application security tester: read a program, find what's wrong, prove it, repair it, and explain it to somebody who doesn't program. The report is something you can show when you apply for a job.

## You will be able to
- go through a program function by function, and find its holes
- prove a hole with one small input
- write a report that an owner understands

## The idea

**1. Four steps, and each one has a file.** You can check after each step.

```mermaid
flowchart LR
    A["1. Find<br>triage.txt"] --> B["2. Prove<br>proofs.py"] --> C["3. Repair<br>shop_fixed.py"] --> D["4. Report<br>report.md"]
```

In words: first you decide for each function what's wrong with it. Then you prove it with an input. Then you repair it, and your own proofs show that it worked. At the end, you write down what you found.

**2. Follow the input.** Every hole in this track is the same story: something from the visitor gets to a place that trusts it. So for each function, ask where its input comes from (`query`, `form`, `cookies`, `files`), and where it goes:

| It goes into | Ask | Lesson |
|---|---|---|
| a price, a number, a role | does the server know this better? | D2, D4 |
| somebody's data | is it theirs? | D4 |
| an SQL command | glued, or with a `?` | D5 |
| a page | escaped? | D6 |
| a change | GET or POST? With a token? | D7 |
| a path | where does it really lead? | D8 |

**3. Severity: how bad is it?** Use the two questions from [3b](../../course3-securityFoundations/3b_risk/README.md): how likely, and how bad? A hole that strangers can use without an account is worse than one that needs a click from somebody. There's no perfect answer. What counts is that you can say why. Four words are usual: critical, high, medium, low.

**4. The scope.** Your test is about [`shop.py`](shop.py), on your own computer, and nothing else. A real test begins with a paper that says the same: which systems, which days, and whom to call ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Demo

**Where:** a terminal in the folder `courses\trackD-webSecurity`. **Goal:** get to know the shop as a customer, before you read the code.

```powershell
py web_lab.py D10 shop --show
```

Open <http://localhost:8080>. Log in as `kim`, with the password `tulip-7`. Search for something, buy a bell, write a review, and look at your order. **You should see** a shop that works: that's what makes its holes hard to find. Watch in the terminal which names and values travel.

## Your turn

**Step 1: find.** Read [`shop.py`](shop.py), one function after the other. In [`triage.txt`](triage.txt), write one letter for each function:

* **a)** it believes a price or a number that it should know itself
* **b)** it doesn't ask if the thing belongs to the visitor
* **c)** SQL injection
* **d)** a visitor's text goes into the page without escaping
* **e)** it changes something with GET, or without a check that the request came from its own page
* **f)** path traversal
* **g)** it believes a role that the visitor sends
* **h)** no hole found

Each letter from a to g is used once. Two functions are fine. (`write_review()` isn't in the list, and `buy()` counts only once, for its worst problem. In step 3 you'll give both a token.) Check with `py check.py D10`.

☕ Good place for a break.

**Step 2: prove.** Fill in [`proofs.py`](proofs.py): one small input for each hole. Then run them all:

```powershell
py web_lab.py D10 proofs
```

**Step 3: repair.** [`shop_fixed.py`](shop_fixed.py) starts as a copy of the shop. Read the description at the top, and repair one hole after the other. After each one, try the shop in the browser as an honest customer, and run your proofs on it:

```powershell
py web_lab.py D10 proofs shop_fixed
```

The grader lists every page that's still open, so you don't have to be done to get a useful answer.

☕ Another good place for a break. The report is easier on a new day.

**Step 4: report.** Complete [`report.md`](report.md): a summary for the owner without technical words, and then the seven findings, the worst first. Copy the block for each finding. Keep the words in bold as they are (`Severity`, `Where`, `What can happen`, `Proof`, `Repair`). You can use a nickname.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'web_lab'` | the app was started with VS Code's ▶ | apps start with `py web_lab.py ...`, in the folder `trackD-webSecurity` |
| "I can't find the hole in `cancel()`: it checks the owner" | that part is right | look at `ROUTES`, and at what the function does |
| a proof prints `403` or `404` | the input is almost right | read the function line by line with your input in it |
| after the repair, `vera` can't see the orders | the rule "only the owner" is too strict | the staff may see them as well |
| `This form didn't come from our page` for honest customers | a form has no token | `/buy`, `/review` and `/cancel` all need one |
| the summary is full of words like XSS | the owner doesn't know them | say what can happen to customers, and what it costs |
| `FILLMEIN` in the grader's message after a repair | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 420 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

The owner of the shop asks: "You found seven holes. Which one do we repair today, and why?"

<details><summary>One good answer</summary>The staff page, because anybody can see all customers, without an account. (Prices are a good answer too, if you can say why: it costs money today, and it's very easy.) What counts is how likely it is, and how bad.</details>

## Stop point
🎉 **That's a real security review.** Show it to your mentor, and keep the report: it belongs in your portfolio. Take a day off from this track, then do [D11: the assessment](../D11_assessment/README.md).

## Optional challenge
The [OWASP Top 10](https://top10.owasp.org/) of 2025 has ten categories. Write behind each of your findings which one it belongs to. Hint: two categories cover most of them. (Not graded.)

---
← [D9: secrets, error pages and passwords](../D9_secrets_and_errors/README.md) · Next: **[D11: the assessment →](../D11_assessment/README.md)**
