# 3h: Phishing and social engineering

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3h: phishing and social engineering**

**Time:** 30–45 min · **Before you start:** [3g: passwords and MFA](../3g_passwords/README.md)

**Ready?** Can you explain what MFA adds to a password? If not, reread [3g](../3g_passwords/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3g: your phone asks you to approve a login that you didn't start. What does that mean?
   <details><summary>Answer</summary>Somebody has your password. Deny it, change the password, and report it.</details>
2. From 2d: who owns <code>paypal.com.login-check.example</code>?
   <details><summary>Answer</summary>The owner of <code>login-check.example</code>. Read the name from the right.</details>
3. From 0b: what is <code>invoice.pdf.exe</code>?
   <details><summary>Answer</summary>A program. Only the last extension counts.</details>

## Why it matters
It's often easier to ask somebody for the key than to break the lock. Many big break-ins start with one message to one person on a busy day, and that person was not stupid.

## You will be able to
- recognize the tricks that work on people
- check a message in a few seconds
- do the right thing after a wrong click

## New words
- **[phishing](../../course0-computerFoundations/GLOSSARY.md#phishing)**: a fake message that tries to get your password, your money or a click.
- **[social engineering](../../course0-computerFoundations/GLOSSARY.md#social-engineering)**: tricking people instead of computers.

## The idea

**1. The tricks work on feelings.** **Social engineering** means getting something by fooling a *person*. **Phishing** is the version by message: an email, a text, a chat, or a phone call. The story is different each time, and the buttons it pushes are always the same:

* **hurry:** "within 2 hours, or your account will be closed"
* **authority:** "this is the director", "this is the police"
* **fear** or **greed:** "strange login", "you've won"
* **secrecy:** "don't tell anybody"
* **helpfulness:** "I'm new here, can you hold the door?"

A strong feeling *and* a request? Then stop. That pause is your best defense.

**2. Look at what can't be faked so easily.** The name, the logo and the text can all be copied perfectly, and spelling mistakes have become rare. So don't look at how it *looks*:

![An email that seems to come from Coastbank, with four numbered notes: the real domain in the sender's address, the hurry, the request for a password, and the real domain in the link.](phishing-mail.svg)

In words: (1) the sender's address really belongs to `secure-login.example`, not to the bank. (2) It's in a hurry. (3) It asks for a password. (4) The link goes to that same strange domain.

Put the mouse on a link, without clicking, and you see where it really goes. Then read the name from the right (2d). On a phone, press and hold the link.
And even a message from a colleague's real address can be false, if somebody got into that colleague's mailbox.

**3. Check it another way.** Not sure? Don't use anything *from the message*: no link, no phone number, no reply. Go to the website the way you always do, or call the number you already have.

```mermaid
flowchart TD
    M["a message asks me<br>to do something"] --> F{"Hurry, fear, a secret,<br>money or a password?"}
    F -->|"no"| L{"Do the sender<br>and the link fit?"}
    F -->|"yes"| C["check it another way:<br>a number or website<br>that I already know"]
    L -->|"no"| C
    L -->|"yes"| O["fine"]
    C -->|"it's real"| O
    C -->|"it's not"| R["report it"]
```

In words: if a message pushes you, or if the sender or the link doesn't fit, check it in a way that the sender doesn't control. If it's false, report it.

**4. If you clicked, say so.** It happens to security people too. Report it *right away*, and change the password. A company that shouts at people who report gets silence next time, and silence is what attackers need.

## More examples

Four more messages, taken apart. Skip them if you'd like to test yourself on the inbox right away. All names are made up.

**1. Ugly, and real.** From Kim, `kim@lindenclinic.example`, your own company's domain:

```text
cant make 3pm, 4 ok? K
```

No greeting, a typo, no signature. But the address fits, it doesn't ask for money, a password or a click, and nobody is in a panic. That's a normal colleague on a phone. Bad spelling isn't proof of phishing, just as good spelling isn't proof of the opposite.

**2. Beautiful, and false.** Same company:

```text
From:     HR Team <hr@lindenclinic-staff.example>
Subject:  New salary table
Dear colleague, please sign in to see your new salary. The page closes today at 12:00.
```

| Piece | What you see |
|---|---|
| `lindenclinic-staff.example` | not `lindenclinic.example`. A hyphen makes it another name |
| "new salary" | curiosity: nearly everybody wants to know |
| "closes today at 12:00" | hurry |
| "sign in" | they want your password |

**3. The right address, and still wrong.** A supplier that you know, `billing@paperhouse.example`, writes: "We changed banks. Please pay the next invoice to this new account." You check the address, letter by letter. It's really theirs!
But somebody may be *in* their mailbox. For a new account number, always call, using the number from an old invoice. This trick costs companies a lot of money, because the usual checks say "fine".

**4. Now you.** A text message from an unknown number: "Hi, it's me! My phone fell in the water, this is my new number. Can you pay something for me today? I'll explain tonight." Which feelings does it use? How do you check it?

<details><summary>Answer</summary>

Helpfulness (somebody close to you is in trouble) and hurry ("today"). Notice that it gives no name: *you* fill that in. Call the *old* number, or ask somebody in the family. Don't ask in the same chat, because there the attacker answers.

</details>

## Try it

Practice reading senders. Open your own mailbox and take three real messages, from a shop, a bank or a service you use. For each one, look at the full address of the sender (click on the name to see it), and put your mouse on a link without clicking it. Which registered name do you see?

Good messages pass this test too, so you learn what normal looks like.

## Your turn

You work at Harbor Bikes, and there are five messages in your **[`inbox.txt`](inbox.txt)**. Decide which ones are phishing.
Write your answers in [`answers.txt`](answers.txt), save, then check: `py check.py 3h`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "there are no spelling mistakes, so it's real" | good text costs nothing anymore | look at the domain, and at what it asks |
| "the sender's name is right" | anybody can type any name | look at the address behind the name |
| replying to ask "is this really you?" | the attacker answers: yes! | use a number that you already know |

## Explain it back
Why do phishing messages nearly always have a deadline?

<details><summary>One good answer</summary>Because people who are in a hurry don't stop to check. The deadline takes away the few seconds in which you'd notice that something is wrong.</details>

## Stop point
✅ Good place to stop, or carry on with [3i: updates and backups](../3i_patches_and_backups/README.md).

## Optional challenge
Write a short warning about phishing for somebody in your family. Three sentences, without a single technical word. (Not graded.)

---
← [3g: passwords and MFA](../3g_passwords/README.md) · Next: **[3i: updates and backups →](../3i_patches_and_backups/README.md)**
