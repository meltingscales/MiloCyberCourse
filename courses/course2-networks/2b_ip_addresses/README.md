# 2b: IP addresses

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2b: IP addresses**

**Time:** 25–40 min · **Before you start:** [2a: what a network is](../2a_what_is_a_network/README.md)

**Ready?** Can you say what a router connects? If not, reread [2a](../2a_what_is_a_network/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2a: what does a router do?
   <details><summary>Answer</summary>It connects one network to another, like your home network to the internet.</details>
2. From 1a: how do you stop a command that keeps running?
   <details><summary>Answer</summary><strong>Ctrl+C</strong></details>
3. From 0d: what is a PID, and why is it useful?
   <details><summary>Answer</summary>A number that belongs to exactly one running process. An IP address does something similar for devices on a network.</details>

## Why it matters
Every log, alert and firewall rule is full of IP addresses. The first question is always the same: is this one of ours, or somebody from outside?

## You will be able to
- find your own IP address and your router's
- tell a private address from a public one
- say what 127.0.0.1 is

## New words
- **[IP address](../../course0-computerFoundations/GLOSSARY.md#ip-address)**: the number that data is sent to on a network, like 192.168.1.23.
- **[private address](../../course0-computerFoundations/GLOSSARY.md#private-address)**: an address that only works inside a local network.
- **[localhost](../../course0-computerFoundations/GLOSSARY.md#localhost)**: this computer itself: 127.0.0.1.

## The idea

**1. Every device on a network has an address.** An **IPv4 address** is four numbers with dots between them, each from 0 to 255: `192.168.1.23`. Like the address on a letter, it says where data has to go.
(There's a newer, longer kind, **IPv6**, like `2001:db8::23`. You'll see both. This course uses IPv4, because it's easier to read.)

**2. Private and public.** Some addresses are only for use *inside* local networks. Millions of homes use the same ones, and that's fine, because they never leave the house:

| Private range | Looks like |
|---|---|
| `10.0.0.0` to `10.255.255.255` | starts with `10.` |
| `172.16.0.0` to `172.31.255.255` | starts with `172.16.` up to `172.31.` |
| `192.168.0.0` to `192.168.255.255` | starts with `192.168.` |

Nearly every other address is **public**: it belongs to one place on the whole internet. Your router has a public address on the outside, and uses it for everybody inside:

```mermaid
flowchart LR
    subgraph H["home: private addresses"]
        L["laptop<br>192.168.1.23"] --> R["router<br>inside: 192.168.1.1<br>outside: 203.0.113.45"]
        P["phone<br>192.168.1.40"] --> R
    end
    R -->|"everything seems to<br>come from 203.0.113.45"| W["website"]
```

In words: the laptop and phone have private addresses. The router sends their requests on with its own public address, so the website sees 203.0.113.45 for both. The answers come back to the router, which remembers who asked.
This is called **NAT**. It works like an office with one phone number and a receptionist who puts calls through.

**3. `127.0.0.1` is always "this computer".** Its name is **localhost**. Data sent there never leaves your PC. You'll use it in 2e to talk to a server of your own.

## More examples

Some more addresses to practice on. Skip them if you can sort private from public in your sleep.

**1. Sort a list.** These four are in a log:

| Address | Look at | So it's |
|---|---|---|
| `10.44.0.9` | starts with `10.` | private |
| `172.18.3.3` | second number: 16 to 31? Yes | private |
| `192.0.2.17` | starts with `192.`, but not with `192.168.` | public |
| `203.0.113.200` | in none of the three ranges | public |

The third one is the trap: 192 alone isn't enough.

**2. The same number in two houses.** Kim's printer has the address `192.168.0.15`. Kim sends it to Sam: "just print on mine!" Sam types it in, and reaches Sam's *own* TV, or nothing at all. Private addresses are like "room 15": useful inside the hotel, useless in a letter to another city.

**3. One address, thirty people.** A webshop sees a hundred false orders from `203.0.113.88` and blocks that address. The next morning, a whole office of thirty people can't open the shop. They all share the router's public address (NAT), so the shop blocked thirty people because of one.
That's why "block this address" always comes with the question: who else is behind it?

**4. Now you.** A colleague is proud of a first web page, and writes: "Have a look! It's running on my laptop. Just open `127.0.0.1` in your browser." You see nothing. Why?

<details><summary>Answer</summary>

`127.0.0.1` means "this computer" for whoever uses it. On your PC it's *your* PC, and the page isn't there. To reach the laptop, you'd need the laptop's own address on the network.

</details>

## Try it

```powershell
ipconfig
```

Look for **IPv4 Address** (your PC) and **Default Gateway** (your router). Are they private?
(If there are several blocks, take the one that has a Default Gateway.)

Then open **[`ipconfig.txt`](ipconfig.txt)**: the output of `ipconfig /all` on another PC, with a few more lines. The questions are about that one, so everybody has the same answers.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2b`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Media disconnected` | that block is for a connection you're not using | scroll to the one with an IPv4 address |
| calling 172.40.x.x private | only 172.16 to 172.31 is | look at the second number |
| thinking a private address is secret | it only means "works inside this network" | private is about reach, not about secrecy |

## Explain it back
A colleague found `192.168.1.77` in a log and wants to know which country it's in. What do you say?

<details><summary>One good answer</summary>It's a private address, so it's a device on our own local network. It has no country: thousands of networks use the same address.</details>

## Stop point
✅ Good place to stop, or carry on with [2c: the same network or not](../2c_same_network/README.md).

## Optional challenge
Your router's public address: search the web for "what is my ip", and compare it with `ipconfig`. Don't post it anywhere. (Not graded.)

---
← [2a: what a network is](../2a_what_is_a_network/README.md) · Next: **[2c: the same network or not →](../2c_same_network/README.md)**
