"""A robot arm in a shelf: y grows up, a ray that names its lines, and an arrow in space."""
import math

shelf = {(4, 0): "box", (4, 1): "box", (1, 0): "crate", (5, 3): "lamp"}

print("The shelf. y grows up, so the highest row is printed first:")
for y in range(3, -1, -1):              # 3, 2, 1, 0
    print(f"  y = {y}  ", "".join("#" if (x, y) in shelf else "." for x in range(7)))

print("An arm of length 1, and y grows up:")
for angle in (0, 30, 90, 150, -90):
    turned = math.radians(angle)
    print(f"  {angle:3} degrees:  dx = {math.cos(turned):5.2f}   dy = {math.sin(turned):5.2f}")

print("From (2.5, 2.5) with dx = 0.8 and dy = -0.6. The lines on the way:")
lines = [((x - 2.5) / 0.8, f"x = {x}") for x in (3, 4, 5)] + [((y - 2.5) / -0.6, f"y = {y}") for y in (2, 1, 0)]
for distance, line in sorted(lines):
    x, y = 2.5 + 0.8 * (distance + 0.001), 2.5 - 0.6 * (distance + 0.001)      # a tiny bit behind the line
    cell = (math.floor(x), math.floor(y))
    print(f"  after {distance:.2f}: line {line}, into cell {cell}: {shelf.get(cell, 'nothing')}")
    if cell in shelf:
        break

print("A crane with an arm of 20 meters, lifted by 60 degrees. The arm turns, seen from above:")
high, ground = 20 * math.sin(math.radians(60)), 20 * math.cos(math.radians(60))
print(f"  its end is {high:.1f} up, and {ground:.1f} is left for the ground")
for turn in (0, 30, 90):
    print(f"  turned by {turn:2}:  east {ground * math.cos(math.radians(turn)):4.1f}   north {ground * math.sin(math.radians(turn)):4.1f}   and still {high:.1f} up")
