"""9e demo: the Wi-Fi passwords of a few made-up cafes.

Run it from this folder:  py demo.py
"""
import math

WIFI = [("Cafe Nord", "coffee"), ("Cafe West", "Coffee2024"), ("Tea Room", "k7#mQp"), ("Bakery", "bread!"), ("Bar 12", "wq8Lr2vTz9")]

# Part 1: is there at least one ...?
word = "Coffee2024"
print("each sign a digit?", [c.isdigit() for c in word])
print("any digit?", any(c.isdigit() for c in word))
print("any symbol?", any(not c.isalnum() for c in word))
print("True + True + False =", True + True + False)


# Part 2: how many possibilities, written as bits
def pool(text: str) -> int:
    size = 0
    if any(c.islower() for c in text):
        size += 26
    if any(c.isupper() for c in text):
        size += 26
    if any(c.isdigit() for c in text):
        size += 10
    if any(not c.isalnum() for c in text):
        size += 32
    return size


for text in ("coffee", "Coffee2024", "k7#mQp"):
    print(f"{text}: {len(text)} signs from a pool of {pool(text)}: {len(text) * math.log2(pool(text)):.1f} bits")

# Part 3: a small dictionary attack
guesses = set()
for word in ("coffee", "tea", "bread"):
    for start in (word, word.capitalize()):
        for end in ("", "1", "!", "2024"):
            guesses.add(start + end)
print("guesses:", len(guesses))
found = [name for name, password in WIFI if password in guesses]
print("open:", found)
print(f"share: {len(found) / len(WIFI):.1%}")
