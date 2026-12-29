# 2l: Wi-Fi at home and at work

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2l: Wi-Fi at home and at work**

**Time:** 25–40 min · **Before you start:** [2h: firewalls](../2h_firewalls/README.md)

**Ready?** Can you say what HTTPS protects, and what it doesn't? If not, reread [2g](../2g_https/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2h: which connections does a home router normally block?
   <details><summary>Answer</summary>Everything inbound that nobody inside asked for. What you start yourself may go out, and its answer may come back in.</details>
2. From 2c: what is the default gateway in a home network?
   <details><summary>Answer</summary>The router: everything that's meant for another network goes there first.</details>
3. From 0e: what can an administrator do that a standard user can't?
   <details><summary>Answer</summary>Change things that affect everybody, like installing programs for all users or turning security off.</details>

## Why it matters
A cable stays inside the building. Wi-Fi doesn't: somebody in a parked car can try to join your network, or listen to it. A few settings on the router decide how that ends.

## You will be able to
- choose the right security setting for a Wi-Fi network
- check a router's settings, and say what to repair first
- decide what to do on somebody else's Wi-Fi

## New words
- **[network name (SSID)](../../course0-computerFoundations/GLOSSARY.md#network-name-ssid)**: the name you see in the list of Wi-Fi networks.
- **[WPA2 and WPA3](../../course0-computerFoundations/GLOSSARY.md#wpa2-and-wpa3)**: the two good ways to protect a Wi-Fi network. WPA3 is the newer one.
- **[guest network](../../course0-computerFoundations/GLOSSARY.md#guest-network)**: a second Wi-Fi for visitors, kept apart from your own devices.
- **[evil twin](../../course0-computerFoundations/GLOSSARY.md#evil-twin)**: a false Wi-Fi network with the name of a real one.

## The idea

**1. Wi-Fi is the first few meters, by radio.** In [2a](../2a_what_is_a_network/README.md) you saw that Wi-Fi isn't the internet: it's the piece between your device and the router.
A box with a Wi-Fi antenna is called an **access point**. At home it's usually built into the router. Its network has a name, the **SSID**, and that's what you see in the list on your phone.

Radio goes through walls, so everybody nearby can receive it. That's why Wi-Fi has its own encryption. It isn't the encryption of 2g:

![A laptop, a router, the internet and a web server in a row. The Wi-Fi's encryption covers the piece from the laptop to the router. HTTPS covers everything from the laptop to the web server.](two-protections.svg)

In words: the Wi-Fi's encryption protects the piece from your laptop to the router, and stops there. HTTPS protects the whole way to the website. You want both: the first keeps strangers out of your network, the second keeps your data secret everywhere.

**2. The security setting, and the password.** Every Wi-Fi network has one of these:

| Setting | What it means |
|---|---|
| **open** (no password) | nothing is encrypted by the Wi-Fi, and anybody can join |
| **WEP**, or just **WPA** | old and broken. Don't use it |
| **WPA2** | good, *if* the password is long |
| **WPA3** | the best choice, if your devices can do it |

Many routers also offer "WPA2/WPA3" together, for homes with some older devices. That's fine too.

Why a long password? With WPA2, somebody can record the moment when a device joins, go home, and let a computer guess the password millions of times. A short one falls quickly. Four or five random words don't. WPA3 stops this guessing at home.

At home, everybody shares one password. So does a small office, and when a colleague leaves, that password has to change on every device. Larger companies avoid that: there, everybody joins the Wi-Fi with their *own* account, and only the leaver's account is closed.

**3. The router is a computer too.** It has settings, an administrator and updates. Check these three:

* **Its own admin password.** That's another password than the one of the Wi-Fi: it opens the settings page. Many routers start with something like `admin` / `admin`, and lists of those are on the internet. Whoever gets in is the administrator (0e) of your network, and can choose your DNS server (2d), for example.
* **Updates.** An old router has known holes, and it's the one device that's always on. Switch on automatic updates if it has them.
* **A guest network.** Visitors, the TV and cheap smart devices go on a second Wi-Fi. They reach the internet, and normally not your own PCs. This is 2c's segmentation, in your living room.

**4. Somebody else's Wi-Fi.** A café or station often has an **open** network. And a name proves nothing: anybody can give their own access point the name of the café's network. That's an **evil twin**.
One thing is harder to copy: the lock. If the café's network needs a password, and you see one with the same name that doesn't, it isn't the real one.

```mermaid
flowchart LR
    P["your phone:<br>it knows CafeLuna"] -->|"the real one"| R["CafeLuna<br>the café's router"] --> I(("the internet"))
    P -.->|"same name,<br>stronger signal"| E["CafeLuna<br>an attacker's laptop"] -.-> I
```

In words: two networks have the same name. If your phone joins the attacker's one, everything still seems to work, but all of it passes through the attacker's laptop.

What the attacker gets then depends on you. HTTPS keeps working: they see *which* sites you visit, not what you type there. So they need you to help, with a false login page, or with a certificate that doesn't fit. Four habits are enough:

* On somebody else's network, **a certificate warning means stop** (2g). Never click it away.
* A Wi-Fi page may ask you to accept rules. It never needs the password of your email.
* For something important, use your phone's own connection instead.
* Afterwards, let your device **forget** the network. Otherwise it joins by itself, next time it hears that name.

## More examples

Four more homes and offices, for who wants to compare. All made up.

**1. The old printer.** Everything in Kim's house can do WPA3, except one printer from 2012, which only knows WPA2. Kim chooses "WPA2/WPA3": the new devices use the new one, and the printer still works.
And if the printer only knew WEP? Then you don't pull the whole house down to WEP for it. Connect it with a cable, or replace it.

**2. An open Wi-Fi, and two websites.** You're at a station, on a network without a password. Who can read along?

| You open | Somebody on the bench next to you | Why |
|---|---|---|
| `http://timetable.example` | everything | nothing is encrypted anywhere |
| `https://mail.example` | only that you visit mail.example | HTTPS covers the whole way |

The Wi-Fi is equally bad in both rows. The difference comes from the website.

**3. Who goes where?** You sort the devices of a home over two networks:

| Device | Network | Why |
|---|---|---|
| your laptop, and a disk with the family photos | your own | they need each other |
| the tablet of a visitor | guest | it only needs the internet |
| a cheap smart lamp | guest | it's rarely updated, and shouldn't be next to the photos |

It has a price: from your laptop, you may not reach the lamp directly anymore. That's a choice between ease and safety, so tell the people who use the lamp.

**4. Now you.** Your phone shows that it's connected to `HotelSunrise`. You slept there last summer. But you're on a train, 200 kilometers away. What's going on, and what do you do?

<details><summary>Answer</summary>

Your phone still knows the name, and joins any network that uses it. Somebody near you is sending out that name. It may be an evil twin, or a traveler's own router with the same name. You can't tell. So disconnect, let the phone **forget** `HotelSunrise`, and use its own connection.

</details>

## Try it

See how your own Wi-Fi is protected. On Windows: **Settings → Network & internet → Wi-Fi**, then the properties of the network you're on. Look for **Security type**. It should say WPA2 or WPA3. (In Windows 10 the menu looks a little different, and the same line is there. On a cable today? Then look on your phone.)

Is it your own router, or did its owner say you may look? Then open its settings page too: type the address of your default gateway (2c) in your browser, or use the router's app. Find the three things from part 3. Look first, and only change something when you know how to get back in.

## Your turn

Read **[`router.txt`](router.txt)**, the settings of a small office, and **[`networks.txt`](networks.txt)**, what a phone sees at a café.
Then open [`answers.txt`](answers.txt), answer every question, save, and check: `py check.py 2l`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I hid the network's name, so it's safe" | your own devices still say the name out loud when they look for it | use WPA2 or WPA3 with a long password |
| "the café has a password, so it's private" | every guest has that same password | count on HTTPS, not on the Wi-Fi |
| the router's password is changed, and it was the Wi-Fi password | the settings page still has its first password | there are two: change both |

If you've been at this for more than 80 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
Your Wi-Fi uses WPA3. Why do you still want websites to use HTTPS?

<details><summary>One good answer</summary>The Wi-Fi's encryption ends at the router. From there my data goes through many other networks, and only HTTPS protects it there.</details>

## Stop point
✅ Good place to stop, or carry on with [2m: cutting a network into pieces](../2m_subnets/README.md).

## Optional challenge
Which devices in your home belong on a guest network? Make two lists, and talk about them with the owner of the router. (Not graded.)

---
← [2h: firewalls](../2h_firewalls/README.md) · Next: **[2m: cutting a network into pieces →](../2m_subnets/README.md)**
