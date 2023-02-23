import random
import threading
from tqdm import tqdm

random = random.SystemRandom(random.seed())
num_heads = 0
num_tails = 0

class Coins:
    HEADS: str = "Heads"
    TAILS: str = "Tails"
    __ALL__ = [HEADS, TAILS]


def do_flip():
    """Return a random boolean value, True for heads, False for tails."""
    return random.choice(Coins.__ALL__)


def do_and_add():
    global num_heads
    global num_tails
    for _ in range(10_000):
        if do_flip() == Coins.HEADS:
            num_heads += 1
        else:
            num_tails += 1


if __name__ == "__main__":
    for _ in tqdm(range(15_000)):
        threading.Thread(target=do_and_add).start()

    while threading.active_count() > 2:
        pass

    print(f"Number of heads: {num_heads}")
    print(f"Number of tails: {num_tails}")
    print(f"Percent Heads: {num_heads / (num_heads + num_tails) * 100:.2f}%")
