"""9f demo: do these numbers look real? First digits, shares, and one number for the distance.

Run it from this folder:  py demo.py
"""
import math

# Part 1: start with 1 and keep doubling. Which digit comes first how often?
doubling = [2 ** n for n in range(200)]
print("the first ones:", doubling[:12])
digits = [int(str(number)[0]) for number in doubling]
for d in range(1, 10):
    expected = math.log10(1 + 1 / d)
    print(f"  {d}  expected {expected:6.1%}   counted {digits.count(d) / len(digits):6.1%}")

# Part 2: how far apart are two lists of shares? A small example with three colors of traffic lights
expected = {"green": 0.50, "yellow": 0.10, "red": 0.40}
street_a = {"green": 0.48, "yellow": 0.12, "red": 0.40}
street_b = {"green": 0.20, "yellow": 0.10, "red": 0.70}
for name, street in (("street A", street_a), ("street B", street_b)):
    distances = [abs(street[color] - expected[color]) for color in expected]
    print(name, [round(x, 2) for x in distances], "average distance:", round(sum(distances) / len(distances), 3))
