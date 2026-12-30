"""A parcel falls down an elevator shaft: a speed that changes, a truck on several parking spaces, and a floor that nobody notices."""
import math

print("A parcel falls. y counts down from the top, in meters. We look 5 times per second.")
y, speed = 0.0, 0.0
for look in range(6):
    print(f"  after {look * 0.2:.1f} s:  y = {y:5.2f}   speed = {speed:4.1f}")
    speed = speed + 10 * 0.2            # gravity changes the speed: 10 more in each second
    y = y + speed * 0.2                 # and the speed changes the place

print("Parking spaces are 1 wide: number 4 goes from 4 to 5. Which ones does this car stand on?")
for left, long in ((4.1, 0.8), (4.6, 0.8), (4.6, 1.7)):
    first, last = math.floor(left), math.floor(left + long)
    print(f"  from {left} to {left + long:.1f}: the spaces {list(range(first, last + 1))}")

print("There's a floor between y = 6 and y = 7. The parcel falls with 20 meters per second.")
for seconds in (0.2, 0.02):
    y = 4.5
    while y < 8 and math.floor(y) != 6:
        y = y + 20 * seconds
    if math.floor(y) == 6:
        print(f"  a look every {seconds} s: stopped at y = {y:.1f}")
    else:
        print(f"  a look every {seconds} s: now it's at y = {y:.1f}, and has never touched the floor")
