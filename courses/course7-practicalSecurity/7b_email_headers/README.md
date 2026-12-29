# 7b: What an email doesn't show you

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7b: what an email doesn't show you**

**Time:** 35–50 min · **Before you start:** [7a: taking a link apart](../7a_links/README.md)

**Ready?** Can you find the owner in a long link? If not, reread [7a](../7a_links/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7a: which part of a link shows the owner?
   <details><summary>Answer</summary>The end of the host: the last two parts before the first single slash.</details>
2. From 3h: which feelings do phishing messages play on?
   <details><summary>Answer</summary>Hurry, fear, greed, authority, secrecy, and wanting to help.</details>
3. From 0b: why is `invoice.pdf.exe` dangerous?
   <details><summary>Answer</summary>Only the last extension counts, so it's a program.</details>

## Why it matters
A mail shows you a name and a text, and the sender chose both. Behind it is a page of technical lines that the sender can't choose so freely. That's where analysts look.

## You will be able to
- find the real sender and the real reply address
- read the results spf, dkim and dmarc
- say which attachments can run a program

## New words
- **[email headers](../../course0-computerFoundations/GLOSSARY.md#email-headers)**: the technical lines above a mail: from where, to whom, and what was checked.
- **[macro](../../course0-computerFoundations/GLOSSARY.md#macro)**: a small program inside a document.

## The idea

> 🎫 **From Pia, in Finance:** "Ruth wants me to pay something today, but it feels strange. Can you look at it?"

**1. A mail is a letter in an envelope.** Anybody can write any name on the paper inside. The **headers** are the envelope, with the notes that the post offices wrote on it.

![An envelope and a letter. On the envelope: Return-Path bounce at mass-mail.example, and the stamp dmarc fail. In the letter: From Coastbank, service at coastbank.example, and an arrow from Reply-To to help-point.example.](envelope.svg)

In words: the letter says it's from the bank. The envelope says that it was sent by `mass-mail.example`, that the check failed, and that your answer would go to `help-point.example`.

| Line | What it tells you |
|---|---|
| **From** | who it *says* it's from |
| **Reply-To** | where your answer goes. Another domain than From? Be careful |
| **Return-Path** | who gets a message if it can't be delivered. A mailing company here is normal for newsletters |
| **Authentication-Results** | what *your own* mail server checked when the mail came in |

**2. Three checks.** Your mail server asks the domain in the mail: "was this you?"

* **spf**: is the computer that sent it on the domain's list?
* **dkim**: is there a good digital signature of the domain on it?
* **dmarc**: do those fit with the domain in the **From** line? This is the one to look at first.

`dmarc=fail` with a From line of your own director: somebody only *typed* that address.
`dmarc=pass` means: it really comes from **that domain**. It doesn't mean that the domain is honest! An attacker registers `coastbank-service.example`, sets it up neatly, and passes everything. So after a "pass", you still have to read the name (7a).

```mermaid
flowchart TD
    M["a mail"] --> D{"dmarc?"}
    D -->|"fail"| F["the From line<br>may be false"]
    D -->|"pass"| N{"is it the domain<br>that I expect?"}
    N -->|"no"| L["a lookalike"]
    N -->|"yes"| W{"does it ask for something<br>strange or urgent?"}
    W -->|"no"| O["probably fine"]
    W -->|"yes"| C["check it another way:<br>the mailbox itself<br>may be stolen"]
```

In words: a fail means that the sender's address may be false. After a pass, check if it's the right domain. And even then, a strange request needs a phone call, because somebody could be inside that mailbox.

**3. Attachments.** Ask one question: can this file *run* something?

* **Programs:** `.exe`, `.scr`, `.js`, `.bat`, `.ps1`, `.msi`, and `.lnk` (a shortcut that can start anything).
* **Documents with a program inside:** `.docm`, `.xlsm`. The **m** stands for **macro**. "Click Enable Content" is the attacker's favorite sentence.
* **Boxes that hide one of these:** `.zip`, `.iso`.
* A `.pdf` or a `.jpg` can't normally run anything, if your programs are up to date (3i). A PDF can contain a bad *link*, though.

## More examples

More envelopes to practise with, shortened to the lines that matter. All of them are made up.

**1. A normal newsletter.** Compare it with the one in the picture above:

```
Return-Path: <bounce@mail-house.example>
Authentication-Results: mail.yourcompany.example; spf=pass; dkim=pass; dmarc=pass
From: City Museum <news@citymuseum.example>
Reply-To: news@citymuseum.example
Subject: Our summer program
```

Another domain in Return-Path, and still fine: the museum lets a mailing company send its newsletter. dmarc says that this really comes from `citymuseum.example`, your answer goes there too, and nobody wants anything urgent.

**2. Can it run something?** Look at the *last* ending only:

| Attachment | Can it run? | Why |
|---|---|---|
| `summer-program.pdf` | normally no | but look at links in it before you click |
| `photo.jpg.scr` | yes | the last ending counts (0b). `.jpg` is only a part of the name |
| `minutes.docx` | no macro in it | with an **m** at the end, it could have one |
| `scans.zip` | you can't tell yet | it's a box. What counts is what's inside |

**3. Everything passes, and it's still false.** The mail is from `jonas@citymuseum.example`, a colleague that you know. dmarc=pass, and the name is right letter by letter. The text: "Are you at your desk? I need five gift cards for a surprise. Send me photos of the codes, it's urgent."
The checks tell you that it came from Jonas's mailbox. They can't tell you who's sitting in it. The request is strange and urgent, so you call Jonas on the number that you already have. If he knows nothing about it, his mailbox is stolen, and that's an incident.

**4. Now you.** What's odd here, and what do you do?

```
Authentication-Results: mail.yourcompany.example; spf=pass; dkim=pass; dmarc=pass
From: Ticket office <office@citymuseum.example>
Reply-To: office@citymuseum-desk.example
Subject: Please send us your bank details for the refund
```

<details><summary>Answer</summary>

The sender's address is genuine, but your answer would go to another domain. There can be a harmless reason, like a service company that answers the mail. Or somebody is in the museum's mailbox and wants to get the answers out of it. You can't see which one it is. It asks for bank details, so you don't reply. You ask the museum in another way, with a number from its own website.

</details>

## Try it

Look at the headers of a real mail in your own mailbox:

* **Gmail:** open the mail, click the three dots at the top right, then **Show original**.
* **Outlook on the web:** open the mail, click the three dots, then **View**, then **View message source** (the names can differ a little).

Find `From`, `Reply-To` and `dmarc=`. Do it with a mail from a shop or a bank that you know, so you see what normal looks like. Real headers are much longer than the ones in this lesson. Search with `Ctrl+F`.

## Your turn

Three mails came in at Harbor Bikes: [`mail-1.txt`](mail-1.txt), [`mail-2.txt`](mail-2.txt) and [`mail-3.txt`](mail-3.txt). The company's own domain is `harborbikes.example`. Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "three times pass, so it's safe" | the checks prove the domain, not the honesty | read the domain name |
| "the Return-Path is another domain, so it's false" | shops often let a mailing company send their mail | look at dmarc, and at what it asks |
| opening the attachment to see what it is | that's how it starts | look at the extension first |

## Explain it back
What does dmarc=pass prove, and what doesn't it prove?

<details><summary>One good answer</summary>It proves that the mail really comes from the domain in the From line. It doesn't prove that this domain belongs to who you think, or that the sender is honest.</details>

## Stop point
✅ Good place to stop, or carry on with [7c: how strong is a password?](../7c_passwords/README.md).

## Optional challenge
Find a newsletter in your mailbox where From and Return-Path are different domains. Why is that? (Not graded.)

---
← [7a: taking a link apart](../7a_links/README.md) · Next: **[7c: how strong is a password? →](../7c_passwords/README.md)**
