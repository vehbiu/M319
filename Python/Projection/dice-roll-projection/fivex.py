import random
from threading import Thread, active_count
from tqdm import trange
from typing import List

random = random.SystemRandom()

class CoinHead:
    heads: str = "HEADS"
    tails: str = "TAILS"
    __ALL__ = [heads, tails]

def one_flip():
    return random.choice(CoinHead.__ALL__)

def run_one_trial():
    ct: int = 0
    times: int = 0
    while ct < 5:
        if one_flip() == CoinHead.heads:
            ct += 1
        else:
            ct = 0
        times += 1
    return times

trials: List[int] = []
def run_x_trails(x: int):
    global trials
    for _ in range(x):
        trials.append(run_one_trial())

def run_many_trials():
    global trials
    # trials: List[int] = []
    # highest: int = 0
    # for _ in trange(100_000_000):
    #     ran: int = run_one_trial()
    #     if ran > highest:
    #         print(f"New highest: {ran}")
    #         highest = ran
    #     trials.append(ran)
    for _ in trange(1_000, ascii=True, desc="Starting threads"):
        Thread(target=lambda: run_x_trails(200_000)).start()
    while active_count() < 2:
        pass
    print(f"Average number of flips: {sum(trials) / len(trials):.2f}")
    print(f"Highest number of flips: {max(trials)}")    



if __name__ == "__main__":
    run_many_trials()
