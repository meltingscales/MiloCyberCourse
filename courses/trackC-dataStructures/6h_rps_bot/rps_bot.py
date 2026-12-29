"""6h: the IOCAINE POWDER challenge: a rock-paper-scissors bot that reads its opponent.

Random play can't lose on average, but it can't win either. To WIN you must predict.
Humans and bots have patterns: favorite moves, cycles, "play what beat me last time"...

Your Bot plays 1000-round matches against the grader's house bots:
    rock       always R
    cycler     R, P, S, R, P, S, ...
    copycat    plays YOUR previous move
    beat_last  plays whatever beats YOUR previous move
    frequency  plays what beats YOUR most common move so far
    pattern    looks at YOUR last 2 moves and predicts your next from history (a smart one!)
To pass, (wins - losses) must be at least 25% of the rounds against the first five, and at least 5%
against `pattern`. The grader also plays a random bot just to show you the numbers (you can't beat random!).

Ideas, from simple to strong:
  1. Count their moves in a dict and play what beats their favorite.        (beats rock)
  2. Look at their last move (or last 2-3) and find what usually came NEXT
     in their history: an "n-gram" predictor with a dict of tuples -> counts. (beats cycler...)
  3. Run SEVERAL predictors at once, score how well each WOULD have done so far, and trust the best.
     Also predict what THEY predict about YOU, and counter that ("I know that you know that I know...").
     That's what the famous Iocaine Powder bot (Dan Egnor, 1999) does; read about it and try it.
Test it:  python rps_bot.py
"""
import random
from typing import Protocol

MOVES = "RPS"
BEATS = {"R": "S", "P": "R", "S": "P"}       # key beats value: R beats S
COUNTER = {"S": "R", "R": "P", "P": "S"}     # COUNTER[x] is the move that beats x


class Player(Protocol):
    """Not a bot, only a description: everything that has this method can play."""
    def move(self, my_history: list[str], their_history: list[str]) -> str: ...


class Bot:
    def __init__(self, seed: int | None = None) -> None:
        self.rng = random.Random(seed)
        # FILLMEIN: whatever state you want (dicts of counts are a great start)

    def move(self, my_history: list[str], their_history: list[str]) -> str:
        """Return "R", "P" or "S". my_history/their_history are the moves so far (oldest first)."""
        # FILLMEIN: right now it plays randomly
        return self.rng.choice(MOVES)


def play(bot_a: Player, bot_b: Player, rounds: int = 1000) -> tuple[int, int, int]:
    """Returns (a_wins, b_wins, ties)."""
    a_hist, b_hist, score = [], [], [0, 0, 0]
    for _ in range(rounds):
        a, b = bot_a.move(list(a_hist), list(b_hist)), bot_b.move(list(b_hist), list(a_hist))
        score[0 if BEATS[a] == b else 1 if BEATS[b] == a else 2] += 1
        a_hist.append(a)
        b_hist.append(b)
    return score[0], score[1], score[2]


class AlwaysRock:
    def move(self, my_history: list[str], their_history: list[str]) -> str:
        return "R"


if __name__ == "__main__":
    print("you vs always-rock (wins, losses, ties):", play(Bot(1), AlwaysRock()))
