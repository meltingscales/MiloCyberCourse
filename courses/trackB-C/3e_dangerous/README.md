# B3e: Why C is dangerous: two holes, used and fixed

[README](../../../README.md) › [Courses](../../README.md) › [trackB](../README.md) › **B3e: why C is dangerous: two holes, used and fixed**

**Time:** 90–150 min · **Before you start:** [B3c: copying text](../3c_memcpy/README.md)

**Ready?** What's missing in memory when you copy "abc" with 3 bytes? If you don't know, reread [B3c](../3c_memcpy/README.md).

> **Only at home.** You attack two small programs on your own computer, which were written for this. Trying the same on somebody else's computer or website is a crime in most countries, even if nothing breaks ([3l](../../course3-securityFoundations/3l_law_and_ethics/README.md)).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From B3c: how does <code>printf</code> know where a string ends?
   <details><summary>Answer</summary>It goes on until it finds a byte with the value 0.</details>
2. From B3b: what is in the memory that <code>malloc</code> gives you?
   <details><summary>Answer</summary>Whatever was there before.</details>
3. From 0e: why should a program run with as few rights as possible?
   <details><summary>Answer</summary>If somebody takes it over, they get only the rights of the program.</details>

## Why it matters
Microsoft said in 2019 that about 70 percent of the security holes it fixes each year are memory mistakes, like the one in this lesson. If you've used one yourself, you'll see them in code.

## You will be able to
- overwrite a neighbour in memory, and explain why it works
- make a program run your own command
- fix both holes, and check that the fix holds

## New words
- **[buffer overflow](../../course0-computerFoundations/GLOSSARY.md#buffer-overflow)**: writing more into a buffer than fits, so that what's behind it gets overwritten.
- **[little-endian](../../course0-computerFoundations/GLOSSARY.md#little-endian)**: storing the smallest part of a number first.
- **[command injection](../../course0-computerFoundations/GLOSSARY.md#command-injection)**: input that ends up in a command, and brings its own command along.
- **[allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist)**: a list of what's allowed; everything else is refused.

## The idea

This lesson has two halves, each with an attack and a fix. Parts 1 to 3 go with `vuln.c`, and parts 4 and 5 with `lookup.c`. Take a break between them.

**1. The neighbour gets hit.** A train ticket has a seat with room for 8 bytes, and directly behind it, one byte for the class. (Values that belong together like this are called a [struct](../../course0-computerFoundations/GLOSSARY.md#struct). That's the next lesson.) The program copies what you type, and doesn't check the length:

![The seat 12A fits, and the class stays 2. The input 12345678F fills all eight bytes, and the F lands in the class](overflow.svg)

In words: the ninth letter has no room in the seat, so it lands in the next byte. That's the class. This is a [buffer overflow](../../course0-computerFoundations/GLOSSARY.md#buffer-overflow). It's B1b's "nobody checks", used on purpose.

**2. Numbers lie backwards.** The class was a letter. If the neighbour is an `int`, you have to hit 4 bytes, and in the right order. Your PC stores the smallest part first ([little-endian](../../course0-computerFoundations/GLOSSARY.md#little-endian)):

![The number 0A0B0C0D lies in memory as 0D, 0C, 0B, 0A](little-endian.svg)

In words: two hex digits are one byte. The bytes are in the opposite order, but each byte stays as it is. A small number has zeros at the end: 5 is `05 00 00 00`.

You can't type a byte like `0D` on the keyboard, so a small Python program sends them: `b"abc"` are three bytes, `bytes([0x0D])` is one, and `+` puts them together.

**3. The fix is one question:** does it fit? Check the length *before* you copy. If it's too long, cut it off or refuse it. `sizeof t.seat` knows the size, so nobody has to remember the 8.

Compilers also put a guard behind buffers, and systems move the addresses around. That makes attacks harder, but the bug is still there. We switch the guard off (`-fno-stack-protector`), to see the bug itself.

**4. Text that becomes a command.** Some programs build a command out of text, and give it to the shell. Imagine one that runs `echo Hello` and then your name:

```mermaid
flowchart LR
    I["you type:<br>Milo; whoami"] --> P["the program glues it:<br>echo Hello Milo; whoami"] --> S["the shell sees<br>two commands"]
    S --> A["echo Hello Milo"]
    S --> B["whoami"]
```

In words: for the shell, `;` ends a command. It can't know that your `;` was meant to be part of a name. This is [command injection](../../course0-computerFoundations/GLOSSARY.md#command-injection). Quotes around the input don't help: a quote in the input ends them, and what follows is a command again.

**5. Same root, same cure.** In both programs, somebody trusted the input. The attacker decides what's in it, so check it before you use it. An [allowlist](../../course0-computerFoundations/GLOSSARY.md#allowlist) names what's allowed ("letters and spaces") and refuses everything else. The other way round, a list of forbidden signs, always misses one.

## Demo

**Where:** Ubuntu, in this lesson's folder. **Goal:** travel first class. [`demo.c`](demo.c) is the ticket program. Compile it without the guard:

```bash
cd ~/course/courses/trackB-C/3e_dangerous
gcc -std=c11 -O0 -fno-stack-protector -U_FORTIFY_SOURCE demo.c -o demo
./demo
```

Type `12A`. Start it again, and type `12345678F`. **You should see** `class: 2`, and the second time `class: F`.

And the shell, without any program:

```bash
bash -c "echo Hello Milo; whoami"
```

**You should see** the greeting, and then your user name.

## More examples

Cases for both halves of the lesson. The first two belong to the overflow, the others to the injection.

**1. See the bytes of a number.** This prints the four bytes of an int in the order in which they lie in memory. 443 is 0x01BB:

```c
#include <stdio.h>

int main(void) {
    int port = 443;
    unsigned char *byte = (unsigned char *)&port;
    for (int i = 0; i < 4; i++) {
        printf("%02x ", byte[i]);
    }
    printf("\n");
    return 0;
}
```

```text
bb 01 00 00
```

The smallest part, `bb`, comes first. (`(unsigned char *)&port` means: take the address of `port`, but read single bytes there.) Change 443 to another number, and guess first.

**2. An overflow doesn't stop at the neighbour.** Back to the ticket of the demo. Its note at the start is `window`. Now somebody types 11 characters, `12345678Fhi`:

| bytes | field | what lands there |
|---|---|---|
| 0 to 7 | `seat` | `12345678` |
| 8 | `travel_class` | `F` |
| 9 and 10 | the first two of `note` | `hi` |

So the note is `hindow` now. The first letters were overwritten, and the rest is old. In real attacks, the program often crashes at such an accidental hit. For a defender, a program that crashes with long inputs is a warning sign.

**3. Forbidding one sign isn't enough.** A programmer heard about `;`, and refuses every input that contains it. In Ubuntu, try this:

```bash
bash -c 'echo Hello $(whoami)'
```

There's no `;` in it. Still, the shell runs `whoami` first, and puts its output into the text. `|`, `&` and a new line can start commands, too. That's the weak point of every list of forbidden things: you need to know all of them.

**4. Now you.** A tool asks for a server name. Its allowlist is: letters, digits, dots and hyphens. Which of these inputs does it take?

```
web-01.example.com
192.0.2.7
web-01 | sort
$(whoami)
```

<details><summary>Answer</summary>

The first two. The third has spaces and a <code>|</code>, and the last one has a <code>$</code> and parentheses. The programmer didn't have to think of any of these tricks: whatever isn't on the list stays outside. The price is that a new kind of name, for example one with an underscore, is refused until somebody adds it.

</details>

## Your turn

There are four parts. You can check after each one, with `cd ~/course` and `python check.py B3e`.

**First half: the overflow**

1. **Attack.** Read [`vuln.c`](vuln.c). Draw the first 20 bytes of the struct on paper. What has to be in which byte, so that you get `ACCESS GRANTED`? Write it into [`payload.py`](payload.py), and send it:
   ```bash
   gcc -std=c11 -O0 -fno-stack-protector -U_FORTIFY_SOURCE vuln.c -o vuln
   python3 payload.py | ./vuln
   ```
   The `|` gives the output of the first program to the second one, as if you had typed it.
2. **Fix.** [`vuln_fixed.c`](vuln_fixed.c) is a copy with the same hole. Add the check. A name that's too long is cut off, and the `\0` needs a place too. Then send your payload to it: it must not work any more.

☕ Good place for a break.

**Second half: the injection**

3. **Attack.** [`lookup.c`](lookup.c) looks names up in a phone book, with the command `grep -i 'NAME' phonebook.txt`. (`grep` prints the lines of a file that contain a text.) Make it print `secret.txt` instead. Write the whole command on paper, with your input in it, and look at the quotes. Then fill in [`injection.py`](injection.py).
   ```bash
   gcc -std=c11 -Wall lookup.c -o lookup
   echo "my secret" > secret.txt
   python3 injection.py | ./lookup
   ```
4. **Fix.** In [`lookup_fixed.c`](lookup_fixed.c), check each character of `name` with an allowlist: letters and spaces. For anything else, print `Invalid name` and return 1.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `ACCESS DENIED (is_admin is 0x...)` | you hit it, but with the wrong value | compare the number with 0x1337. Are the bytes in the right order? |
| plain `ACCESS DENIED` | you didn't get as far as `is_admin` | how many bytes does `name` have? |
| `Syntax error: Unterminated quoted string` | one quote is left over | what comes behind your input in the command? `#` makes the rest a comment |
| your fix also changes normal names | the check cuts too early | 15 letters have to fit |
| `Invalid name` for Alice | the check stops at the new line or at the end | go only as far as the `\0` |
| `FILLMEIN` in the grader's message after a fix | the comment is still there | delete the comment with `FILLMEIN` |

If you've been at this for more than 300 minutes, stop and ask your mentor; that's information, not failure.

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. Save, then check from the main course folder: `python check.py B3e`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

A programmer says: "I just made the buffer bigger, so it's fixed." What do you answer?

<details><summary>One good answer</summary>An attacker just sends more. The size was never the problem: nobody checks if the input fits. With a check, even a small buffer is safe.</details>

## Stop point
✅ Good place to stop, or carry on with [B3f: structs: values that belong together](../3f_structs/README.md).

## Optional challenge
Read what `sudo` did in 2021: search for "Baron Samedit". It was a buffer overflow too. Why was it worse in `sudo` than in a game? (Not graded.)

---
← [B3d: speed: sorting a million numbers](../3d_speed/README.md) · Next: **[B3f: structs: values that belong together →](../3f_structs/README.md)**
