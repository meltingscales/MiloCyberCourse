# 2m: Cutting a network into pieces

[README](../../../README.md) › [Courses](../../README.md) › [course2](../README.md) › **2m: cutting a network into pieces**

**Time:** 30–45 min · **Before you start:** [2l: Wi-Fi at home and at work](../2l_wifi/README.md), and [2c: the same network or not](../2c_same_network/README.md)

**Ready?** Can you say which part of `192.168.1.23` is the network, with the mask 255.255.255.0? If not, reread [2c](../2c_same_network/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 2l: why do you put visitors on a guest network?
   <details><summary>Answer</summary>They reach the internet, but not your own devices. If a visitor's laptop is infected, yours are harder to reach.</details>
2. From 2c: when does a PC send its data to the default gateway?
   <details><summary>Answer</summary>When the other address isn't on its own network. On the same network, it sends the data straight to the device.</details>
3. From 0e: what is least privilege?
   <details><summary>Answer</summary>Give every person and every program only the access it needs, and no more.</details>

## Why it matters
In a hotel, the guests' phones, the cameras and the computer with the bookings shouldn't be able to reach each other. In firewall rules and logs you'll see how that's done: networks like `10.4.4.64/26`. After this lesson you can read them.

## You will be able to
- say how many devices fit in a /25 and a /26
- find which piece of a network an address is in
- say what cutting a network does for security, and what it doesn't

## New words
- **[slash notation (CIDR)](../../course0-computerFoundations/GLOSSARY.md#slash-notation-cidr)**: the short way to write a mask, like `/24`.
- **[broadcast address](../../course0-computerFoundations/GLOSSARY.md#broadcast-address)**: the last address of a network. What's sent there goes to everybody in it.

## The idea

**1. One more after the slash is half the size.** In 2c, a `/24` was all the addresses with the same first three numbers. The last number goes from 0 to 255, so that's **256 addresses**.

Now cut that in half, and in half again:

| Short | Addresses in one piece | Pieces you get from a /24 | Mask |
|---|---|---|---|
| `/24` | 256 | 1 | 255.255.255.0 |
| `/25` | 128 | 2 | 255.255.255.128 |
| `/26` | 64 | 4 | 255.255.255.192 |

So a *bigger* number after the slash is a *smaller* network. This feels backwards at first.
(Why? The computer stores an address as 32 tiny yes-or-no pieces. The number after the slash says how many of those belong to the network. Each one that the network takes, the devices lose, and that halves the room for them. You don't need more than that here.)

**2. Which piece is an address in?** The pieces always start at 0, and each one starts where the last one stopped. So you only need the starting numbers:

* `/25`: pieces start at **0** and **128**
* `/26`: pieces start at **0**, **64**, **128** and **192**

![Three bars with the numbers 0 to 255. As a /24 it's one piece. As a /25 it's two pieces, 0 to 127 and 128 to 255. As a /26 it's four pieces. The address 192.168.1.150 falls in 128 to 255, and in 128 to 191.](halves.svg)

In words: take the address `192.168.1.150`, and look only at its last number, 150. In a /25 it's in the second half, 128 to 255. In a /26 it's in the third piece, 128 to 191.

The rule: **find the biggest starting number that isn't bigger than yours.** For 150 in a /26: 128 fits, and 192 is too big. So the piece starts at 128, and it's written `192.168.1.128/26`.

Two addresses are on the same network when they're in the same piece. With /26, `192.168.1.150` and `192.168.1.180` are, and `192.168.1.150` and `192.168.1.200` aren't. They look like neighbors, and still they need the router to talk (2c).

**3. Two addresses in each piece aren't for devices.** The *first* one is the name of the network itself: that's why we write `192.168.1.128/26`. The *last* one is the **broadcast address**: a message to it goes to every device in the piece, like calling out in a room.

So a piece has room for **two devices less** than it has addresses. In 2c, that's why a /24 had room for 254. The router takes one of the places too, because it has to be in every piece.

**4. Why would anybody do this?** It's 0e's least privilege, for devices: a camera only needs to reach the recorder, so it doesn't belong next to the bookings.

```mermaid
flowchart TD
    G["guests<br>192.168.1.0/26"] --> F{"router with<br>a firewall"}
    C["cameras<br>192.168.1.64/26"] --> F
    O["office<br>192.168.1.128/26"] --> F
    F -->|"allowed"| I(("the internet"))
    F -->|"from office to cameras:<br>allowed"| C
    F -.->|"from guests to office:<br>BLOCKED"| O
```

In words: the three pieces only meet at the router. There, firewall rules (2h) decide. The office may look at the cameras, everybody may use the internet, and a guest can't reach the office.

The cut makes a door, and the *rules* keep it closed. A router without rules passes everything on, and then the cut hardly helps. Inside one piece there's no door at all: devices there reach each other directly.

## More examples

Keep your list of starting numbers at hand: 0, 64, 128, 192 for a /26, and 0, 128 for a /25. Skip this if the picture was enough.

**1. Step by step.** In which /26 is `10.8.3.77`?

```text
the last number                 77
0 fits, 64 fits, 128 is too big
so the piece starts at          64    ->  10.8.3.64/26
the next piece starts at        128
so this one ends at             127   ->  broadcast address 10.8.3.127
places for devices              65 to 126
```

You never have to calculate the end: it's one less than the next start.

**2. Neighbors that aren't.** `10.8.3.127` and `10.8.3.128` differ by one. In a /24 they're on the same network. In a /25 and in a /26, the border runs exactly between them: 127 is the *last* number of one piece, and 128 is the *first* of the next.
Neither of the two may be given to a device then. One is a broadcast address, and the other is the name of a network.

**3. It nearly fits.** An office wants 62 devices in one piece. A /26 has 64 addresses, minus two, so 62. Perfect? No: the router needs a place as well, so that makes 63. Take a /25. And next year there will be more devices anyway.

**4. Now you.** A firewall rule says: from `192.168.30.128/25`, port 22, allow. Which of these two PCs may use port 22 because of this rule: `192.168.30.140` or `192.168.30.90`?

<details><summary>Answer</summary>

`192.168.30.140`. This /25 starts at 128 and goes to 255, so 140 is in it. 90 is in the other half, 0 to 127, and the rule doesn't fit. Without the `/25` you couldn't have known where the group ends.

</details>

## Try it

Do it with paper. Cut a long strip, and write 0 on the left end and 255 on the right end. That's your /24.

1. Fold it in the middle and open it again. Write 128 at the fold. You now have two /25 pieces.
2. Fold both halves in the middle too. Write 64 and 192 at the new folds. Now you have four /26 pieces.
3. Put a dot where 150 is, and one at 40 and one at 200. In which /26 piece is each of them?

You should find: 150 is in the piece that starts at 128, 40 in the one that starts at 0, and 200 in the one that starts at 192.

## Your turn

A hotel cut its network into four pieces: read **[`hotel.txt`](hotel.txt)**, with your strip next to you.
Then open [`answers.txt`](answers.txt), answer every question, save, and check: `py check.py 2m`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "a /26 is bigger than a /24" | the number after the slash counts the network's part | bigger number, smaller network |
| "the first three numbers are equal, so it's the same network" | that's only true with /24 | with /25 and /26, also look at which piece the last number is in |
| the second piece of a /26 starts at 65 | it was counted from 1 | the first piece is 0 to 63, so the next starts at 64 |

If you've been at this for more than 90 minutes, stop and ask your mentor; that's information, not failure.

## Explain it back
How do you find out whether `192.168.1.100` and `192.168.1.130` are on the same network?

<details><summary>One good answer</summary>It depends on the mask. With /24 they are. With /26 the pieces start at 0, 64, 128 and 192: 100 is in the piece that starts at 64, and 130 in the one that starts at 128, so they aren't.</details>

## Stop point
✅ Good place to stop, or carry on with [2i: what happens when you open a website](../2i_open_a_website/README.md).

## Optional challenge
Fold your strip twice more. How many pieces do you have now, how many devices fit in each, and what comes after the slash? (Not graded. The answer: 16 pieces, 14 devices, /28.)

---
← [2l: Wi-Fi at home and at work](../2l_wifi/README.md) · Next: **[2i: what happens when you open a website →](../2i_open_a_website/README.md)**
