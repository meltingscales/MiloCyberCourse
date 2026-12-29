# E20: TLS: everything together

[README](../../../README.md) › [Courses](../../README.md) › [trackE](../README.md) › **E20: TLS: everything together**

**Time:** 50–80 min · **Before you start:** [E19: change a message without the key](../E19_flipping_bits/README.md), and [2g](../../course2-networks/2g_https/README.md) for the idea of HTTPS

**Ready?** Can you name the three things that a browser checks on a certificate? If not, reread part 2 of [2g](../../course2-networks/2g_https/README.md).

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From E19: why isn't it enough to encrypt a message?
   <details><summary>Answer</summary>Somebody can still change it. It also needs a seal, like an HMAC.</details>
2. From E4: what does a key exchange not tell you?
   <details><summary>Answer</summary>Who is at the other end. Somebody in the middle could make one secret with you, and another one with the website.</details>
3. From 2g: who signs a certificate, and why does that help?
   <details><summary>Answer</summary>A certificate authority that the browser trusts. It vouches that this key belongs to this name.</details>

## Why it matters
Every time you see `https://`, all the pieces of this track work together in a few milliseconds. In this lesson you look at a real connection from the inside: what somebody on the way sees, and why Python refuses four of five websites.

## You will be able to
- say what each piece of this track does in TLS
- open a TLS connection in Python, and read what was agreed
- name the reason why a certificate is refused

## New words
- **[TLS](../../course0-computerFoundations/GLOSSARY.md#tls)**: the rules for a safe connection. HTTPS is HTTP inside TLS.
- **[handshake](../../course0-computerFoundations/GLOSSARY.md#handshake)**: the first messages of a connection, in which both sides agree on keys, and the website proves who it is.

## The idea

**1. The handshake.** Before the first page is sent, the browser and the website have a short talk:

```mermaid
sequenceDiagram
    participant B as Browser
    participant W as Website
    B->>W: Hello. I want shop.example. My half of the key exchange
    W->>B: Hello. My half of the key exchange
    Note over B,W: both calculate the same secret key (E4)
    W->>B: my certificate, and a signature with my private key (E5)
    Note over B: check the certificate and the signature
    B->>W: finished. GET /
    W->>B: the page
```

In words:

1. Both sides send their half of a key exchange. Now they share a secret key that was never sent (E4). From here on, everything is encrypted.
2. The website shows its **certificate**: "this public key belongs to shop.example", signed by an authority. It also signs this conversation with its *private* key. Only the real owner can do that (E5).
3. The browser checks both. Then the real data flows, encrypted *and* sealed (E19).

**2. The check of the certificate.** You know the three questions from 2g. With one "no", Python raises an `ssl.SSLCertVerificationError`. This error has a number, `error.verify_code`:

| Number | The text in the exercise | It means |
|---|---|---|
| 10 | expired | its time is over |
| 18 | self-signed | nobody vouches for it, except itself |
| 20 | unknown issuer | somebody signed it, but nobody that we trust |
| 62 | wrong name | it's a good certificate, for another website |

**3. Who does what.**

| Piece | Its job in TLS | You know it from |
|---|---|---|
| key exchange | a new secret key for every connection | E4 |
| certificate and signature | is this really shop.example? | E5, 2g |
| AES (or a similar cipher) | nobody can read it | E8, E16 |
| the seal, for example in AES-GCM | nobody can change it | E19 |

What can somebody on the way still see? That you talk to this address, how much, and when. And usually also the *name* of the website, because your browser says it in its very first message, before there's a key. They can't see which page you open, or your password.

**4. In Python: a context, and two times `with`.** A **socket** is one end of a connection, like a telephone. First you connect the line, and then you wrap TLS around it:

```python
context = ssl.create_default_context(cafile=TRUSTED)
with socket.create_connection(("127.0.0.1", port), timeout=10) as line:
    with context.wrap_socket(line, server_hostname=name) as secure:
        secure.sendall(b"GET /\n")
        print(secure.recv(1000))
```

The *context* holds the rules: which authorities do we trust? (Without `cafile`, it takes those of your computer.) `wrap_socket` does the whole handshake, and `server_hostname` is the name that the certificate has to have. If something is wrong, the error comes from this line, before you've sent anything. `with` closes the connection at the end, as it does for files ([5r](../../course5-pythonFromZero/5r_files/README.md)).

On the internet you'll find the advice to switch the check off when it gives an error. Then the line is still encrypted, but you don't know *with whom*: it could be somebody in the middle, who reads everything and passes it on. Find the reason, and repair that.

## Demo
**Where:** this lesson's folder (`E20_tls`). **Goal:** be the one who listens. The demo starts two small websites inside the program, on your own computer, and somebody on the way who copies everything. You don't need the internet. Run `py demo.py`. **You should see** something like:

```text
answer: Hello from plain.example
somebody on the way saw the password: True
answer: Hello from shop.example
version: TLSv1.3
cipher: TLS_AES_256_GCM_SHA384
somebody on the way saw the password: False
somebody on the way saw the name of the website: True
the certificate is for: shop.example
valid until: Jan  1 00:00:00 2126 GMT
```

The first visit has no TLS, and the password is there for everybody to read. In the second one it's gone, but the name is still visible. The line with `cipher` shows two old friends: AES with a key of 256 bits, in the mode GCM. (On another computer it can be another cipher.)

**About the certificates.** They're in the folder `certs`, together with their *private* key, for everybody on the internet to see. That's fine for five websites that only exist inside this program, and it's exactly what you must never do with a real one ([6j](../../course6-git/6j_secrets/README.md)). They're valid until 2126, so that the lesson keeps working. Real ones last less than a year. Don't add `practice-ca.pem` to the certificates that your computer trusts.

## More examples

Four cases from a help desk. They're optional, and there's nothing to run.

**1. Which names does a certificate cover?** Companies often buy one for `*.shop.example`. The star stands for exactly one piece of the name:

| You visit | Does it fit? |
|---|---|
| `www.shop.example` | yes |
| `mail.shop.example` | yes |
| `shop.example` | no: there's nothing in place of the star |
| `news.mail.shop.example` | no: that's two pieces |

"It works with www, and without www I get a warning" is a typical call. The website needs a certificate with both names in it.

**2. Suddenly, all websites are broken.** A colleague says: "Every page tells me that the certificate isn't valid. Mail, news, even the search engine." Can they all be broken on the same morning? No. Look for what they have in common: this one computer. Check its **clock**. If the computer thinks it's 2019, no certificate is valid yet. If the date is right, the next suspect is a program in the middle, such as a virus scanner that shows its own certificates.

**3. One line of the listener.** This one is made up. Somebody in the Wi-Fi of a café writes down:

```
10:02:11  192.0.2.15 -> 203.0.113.7:443   name=clinic.example   sent 2 KB, received 640 KB
```

| They know | They don't know |
|---|---|
| this computer visited `clinic.example`, at 10:02 | who sits in front of it |
| it got much more than it sent, so probably pages or a file | which page or file |
| port 443, so it's TLS | what was typed into a form |

Is that harmless? Not always. For some websites, the name alone tells a lot.

**4. Now you.** A mail says: "Your parcel is waiting", with a link to `https://parcel-service-pay.example`. The browser shows no warning: the certificate is valid today, the name fits, and a known authority signed it. The website wants the number of a credit card. All three checks say yes. Is it safe?

<details><summary>Answer</summary>

No. TLS says: you're really talking to <code>parcel-service-pay.example</code>, and nobody listens. It doesn't say who that is, or if they're honest. Anybody can register a name and get a certificate for it, also a thief. So check the name itself: is it the parcel service that you know? Open its website by typing the address yourself (3h).

</details>

## Your turn
[`practice_tls.py`](practice_tls.py) starts five websites. One is fine, and four have a problem. Fill in the two functions in [`exercise.py`](exercise.py):

1. `reason(error)`: from the number to the text, with the dictionary `REASONS`.
2. `visit(name, port, trusted)`: visit one website, and give back what happened.

`py exercise.py` then visits all five and prints a small report. Before you run it, look at the names, and guess: which one is it? Then check from the main course folder: `py check.py E20`.

## Common mistakes
| You see | It means | Fix |
|---|---|---|
| `ssl.SSLCertVerificationError` stops the program | the handshake isn't inside `try` | the line with `wrap_socket` raises it, so it has to be under `try` |
| every website is "unknown issuer" | Python doesn't know the practice authority | `ssl.create_default_context(cafile=trusted)` |
| every website is "trusted" | the check is switched off somewhere | don't change `check_hostname` or `verify_mode` |
| the answer looks like `b'Hello ...'` | it's still bytes | `.decode("utf-8")` |
| `ValueError: check_hostname requires server_hostname` | you didn't say which name you expect | `server_hostname=name` |
| `TimeoutError` | nothing was sent, so the website waits | first `sendall`, then `recv` |

If you've been at this for more than 160 minutes, stop and ask your mentor; that's information, not failure. For everything else: [When you're stuck](../../../guide/WHEN-YOU-ARE-STUCK.md).

## Quick quiz
Answer the questions in [`quiz.txt`](quiz.txt) without looking back. (The last one needs your own program.) Save, then check from the main course folder: `py check.py E20`.

## Explain it back
Answer out loud, as if somebody asked you. Then compare.

What does each of the two do: the key exchange, and the certificate? Why do you need both?

<details><summary>One good answer</summary>The key exchange gives both sides a secret key, although everybody can listen. But it doesn't say who is at the other end. The certificate does: it ties a name to a public key, and the website proves that it has the private key. Without the first, everybody can read it. Without the second, I may be talking to an attacker in the middle, perfectly encrypted.</details>

## Stop point
✅ That was the last new lesson of this track. Take a break of a day or more, and then do [the assessment](../E21_assessment/README.md).

## Optional challenge
Look at a real connection. With the internet on, change the demo so that it connects to `("example.com", 443)`, with `server_hostname="example.com"` and `ssl.create_default_context()` without a file. Print the version, the cipher and the date. (Not graded.)

---
← [E19: change a message without the key](../E19_flipping_bits/README.md) · Next: **[E21: the assessment of the Python part →](../E21_assessment/README.md)**
