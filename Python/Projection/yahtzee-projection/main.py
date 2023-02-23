import random
from tqdm import trange
from typing import List


def run_one_trial():
    dice: List[int] = [random.randrange(1, 6) for _ in range(5)]
    tries: int = 0
    while not all(iter == dice[0] for iter in dice):
        most_commn: int = max(set(dice), key=dice.count)

        for i in range(len(dice)):
            if dice[i] != most_commn:
                dice[i] = random.randrange(1, 6)
                tries += 1
        # print(dice)
    return tries

def run_x_trials(num_trials: int) -> float:
    return sum(run_one_trial() for _ in trange(num_trials, ascii=True)) / num_trials


def main():
    # print(run_one_trial())
    print(run_x_trials(150_000_000))

if __name__ == "__main__":
    main()
