# E1: Counting on a clock

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E1: counting on a clock**

**Time:** 30–45 min · **Before you start:** [course3: security foundations](../../course3-securityFoundations/README.md). You need plus, minus, times and divide, and a spreadsheet

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3f: what does encryption need, that encoding doesn't?
   <details><summary>Answer</summary>A key. Without it, you can't turn the text back.</details>
2. From 3f: what is a hash good for?
   <details><summary>Answer</summary>Checking that something is still the same. There's no way back to the text.</details>
3. From 2g: what does HTTPS protect?
   <details><summary>Answer</summary>The data on its way: nobody in between can read or change it.</details>

## Why it matters
Behind the lock in your browser is arithmetic that you can do with a pencil. All of it happens on a clock: numbers that go round and round. Once you can count on a clock, the rest of this track is only small steps.

## You will be able to
- calculate the remainder of a number on any clock
- raise a number to a power without ever getting big numbers
- say why you can't walk back from a remainder

## New words
- **[remainder (mod)](../../course0-computerFoundations/GLOSSARY.md#remainder-mod)**: what's left after you take away as many whole clocks as you can.

## The idea

**1. You already do this.** It's 10 o'clock, and the train ride takes 5 hours. You arrive at 3 o'clock, not at 15. You went past the top of the clock and started again.

![A clock face with 12 hours, 0 at the top. An orange arrow goes from 10, past the top, to 3.](clock.svg)

In words: start at 10, take 5 steps, pass the top, and end at 3. The number 12 is the same place as 0.

**2. Any number of hours.** A clock can have 7 hours, or 23, or a number with 600 digits. The hours always start at 0, so a clock with 7 hours shows 0, 1, 2, 3, 4, 5, 6.

To put a number on the clock, take away whole rounds until you can't any more. What's left is the **remainder**:

> 17 on a clock with 5 hours: three whole rounds are 15, and 17 − 15 = 2. So the remainder is **2**.

In books and in spreadsheets this is called **mod**: 17 mod 5 = 2. When you read "mod 5", say "on a clock with 5 hours".

**3. Powers, in small steps.** 3^5 means 3 × 3 × 3 × 3 × 3. That grows fast, but on a clock there's a trick: **take the remainder after every step**. The end result is the same, and the numbers stay small.

3^5 mod 7:

| Step | Multiply | Remainder on the clock of 7 |
|---|---|---|
| 3^1 | 1 × 3 = 3 | **3** |
| 3^2 | 3 × 3 = 9 | **2** |
| 3^3 | 2 × 3 = 6 | **6** |
| 3^4 | 6 × 3 = 18 | **4** |
| 3^5 | 4 × 3 = 12 | **5** |

So 3^5 mod 7 = 5. (Check: 3^5 = 243, and 243 = 34 × 7 + 5.)

**4. One way is easy, the other way isn't.** From 17 to "2 on a clock with 5 hours" is easy. But if you only hear "2", you can't know whether it was 2, 7, 12, 17 or 22.
Remember this one. A calculation that's easy forwards and hard backwards is exactly what a lock needs.

## Try it

A spreadsheet does the small steps for you. Let's do 3^5 mod 7 again:

1. In cell A1, type `3`.
2. In cell A2, type `=MOD(A1*3, 7)` and press Enter. You see 2.
3. Copy A2 down to A5 (drag the small square in its corner). Row 5 is 3^5: **5**.

(If your spreadsheet complains, type a semicolon in place of the comma: `=MOD(A1*3; 7)`. That depends on the language of your computer.)

This track also has a **workbench**, `by_hand.py`. It shows every step, so you can find the one that went wrong:

```powershell
cd courses\trackE-crypto
py by_hand.py clock 17 5
py by_hand.py power 3 5 7
py by_hand.py practice clock
```

The last one asks you a new question every time. Go back with `cd ..\..` before you check your answers.

## More examples

Optional: read them if the clock still feels strange, or do only the last one.

**1. Days of the week are a clock, too.** It has 7 hours, and they're called days. Today is Wednesday, and a backup is deleted after 45 days. Which day is that?

> 45 = 6 × 7 + 3. The six whole weeks change nothing. Wednesday plus 3 days is **Saturday**.

**2. A number smaller than the clock.** What is 4 mod 9? No whole round of 9 fits in 4, so you take nothing away. All of it is left: **4**. (Not 0, and not "impossible".)

**3. The remainder of the power itself: a typical mistake.** You want 2^10 mod 7. It looks clever to put the 10 on the clock first: 10 mod 7 = 3, and 2^3 = 8, so the answer would be 1. Let's check that with small steps:

| Step | 2^1 | 2^2 | 2^3 | 2^4 | 2^5 | 2^6 | 2^7 | 2^8 | 2^9 | 2^10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Remainder | 2 | 4 | 1 | 2 | 4 | 1 | 2 | 4 | 1 | **2** |

It's 2, and not 1. The 10 isn't a number on the clock. It counts *how often* you multiply, so you can't shorten it this way. Take the remainder of the results, and leave the power alone.

```powershell
py by_hand.py power 2 10 7
```

**4. Now you.** A server writes a log file every hour, and it only has room for 8 of them: `log0` to `log7`. After `log7` it starts again, and writes over `log0`. The first file ever was number 0. Into which file does number 250 go? And is number 243 still there at that moment?

<details><summary>Answer</summary>

250 = 31 × 8 + 2, so it goes into <code>log2</code>. Number 243 is 30 × 8 + 3, so it's in <code>log3</code>. That one is the next to be overwritten, by number 251. So yes, it's still there, for one more hour.

</details>

## Your turn

Open [`answers.txt`](answers.txt) and answer every question. Use paper first, and the workbench to find a mistake. Save, then check from the main course folder: `py check.py E1`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| a remainder as big as the clock, like 7 on a clock with 7 hours | one more whole round fits | take it away: the remainder is 0 |
| 3^5 = 15 | that's 3 × 5 | a power is 3 × 3 × 3 × 3 × 3 |
| a wrong answer after many steps | one small step went wrong, and the rest is built on it | compare your steps with `py by_hand.py power ...` |
| `can't open file ... by_hand.py` | your terminal is in another folder | `cd courses\trackE-crypto` from the main course folder (1b) |

## Explain it back
Why does taking the remainder after every step help?

<details><summary>One good answer</summary>The numbers stay smaller than the clock times the number you multiply by, so you can do each step by hand. The end result is the same.</details>

## Stop point
✅ Good place to stop, or carry on with [E2: Caesar's cipher, and how it breaks](../E2_caesar/README.md).

## Optional challenge
Which day of the week is it 100 days from now? That's a clock with 7 hours. (Not graded.)

---
← [trackE](../README.md) · Next: **[E2: Caesar's cipher, and how it breaks →](../E2_caesar/README.md)**
