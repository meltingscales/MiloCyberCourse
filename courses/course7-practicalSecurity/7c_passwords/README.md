# 7c: How strong is a password?

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7c: how strong is a password?**

**Time:** 30–45 min · **Before you start:** [7b: what an email doesn't show you](../7b_email_headers/README.md)

**Ready?** Can you say why every site needs its own password? If not, reread [3g](../../course3-securityFoundations/3g_passwords/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7b: which line of a mail decides where your answer goes?
   <details><summary>Answer</summary>Reply-To.</details>
2. From 3g: how does an attacker find a password from a stolen hash?
   <details><summary>Answer</summary>By guessing: hash a guess, and compare. Common passwords first.</details>
3. From 3a: what are the three things that security protects?
   <details><summary>Answer</summary>Confidentiality, integrity and availability.</details>

## Why it matters
"At least 8 characters, a capital, a digit and a sign." You've seen that rule a hundred times, and it leads to bad passwords. Here you calculate for yourself what really counts.

## You will be able to
- calculate how many possibilities a password has
- tell a strong password from one that only looks strong
- give advice that people can follow

## New words
- **[passphrase](../../course0-computerFoundations/GLOSSARY.md#passphrase)**: a password made of several random words.
- **[credential stuffing](../../course0-computerFoundations/GLOSSARY.md#credential-stuffing)**: trying leaked names and passwords on other websites.

## The idea

> 🎫 **From Ruth, the director:** "I found a list of passwords next to the coffee machine. How bad is this, and what rule should we have?"

**1. Count the possibilities.** A password of 2 small letters can be aa, ab, ac ... zz. That's 26 × 26 = 676. For 8 letters it's 26 multiplied by itself 8 times: 26^8, about 209 thousand million.

So there are two ways to get more: **more kinds** of characters, or **more places**. Look what that does:

![Bars for the number of possibilities. 8 small letters: 12 digits long. 8 characters of all kinds: 16 digits long. 12 small letters: 17 digits long. 5 random words: 20 digits long. 16 small letters: 23 digits long.](possibilities.svg)

In words: every digit means ten times as many possibilities. Four extra small letters do more than all the signs and capitals together. **Length wins.**

**2. But only if it's random.** `Winter2026!` has 11 characters of four kinds, and it's guessed in no time. Attackers don't start at aaaaaaaa. They start with lists of leaked passwords, then words with a year and a sign, then the name of your company. A capital comes first and the `!` comes last, because that's what *people* do.

A **passphrase** of five random words is long, random, and you can still remember it: `lantern-otter-gravel-sunday-pickle`. The words must be picked by *chance* (with dice or by your password manager), and not from a song.

**3. Never twice.** Websites get broken into. Then the attackers take the leaked names and passwords, and try them everywhere: your mail, your bank, your shop. That's **credential stuffing**. The strongest password in the world doesn't help, if you used it in two places.

```mermaid
flowchart LR
    A["small website<br>is hacked"] --> B["your name and<br>password leak"] --> C["they try it on<br>your mail"] --> D["with your mail,<br>they reset all<br>the others"]
```

In words: one leak at a small website can open your mailbox, and with your mailbox they can reset the password of everything else. So your mail needs its own password, and MFA.

**4. Rules that work.** The old advice was: short, complicated, and new every month. People then choose `Harbor01`, `Harbor02`. Today's advice (also from the American standards office, NIST) is:
* long, and no strange rules about signs
* check new passwords against lists of leaked ones
* change it when there's a **reason**, like a leak, not because the month is over
* a password manager, and MFA (3g)

## More examples

Optional, with some more numbers to calculate. No real passwords, please.

**1. A PIN of six digits.** Each place has 10 possibilities: `py desk.py guess 6 10` gives 1,000,000. On a website that allows 100 guesses an hour, trying them all takes 10,000 hours, more than a year. On stolen hashes, it takes less than two minutes. So a short PIN is only good where somebody counts the wrong tries: your phone or your bank card, which lock themselves.

**2. "But I replaced some letters!"** Look at `P@ssw0rd-Berlin`. 15 characters, four kinds. How was it made?

| Piece | What an attacker's list has |
|---|---|
| `P@ssw0rd` | the most common password there is, and `@` for a and `0` for o are the first swaps that a program tries |
| `-` | a sign between two words |
| `Berlin` | every big city |

The possibilities per place don't matter here, because nobody guesses it place by place. They guess it piece by piece, and there are only three.

**3. A forum was broken into. What does Nadia change?** Her password there was `Tulip-forum-88`.

| Account | Password | Change it? |
|---|---|---|
| the forum | `Tulip-forum-88` | yes, it leaked |
| online shop | `Tulip-forum-88` | yes, at once: it's the same one |
| mail | `Tulip-mail-88` | yes! Whoever sees the first one can guess this one |
| bank | made by her password manager, and only used there | no: there's no reason |

The third row is the one that people forget. A pattern is nearly as bad as the same password.

**4. Now you.** What has more possibilities: four random words from a list of 7776, or 14 random small letters? Guess first, then ask the tool. And which one would you rather type every morning?

<details><summary>Answer</summary>

`py desk.py guess 4 7776` gives a number with 16 digits, and `py desk.py guess 14 26` one with 20 digits. So the 14 letters win, by about 18,000 times. But `qzvkwtmxuhbnra` is hard to remember and to type. That's why passphrases have five or more words: each extra word makes it 7776 times harder. For everything that you don't type yourself, let the password manager make something long.

</details>

## Try it

```powershell
cd courses\course7-practicalSecurity
py desk.py guess 8 26
py desk.py guess 8 95
py desk.py guess 12 26
py desk.py guess 5 7776
```

The first number is how long the password is, and the second is how many possibilities each place has: 26 small letters, 95 characters of every kind, or 7776 words on a list.

Don't type your real passwords in here, or in any website that promises to test them.

## Your turn

Read Ruth's note, [`accounts.txt`](accounts.txt). Then answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7c`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it has a sign and a capital, so it's strong" | people put them in the same places | ask: was it chosen by chance? |
| "I'll use my strong password everywhere" | one leak opens all of them | a different one for each account, in a password manager |
| a number that's far too big in a spreadsheet, like 2.08E+11 | the spreadsheet makes it short | use the tool, or make the column wider |

## Explain it back
A friend asks for one tip about passwords. What do you say?

<details><summary>One good answer</summary>Use a password manager, so that every account gets its own long random one, and turn on MFA for your mail first.</details>

## Stop point
✅ Good place to stop, or carry on with [7d: reading a certificate](../7d_certificates/README.md).

## Optional challenge
Go to `haveibeenpwned.com` and look up your own mail address (not your password). In which leaks was it? Change those passwords. (Not graded.)

---
← [7b: what an email doesn't show you](../7b_email_headers/README.md) · Next: **[7d: reading a certificate →](../7d_certificates/README.md)**
