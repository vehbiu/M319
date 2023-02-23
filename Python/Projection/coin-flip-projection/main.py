import random

random = random.SystemRandom(random.seed())

class Coins:
    HEADS: str = "Heads"
    TAILS: str = "Tails"
    __ALL__ = [HEADS, TAILS]


def do_flip():
    """Return a random boolean value, True for heads, False for tails."""
    return random.choice(Coins.__ALL__)


if __name__ == "__main__":
    num_heads = 0
    num_tails = 0
    for _ in range(10_000_000):
        if do_flip() == Coins.HEADS:
            num_heads += 1
        else:
            num_tails += 1
    print(f"Number of heads: {num_heads}")
    print(f"Number of tails: {num_tails}")