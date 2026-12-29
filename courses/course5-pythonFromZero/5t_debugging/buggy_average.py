"""5t: this function has a bug. Use the debugger to find it, then fix it.

average([2, 4, 6]) should be 4.0, and average([]) should be 0.0.
"""


def average(numbers: list[int]) -> float:
    # FILLMEIN: there's a bug in here. Fix it, then delete this comment.
    total = 0
    for i in range(1, len(numbers)):
        total += numbers[i]
    return total / len(numbers)


if __name__ == "__main__":
    print(average([2, 4, 6]))  # expected 4.0
