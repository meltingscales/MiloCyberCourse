"""A game with matches. There's a heap. In turns, each player takes 1 or 2. Whoever takes the last match wins.

value(matches, my_turn) says how it ends for me, if both play as well as they can: 1 (I win) or -1 (I lose).
"""


def value(matches: int, my_turn: bool) -> int:
    if matches == 0:                    # it's over: the one before took the last match
        if my_turn:
            return -1
        return 1
    answers = []
    for take in (1, 2):
        if take <= matches:
            answers.append(value(matches - take, not my_turn))
    if my_turn:
        return max(answers)             # I choose what's best for me
    return min(answers)                 # the other one chooses what's worst for me


def best_take(matches: int) -> int:
    best, best_value = 0, -2
    for take in (1, 2):
        if take <= matches:
            answer = value(matches - take, False)       # after my move, it's the other one's turn
            if answer > best_value:
                best, best_value = take, answer
    return best


for matches in range(1, 8):
    if value(matches, True) == 1:
        print(matches, "matches, my turn: I can win. I take", best_take(matches))
    else:
        print(matches, "matches, my turn: I lose, if the other one plays well")

print("A whole game with 7 matches, both play well:")
matches, player = 7, "Ada"
while matches > 0:
    take = best_take(matches)
    matches -= take
    print(f"  {player} takes {take}, {matches} left")
    if matches == 0:
        print(f"  {player} wins")
    player = "Ben" if player == "Ada" else "Ada"
