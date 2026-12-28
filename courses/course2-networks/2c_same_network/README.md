# 2c: The same network or not

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2c: the same network or not**

**Time:** 25–40 min · **Before you start:** [2b: IP addresses](../2b_ip_addresses/README.md)

**Ready?** Can you find your own IP address? If not, reread [2b](../2b_ip_addresses/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2b: is `10.7.7.7` private or public?
   <details><summary>Answer</summary>Private: everything that starts with <code>10.</code> is.</details>
2. From 2a: what's the difference between a switch and a router?
   <details><summary>Answer</summary>A switch connects devices inside one network; a router connects networks.</details>
3. From 1c: what makes a path absolute?
   <details><summary>Answer</summary>It starts from the top of the drive, so it means the same place from everywhere.</details>

## Why it matters
Companies split their network into pieces, so that a hacked camera can't reach the salary records. Knowing which devices share a network is the start of that.

## You will be able to
- tell whether two addresses are on the same network
- say what the default gateway is for
- recognise a device that got no address

## New words
- **[subnet](../../course0-computerFoundations/GLOSSARY.md#subnet)**: a network, seen as a group of addresses that belong together.
- **[default gateway](../../course0-computerFoundations/GLOSSARY.md#default-gateway)**: the router that takes everything meant for other networks.
- **[DHCP](../../course0-computerFoundations/GLOSSARY.md#dhcp)**: the service that hands out addresses.

## The idea

**1. The mask says which part of the address is the network.** `ipconfig` shows a **subnet mask** next to the address. Where the mask says 255, the number belongs to the network. Where it says 0, it's the device:

![192.168.1 is the network part, where the mask says 255. The last number, 23, is the device](mask.svg)

In words: with mask 255.255.255.0, the first three numbers (192.168.1) are the network and the last one (23) is the device. Two addresses are on the same network if their network parts are equal.
It's like a street and a house number: 192.168.1.23 and 192.168.1.60 live in the same street, and 192.168.7.12 doesn't.

You'll also see this written as `/24` after an address. It's the same thing, shorter:

| Mask | Short | Network part | Room for |
|---|---|---|---|
| `255.255.255.0` | `/24` | first three numbers | 254 devices |
| `255.255.0.0` | `/16` | first two numbers | about 65 thousand |
| `255.0.0.0` | `/8` | first number | about 16 million |

(Masks in between exist too, like `/26`. The idea is the same. You can learn to calculate with those when you need it.)

**2. The same network: direct. Another network: through the gateway.** That's the whole decision your PC makes for everything it sends:

```mermaid
flowchart TD
    A["data for some address"] --> Q{"on my network?<br>(compare the network part)"}
    Q -->|"yes"| D["send it straight<br>to that device"]
    Q -->|"no"| G["send it to the default gateway:<br>the router finds the way"]
```

In words: the PC compares the network part of the destination with its own. If they're equal, it sends the data straight to the device. If not, it goes to the **default gateway**, the router, which passes it on.

**3. DHCP hands out the addresses.** You never typed in an address for your phone. When it joins the network it asks "may I have an address?", and a **DHCP** server (usually in the router) answers with an address, a mask, the gateway and a DNS server.
If nobody answers, Windows makes up an address that starts with **`169.254.`**. So 169.254 means: *I asked, and nobody answered*. That device can't get onto the internet.

**4. Why split a network?** Devices on different networks only reach each other through a router or firewall, and that's a place where you can say no. So companies keep guests, cameras and office PCs apart. If one is broken into, the damage stays there. This is called **segmentation**.

## Try it

```powershell
ipconfig /all
```

Find **Subnet Mask**, **Default Gateway** and **DHCP Server**. Is the gateway on the same network as your PC? (It has to be: how else would your PC reach it?)

The questions use **[`devices.txt`](devices.txt)**: the devices in one house, all with mask 255.255.255.0.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 2c`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| comparing all four numbers | the last one is the device, with a /24 mask | only compare where the mask says 255 |
| thinking 169.254.x.x is a normal private address | it's what Windows uses when DHCP doesn't answer | disconnect, connect again, and check the router |
| thinking the gateway is "the internet" | it's a device in your own network, and the way out | ping it: that tests your side only |

## Explain it back
Why does a device with the address 169.254.18.3 have no internet?

<details><summary>One good answer</summary>It didn't get an answer from DHCP, so it made up an address. It isn't in the router's network, and it doesn't know a gateway to send things to.</details>

## Stop point
✅ Good place to stop, or carry on with [2d: DNS: from name to address](../2d_dns/README.md).

## Optional challenge
Look at your router's or phone's Wi-Fi settings for a *guest network*. What would you put on it, and why? (Not graded.)

---
← [2b: IP addresses](../2b_ip_addresses/README.md) · Next: **[2d: DNS: from name to address →](../2d_dns/README.md)**
