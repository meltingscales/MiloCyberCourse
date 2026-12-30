"""Between two measured numbers, between four of them, and a cinema as a dictionary of places."""
import random

print("The temperature was measured every 6 hours. And in between?")
measured = [4, 10, 16, 8, 5]            # at 0, 6, 12, 18 and 24 o'clock
for hour in (6, 8, 9, 11, 12):
    left = hour // 6                    # which measurement came before
    part = hour % 6 / 6                 # how far we are on the way to the next one
    between = measured[left] * (1 - part) + measured[left + 1] * part
    print(f"  {hour:2} o'clock: {1 - part:.2f} x {measured[left]} + {part:.2f} x {measured[left + 1]} = {between:.1f}")

print("The same seed, the same numbers:")
for seed in (5, 6, 5):
    rng = random.Random(seed)
    print(f"  seed {seed}:", [round(rng.uniform(0, 20), 1) for _ in range(4)])

print("A cinema. Only the taken seats are stored: (row, seat)")
taken = {(1, 2): "Kim", (1, 3): "Lee", (2, 2): "Noor"}
for row in (1, 2):
    print(f"  row {row}:", [taken.get((row, seat), "free") for seat in (1, 2, 3)])
print("  Kim goes home:", taken.pop((1, 2), "nobody"))
print("  and again:    ", taken.pop((1, 2), "nobody"))
print("  stored now:   ", taken)
