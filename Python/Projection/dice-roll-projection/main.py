import random
from typing import List
from tqdm import trange

random = random.SystemRandom()

def run_one_trial():
    prizes: List[int] = {_: 0 for _ in range(6)}
    box_num: int = 0
    while not all(v > 0 for v in prizes.values()):
        prize = random.choice(list(prizes))
        box_num += 1
        prizes[prize] = prizes[prize] + 1

def run_many_trials():
    outs: List[int] = []
    for _ in trange(100_000):
        prizes: List[int] = {_: 0 for _ in range(6)}
        box_num: int = 0
        while not all(v > 0 for v in prizes.values()):
            prize = random.choice(list(prizes))
            box_num += 1
            prizes[prize] = prizes[prize] + 1
        outs.append(box_num)
    print(f"Average number of boxes: {sum(outs) / len(outs):.2f}")
    print(f"Highest number of boxes: {max(outs)}")
    



if __name__ == "__main__":
    run_many_trials()