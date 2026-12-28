# 2g: HTTPS and certificates

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2g: HTTPS and certificates**

**Time:** 25–35 min · **Before you start:** [2f: HTTP](../2f_http/README.md)

**Ready?** Can you point at the host in a URL? If not, reread [2f](../2f_http/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2f: what does status 403 mean?
   <details><summary>Answer</summary>The server understood you, and refuses: you're not allowed to see it.</details>
2. From 2d: in `bank.com.login-help.example`, who owns the name?
   <details><summary>Answer</summary>The owner of <code>login-help.example</code>. Read from the right.</details>
3. From 0e: what does Windows ask before a program changes the whole computer, and why?
   <details><summary>Answer</summary>For permission (User Account Control), so that nothing gets administrator rights unnoticed.</details>

## Why it matters
"Look for the lock" is old advice, and half wrong. Most phishing sites have one too. You should know exactly what it promises, and what it doesn't.

## You will be able to
- say what HTTPS protects, and what it doesn't
- read the important lines of a certificate
- react well to a browser warning

## New words
- **[HTTPS](../../course0-computerFoundations/GLOSSARY.md#https)**: HTTP inside an encrypted connection.
- **[encryption](../../course0-computerFoundations/GLOSSARY.md#encryption)**: scrambling data so that only somebody with the right key can read it.
- **[certificate](../../course0-computerFoundations/GLOSSARY.md#certificate)**: a digital ID card that ties a website's name to its key.

## The idea

**1. HTTP is a postcard, HTTPS a sealed envelope.** Your data passes many devices on its way: the Wi-Fi, routers, your provider. With plain HTTP, all of them can read it, and even change it. HTTPS is the same HTTP inside an **encrypted** connection. The technique is called **TLS**.

```mermaid
flowchart TB
    subgraph A["HTTP, port 80"]
        direction LR
        B1["you"] -->|"password=tulip"| E1["someone on<br>the same Wi-Fi"] -->|"password=tulip"| S1["website"]
    end
    subgraph H["HTTPS, port 443"]
        direction LR
        B2["you"] -->|"x9$kQ..."| E2["someone on<br>the same Wi-Fi"] -->|"x9$kQ..."| S2["website"]
    end
    A ~~~ H
```

In words: with HTTP, somebody in between can read the password. With HTTPS, they only see scrambled data. They can still see roughly *which* site you visit, but not what you do there.

**2. But who are you talking to?** Encryption is no use if there's a scammer at the other end. So the website shows a **certificate**: "this key belongs to www.example.com", signed by a **certificate authority** (CA) that your browser trusts. The browser checks three things:

```mermaid
flowchart LR
    C["certificate"] --> N{"for this<br>exact name?"} -->|"yes"| D{"still valid<br>today?"} -->|"yes"| T{"signed by a CA<br>I trust?"} -->|"yes"| OK["connection OK"]
    N -->|"no"| W["warning"]
    D -->|"no"| W
    T -->|"no"| W
```

In words: is the certificate for exactly this name, is today between its two dates, and did a trusted authority sign it? One "no" is enough for a warning. It works like a passport check: name, date, and an issuer you trust.

**3. What the lock does and doesn't say.**

| HTTPS says | HTTPS doesn't say |
|---|---|
| nobody in between can read or change it | the site is honest |
| you're really talking to the name in the address bar | the name is the one you *meant* |
| | the site is free of viruses, or well secured |

A scammer who owns `paypa1-login.example` can get a real certificate for that name. So: check the *name* first (2d), and then the lock.

And if the browser warns you, stop. It's often something innocent, like an expired certificate, but you can't tell from the outside. Never log in on such a page.

## Try it

Open <https://example.com> in your browser. Click the symbol to the left of the address, then **Connection is secure**, and open the certificate. Find who it's issued to, who issued it, and its two dates.
(The names of the buttons differ a little per browser.)

The questions use a saved one: **[`certificate.txt`](certificate.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2g`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it has a lock, so it's safe" | the lock is about the connection, not about the owner | read the name from the right first |
| every https site gives a warning | often the date on your own PC is wrong | check the clock (you'll meet this in 2j) |
| clicking through a warning "just this once" | that's exactly what an attacker hopes for | stop, and try another network or ask |

## Explain it back
A friend says: "This shop has a lock, so I can safely pay." What do you add?

<details><summary>One good answer</summary>The lock says that nobody can listen in, and that you're talking to the name in the address bar. It doesn't say who's behind that name, so check the name and the shop too.</details>

## Stop point
✅ Good place to stop, or carry on with [2h: firewalls](../2h_firewalls/README.md).

## Optional challenge
Compare two certificates, for example of your bank and of example.com: who issued them, and for how long are they valid? (Not graded.)

---
← [2f: HTTP: asking for a page](../2f_http/README.md) · Next: **[2h: firewalls →](../2h_firewalls/README.md)**
