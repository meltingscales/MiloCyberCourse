# A2h: Subtracting without SUB

[README](../../../README.md) › [Courses](../../README.md) › [trackA](../README.md) › **A2h: subtracting without SUB**

**Time:** 25–40 min · **Before you start:** [A2g: your first LC-3 program](../2g_add/README.md)

**Ready?** Can you say which register gets the result in `ADD R6, R4, R5`? If not, reread [A2g](../2g_add/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From A2g: what does the PC hold?
   <details><summary>Answer</summary>The address of the next instruction.</details>
2. From A2f: how do you make a number negative in two's complement?
   <details><summary>Answer</summary>Turn every bit around, and add 1.</details>
3. From 3f: what is a hash good for?
   <details><summary>Answer</summary>It shows if something was changed: another content gives another hash.</details>

## Why it matters
The LC-3 has no instruction to subtract. It doesn't need one, and neither does the adder you built in A2e: the same gates can do both.

## You will be able to
- make the number in a register negative
- subtract with only NOT and ADD

## The idea

**1. Minus is plus a negative number.** 7 - 2 is the same as 7 + (-2). And you know from A2f how to get -2:

![2 is 0010. Every bit turned around gives 1101, which is -3. Plus 1 gives 1110, which is -2](negate.svg)

In words: turning the bits around nearly does it, but it lands one step too far. Adding 1 corrects that.

**2. The adder doesn't notice.** 0111 + 1110 is 1 0101. The fifth bit doesn't fit (A2e), and what stays is 0101: 5. The circuit only added, and the result is right. That's the reason why two's complement won against all other ways to write negative numbers.

**3. `NOT` in LC-3** turns every bit of a register around: `NOT R6, R5` puts the turned-around R5 into R6. As always, the first register gets the result. Use a **spare register** for that. If you overwrite the number itself, the old value is gone, and maybe you need it again.

## Demo

**Where:** the main course folder. **Goal:** see what NOT alone does. [`demo.asm`](demo.asm) has only one instruction.

```powershell
py grader/lc3.py run courses/trackA-architecture/2h_subtract/demo.asm --set R5=5
```

**You should see** `R6 = xFFFA = -6`. Not -5: one step is missing.

## More examples

Some surprises around minus. You don't need them for the exercise.

**1. It works in the other direction, too.** Take -4 in 4 bits, 1100. Turn it around: 0011. Add 1: 0100, and that's 4. So minus -4 is 4, with exactly the same two steps. You never have to ask first if a number is negative.

**2. What's minus 0?** Turn 0000 around: 1111. Add 1: 1 0000. The fifth bit doesn't fit, and 0000 is left. Good: there's only one zero. In older ways to write negative numbers there was a "plus 0" and a "minus 0", and each program had to look for both.

**3. One number has no partner.** With 16 bits, the smallest number is -32768, and the biggest is 32767. What's minus -32768?

| step | the 16 bits | as a number |
|---|---|---|
| start | 1000 0000 0000 0000 | -32768 |
| turned around | 0111 1111 1111 1111 | 32767 |
| plus 1 | 1000 0000 0000 0000 | -32768 |

You get the same number back, still negative! 32768 would be right, but it doesn't fit. Imagine a program that says "if the length is negative, make it positive", and then trusts the result. With this one number, the length is still negative. Real programs have had this hole.

**4. Now you.** You want to take 6 away from R3, always the same 6. Do you need `NOT` for that? Write it with one instruction.

<details><summary>Answer</summary>

No: <code>ADD R3, R3, #-6</code>. You know the number when you write the program, so the assembler can make it negative for you. You need <code>NOT</code> when the number is in a register, because then you don't know it.

</details>

## Your turn

Finish [`subtract.asm`](subtract.asm): R0 = R1 - R2. You need only `NOT` and `ADD`. Write a comment behind each line that says what's in the register then.

```powershell
py grader/lc3.py run courses/trackA-architecture/2h_subtract/subtract.asm --set R1=10 --set R2=3
py grader/lc3.py run courses/trackA-architecture/2h_subtract/subtract.asm --set R1=3 --set R2=10
```

What do you expect from the second one? Then check: `py check.py A2h`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| the result is always 1 too small | you turned the bits around, but didn't add 1 | one more `ADD` with `#1` |
| you get R2 - R1 | the wrong one was made negative | R1 stays as it is, and R2 becomes negative |
| the result is xFFF9 and you expected -7 | both are right | xFFF9 is -7; the simulator shows both |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check: `py check.py A2h`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

Why doesn't a CPU need an extra circuit for subtracting?

<details><summary>One good answer</summary>Because minus is plus a negative number. The bits of the second number are turned around, 1 is added, and then the normal adder does the rest.</details>

## Stop point
✅ Good place to stop, or carry on with [A2i: a loop, and a multiplication](../2i_multiply/README.md).

## Optional challenge
Look at the Cin of your 4-bit adder in A2e. How could it do the "add 1" for free? (Not graded.)

---
← [A2g: your first LC-3 program](../2g_add/README.md) · Next: **[A2i: a loop, and a multiplication →](../2i_multiply/README.md)**
