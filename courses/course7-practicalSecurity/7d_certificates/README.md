# 7d: Reading a certificate

[README](../../../README.md) › [Courses](../../README.md) › [course7](../README.md) › **7d: reading a certificate**

**Time:** 25–40 min · **Before you start:** [7c: how strong is a password?](../7c_passwords/README.md)

**Ready?** Can you explain what the lock in the address bar means? If not, reread [2g](../../course2-networks/2g_https/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 7c: why must every account have its own password?
   <details><summary>Answer</summary>If one website leaks it, attackers try it on all the others.</details>
2. From 2g: what does a certificate do?
   <details><summary>Answer</summary>It ties a website's name to its key, signed by an authority that your browser trusts.</details>
3. From 7a: why does `https` at the start of a link not mean that it's honest?
   <details><summary>Answer</summary>It only means that the connection is encrypted, to whoever owns that name.</details>

## Why it matters
Your browser checks a certificate for every site, and it only complains when something is wrong. Then you have to decide in three seconds. This lesson makes that easy.

## You will be able to
- read who a certificate is for, who signed it, and how long it's valid
- explain the four common warnings
- know when the problem is on your own side

## New words
- **[self-signed certificate](../../course0-computerFoundations/GLOSSARY.md#self-signed-certificate)**: a certificate that nobody else vouches for: it was signed by its own maker.

## The idea

> 🎫 **From Tom, in the workshop:** "My browser says 'not secure' on our own mail page. Can I click it away?"

**1. Three questions.** A certificate is like a passport. You look at the name, the date, and who gave it out:

| Question | Where to look | If it's wrong |
|---|---|---|
| Is it for **this name**? | "Issued to", and the list of other names | you may be talking to a different server |
| Is it valid **today**? | "Valid from" and "Valid until" | somebody forgot to renew it, or your clock is wrong |
| Who **signed** it? | "Issued by" | nobody that your browser trusts vouches for it |

```mermaid
flowchart TD
    C["a certificate"] --> N{"for this name?"}
    N -->|"no"| X1["warning: wrong name"]
    N -->|"yes"| D{"valid today?"}
    D -->|"no"| X2["warning: expired,<br>or not valid yet"]
    D -->|"yes"| S{"signed by somebody<br>we trust?"}
    S -->|"no"| X3["warning: self-signed<br>or unknown"]
    S -->|"yes"| O["the lock.<br>Now read the name yourself!"]
```

In words: the browser checks the name, the dates and the signature. If all three are right you get the lock, and then it's your turn: is this the name that you wanted?

A star means "any one word here": `*.harborbikes.example` is good for `shop.harborbikes.example`, but not for `harborbikes.example` itself.

**2. What a warning means.**
* **Expired** is mostly carelessness. Certificates last less than a year, and soon only weeks, so companies renew them automatically. If that breaks, you get this.
* **Self-signed** is normal on your own router or a test machine: nobody else vouches for it, and you know what it is. On a website on the internet it isn't normal.
* **Wrong name** is the one to take most seriously.
* **Every website** gives a warning? Then the problem is on *your* side: your computer's clock is wrong, or something sits in between and opens the traffic (a hotel's login page, some company networks, or an attacker).

If it's your own company's site, get it repaired. Don't tell people to click it away: they'll do it on a false site too.

**3. What the lock doesn't say.** Anybody who owns a name can get a certificate for it, for free, in a minute. False sites have perfect ones. The certificate says "this really is `coastbank-login.example`". Whether that's your bank is a question for 7a.

One useful hint: a false site is often only a few days old, and so is its certificate.

## More examples

A few extra passports to check, if you like. All made up. Today is **10 March 2026** in these examples.

**1. What does the star cover?** A certificate was issued to `*.citymuseum.example`, and nothing else is on it.

| Address | Good? | Why |
|---|---|---|
| `tickets.citymuseum.example` | yes | one word in place of the star |
| `citymuseum.example` | no | there's no word where the star is |
| `old.tickets.citymuseum.example` | no | two words, and the star is only one |
| `tickets.citymuseum.example.net` | no | it ends in another name |

That's why most companies put both on their list: `*.citymuseum.example` and `citymuseum.example`.

**2. All the sites are "not valid yet".** Karl's old laptop was in a drawer for two years, and its battery was empty. Today every website gives a warning. One certificate says *Valid from: 2 February 2026*, and the clock on the laptop says 1 January 2020. For the laptop, that certificate comes from the future. Karl sets the clock right, and all the warnings are gone. Nothing was wrong with the websites.

**3. The wrong name, and a harmless reason.** You type `https://www.citymuseum.example`. The certificate is only for `citymuseum.example`, without `www`. The browser warns: wrong name. The owner is the same, and somebody forgot one line when they ordered it. You found that out by *reading* the two names. If the certificate were for `cheap-hosting.example`, you'd have no such explanation. In both cases you don't click it away. In the first one, you tell the museum.

**4. Now you.** Two self-signed certificates, both with "Issued by" the same as "Issued to". Which one worries you?
* **A:** This morning you plugged in a new printer. You open its settings page, `https://192.168.1.44`, from your own desk.
* **B:** You're in a hotel, and open your web mail. Yesterday it had a certificate from a well-known issuer.

<details><summary>Answer</summary>

B. Your mail's certificate was fine yesterday, and now nobody vouches for it. Something in between may be answering in its place, so don't log in. Use your phone's own connection, and compare.

A is normal: a printer makes its own certificate, you know the device, and you're in your own network.

</details>

## Try it

Look at a real one:

1. Open a website that you know, like your bank.
2. Click on the sign to the left of the address (a lock, or two small sliders), then **Connection is secure**, then **Certificate is valid**. In Firefox: the lock, **Connection secure**, **More information**, **View Certificate**.
3. Find the name, the two dates, and who issued it. How many other names does it have?

## Your turn

Five certificates are waiting in [`certificates.txt`](certificates.txt). Answer the questions in [`answers.txt`](answers.txt), save, and check from the main course folder: `py check.py 7d`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "it has a valid certificate, so it's the bank" | it proves the name, not who's behind it | read the name (7a) |
| "expired = hacked" | mostly somebody forgot to renew it | report it, and don't continue until it's repaired |
| not seeing the star | `*` is only one word | `*.a.example` fits `x.a.example`, not `a.example` |

## Explain it back
Why can a phishing site have a lock in the address bar?

<details><summary>One good answer</summary>The lock means that the connection is encrypted, and that the name is right. The attacker owns that name, so they get a certificate like anybody else.</details>

## Stop point
✅ Good place to stop, or carry on with [7e: did this file change?](../7e_did_it_change/README.md).

## Optional challenge
Visit `expired.badssl.com` and `wrong.host.badssl.com`. These sites were made for this: they show you each kind of warning safely. (Not with a password, of course.) (Not graded.)

---
← [7c: how strong is a password?](../7c_passwords/README.md) · Next: **[7e: did this file change? →](../7e_did_it_change/README.md)**
