# 3e: Who are you, and what may you do?

[README](../../../README.md) › [Courses](../../README.md) › [course3](../README.md) › **3e: who are you, and what may you do?**

**Time:** 25–35 min · **Before you start:** [3d: least privilege and layers](../3d_layers/README.md)

**Ready?** Can you say what least privilege means? If not, reread [0e](../../course0-computerFoundations/0e_users_and_admin/README.md) first.

## Remember?
Answer in your head first, then open the answer. Bringing an old idea back is what makes it stick.

1. From 3d: what is an access review?
   <details><summary>Answer</summary>Going through all accounts, and asking whether each one still needs what it can do.</details>
2. From 2f: what does a status code that starts with 4 mean?
   <details><summary>Answer</summary>Something is wrong with the request: the page doesn't exist, or you're not allowed to see it.</details>
3. From 3a: which part of CIA is broken when a stranger reads your order?
   <details><summary>Answer</summary>Confidentiality.</details>

## Why it matters
These two words look alike and are mixed up all the time, also by professionals. Many real data leaks come from a website that checked the first one and forgot the second.

## You will be able to
- tell authentication from authorization
- read a table of roles and rights
- spot a missing authorization check

## New words
- **[authentication](../../course0-computerFoundations/GLOSSARY.md#authentication)**: proving who you are.
- **[authorization](../../course0-computerFoundations/GLOSSARY.md#authorization)**: what you may do.

## The idea

**1. Two questions, always in this order:**

* **Authentication: who are you?** You prove it with a password, a fingerprint or a badge.
* **Authorization: what may you do?** The system looks up what *you* are allowed to do.

In a hotel, the front desk checks your passport (authentication). Then your key card opens your own room and the gym, but not the other rooms (authorization).

```mermaid
flowchart LR
    R["Kim asks for<br>salaries.xlsx"] --> A{"<b>Authentication</b><br>Is this really Kim?"}
    A -->|"no"| A1["log in first<br>(HTTP 401)"]
    A -->|"yes"| Z{"<b>Authorization</b><br>May Kim read this?"}
    Z -->|"no"| Z1["not allowed<br>(HTTP 403)"]
    Z -->|"yes"| F["here is the file"]
```

In words: first the system makes sure that it's really Kim. Only then does it check whether Kim may read this file. Either check can say no.

**2. You've seen the difference in 2f.** Two status codes belong to these two questions. **401** means "I don't know who you are: log in". **403** means "I know who you are, and the answer is no". (401 is officially called "Unauthorized", which is confusing: it's about authentication.)

**3. Roles save work.** Giving 200 people their rights one by one goes wrong. So companies make **roles** (Sales, Finance, Admin), give the rights to the role, and give people a role. When somebody changes jobs, they get the new role *and lose the old one*. Forgetting the second half is how people collect rights.

**4. The forgotten check.** You're logged in at a webshop, and you look at your order: `/order/1001`. You change the number to 1002, and you see a stranger's address. The website knew who you were. It never asked whether order 1002 was *yours*.
This is one of the most common mistakes on the web. You'll look for it, on practice sites, in the web security track.

## More examples

A few more doors to test the two words on. Optional.

**1. The lock that doesn't know you.** The bicycle shed at work opens with a key. There are nine keys. Did the lock check who you are? No: it opens for whoever holds a key. So there *is* a kind of authorization ("holders of a key may enter"), without authentication.
That's why companies change keys for personal badges. When a bicycle disappears, a key tells you nothing. A badge has a name.

**2. Two roles at once.** In a clinic (made up):

```text
role         appointments      patient files
----------   ---------------   ---------------
Reception    read and change   nothing
Nurse        read              read and change
```

Eva works at the reception, and two days a week as a nurse, so she has both roles. What may she do? Rights add up: appointments *read and change* (from Reception), and files *read and change* (from Nurse). To know what somebody may do, look at **all** their roles. When Eva stops nursing, only that role goes away.

**3. Which question failed?** Two calls to the helpdesk:

| The person sees | Which one? | You do |
|---|---|---|
| "wrong user name or password" | authentication | help them log in, after checking who's calling |
| "you don't have permission to open Budget" | authorization | ask the owner of the folder. A new password won't help |

**4. Now you.** On a school's website, teachers see a button "Change grade". Parents log in too, and don't see the button. One parent types the address of that page by hand, and can change a grade. What was forgotten?

<details><summary>Answer</summary>

Authorization. The site knew that this was a parent, and it never checked whether a parent *may* do this. It only hid the button, and hidden isn't protected (2f). The check has to happen on the server, for each request.

</details>

## Try it

Look at both on your own PC. In File Explorer, right-click a file in your Documents folder, choose **Properties**, then the tab **Security**. You see who may read or change that file: that's authorization. Logging in to Windows this morning was the authentication.

Only look, and don't change anything there.

The questions use **[`roles.txt`](roles.txt)**.

## Your turn

Open [`answers.txt`](answers.txt), answer every question, save, then check: `py check.py 3e`.

## Common mistakes
| You see or think | It means | Fix |
|---|---|---|
| "I'm logged in, so I should be able to open it" | logging in only says who you are | ask for the right role |
| mixing up the words | both start with "auth" | authenti**c**ation = your ID **c**ard; authori**z**ation = which **z**one you may enter |
| a new role without taking the old one away | rights pile up | moving = add one *and* remove one |

## Explain it back
Can you have authorization without authentication?

<details><summary>One good answer</summary>For a public page, yes: everybody may read it, so nobody has to log in. But as soon as the answer depends on who you are, the system has to know that first.</details>

## Stop point
✅ Good place to stop, or carry on with [3f: encoding, hashing and encryption](../3f_encode_hash_encrypt/README.md).

## Optional challenge
Think of a building you know well. What is the authentication there, and what is the authorization? (Not graded.)

---
← [3d: least privilege and layers](../3d_layers/README.md) · Next: **[3f: encoding, hashing and encryption →](../3f_encode_hash_encrypt/README.md)**
