"""A lift that moves, on a fast and on a slow computer. And what sine and cosine say about an arrow."""
import math

SPEED = 40                              # pixels per second

print("Both computers run for one second.")
for name, pictures in (("fast", 100), ("slow", 20)):
    without, with_time = 0, 0
    seconds = 1 / pictures              # how long one picture is on the screen
    for _ in range(pictures):
        without = without + 2           # two pixels per picture
        with_time = with_time + SPEED * seconds
    print(f"  {name}: {pictures} pictures.   2 per picture: {without}   speed x time: {with_time:.0f}")

print("The lift at the top (y = 0) and the bottom (y = 30):")
y, vy = 20, SPEED
for number in range(6):
    y = y + vy * 0.25                   # a picture every quarter of a second
    if y > 30:
        vy = -abs(vy)                   # up from now on, whatever it was before
    if y < 0:
        vy = abs(vy)                    # down
    print(f"  y = {y:.0f}, vy = {vy}")

print("An arrow with the length 1, turned away from straight up:")
for degrees in (0, 20, 45, 70, 90):
    angle = math.radians(degrees)
    print(f"  {degrees:2} degrees:  to the right {math.sin(angle):.2f}   up {math.cos(angle):.2f}")
