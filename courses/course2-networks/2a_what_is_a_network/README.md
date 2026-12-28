# 2a: What a network is

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2a: what a network is**

**Time:** 20–30 min · **Before you start:** [course1: the terminal](../../course1-terminal/README.md)

**Ready?** Can you open a terminal, and run a command with an argument? If not, reread [1a](../../course1-terminal/1a_meet_the_terminal/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 0c: what's the difference between local and remote?
   <details><summary>Answer</summary>Local is on this computer. Remote is on another computer, reached over a network.</details>
2. From 1a: in `ping example.com`, which part is the command and which is the argument?
   <details><summary>Answer</summary><code>ping</code> is the command, <code>example.com</code> is its argument.</details>

## Why it matters
Nearly every attack travels over a network, and so does nearly every problem that starts with "it doesn't work". You can only spot what's strange if you know what's normal.

## You will be able to
- say who is the client and who is the server
- explain what a router and a switch do
- tell your local network from the internet

## New words
- **[network](../../course0-computerFoundations/GLOSSARY.md#network)**: computers that can send data to each other.
- **[client and server](../../course0-computerFoundations/GLOSSARY.md#client-and-server)**: the client asks, the server answers.
- **[router](../../course0-computerFoundations/GLOSSARY.md#router)**: the device that connects one network to another, like your home to the internet.

## The idea

**1. One asks, the other answers.** Most of what happens on a network is a short conversation between two programs. The **client** sends a request, and the **server** answers it.
Your browser is a client. So is the app that shows the weather.

```mermaid
sequenceDiagram
    participant C as Client (your browser)
    participant S as Server (the news site)
    C->>S: request: may I have the front page?
    S-->>C: response: here it is
```

In words: the browser asks for the front page, and the server sends it back. The server never starts: it waits until somebody asks.

"Server" is a *role*, not a kind of machine. Any computer can be one: in 2e you'll run a small server on your own PC.
It's like a restaurant: the guest orders, the kitchen answers. (A difference: a server helps thousands of guests at the same time.)

**2. Your home is one network, the internet is many.** The devices in your home form a **local network** (LAN). They can reach each other without the internet.
The **router** connects that network to others. The **internet** is nothing more than a huge number of networks, connected by routers.

```mermaid
flowchart LR
    subgraph H["your local network (LAN)"]
        L["laptop"] --- R
        P["phone"] --- R
        W["switch"] --- R["router"]
        D["desktop PC"] --- W
        T["printer"] --- W
    end
    R --- I(("the internet:<br>networks connected<br>by routers"))
    I --- S["a web server<br>far away"]
```

In words: the laptop and phone (over Wi-Fi) and the desktop PC and printer (with cables, through a switch) are on the same local network. One device, the router, connects them all to the internet, and somewhere far away is the web server.

A **switch** connects devices *inside* one network with cables. A **router** connects *networks*. The box from your internet provider is usually a router, a switch and a Wi-Fi antenna in one case.

**3. Wi-Fi isn't the internet.** Wi-Fi is only the first few meters, from your laptop to the router. If the Wi-Fi symbol looks fine and no website opens, the problem may be *behind* the router.

## Try it

Ask another computer if it's there. `ping` sends a small message and waits for the answer:

```powershell
ping example.com
```

You'll probably see four lines with a time in **ms** (thousandths of a second): how long the message took, there and back. If it says `Request timed out`, no answer came.
(Some servers never answer a ping on purpose, so no answer doesn't always mean "down".)

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2a`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| `Ping request could not find host` | the name is mistyped, or you're offline | check the spelling, then try a website in your browser |
| thinking "the Wi-Fi is on, so the internet works" | they're two different links | test a website *and* something on your own network |

## Explain it back
Explain to a friend why printing at home can still work when the internet is down.

<details><summary>One good answer</summary>The laptop and the printer are both on the local network, so they reach each other through the router or switch. The internet, on the other side of the router, isn't needed.</details>

## Stop point
✅ Good place to stop, or carry on with [2b: IP addresses](../2b_ip_addresses/README.md).

## Optional challenge
Which devices in your home are on your network? Count them, and don't forget the TV, a doorbell or a game console. (Not graded.)

---
← [course2](../README.md) · Next: **[2b: IP addresses →](../2b_ip_addresses/README.md)**
