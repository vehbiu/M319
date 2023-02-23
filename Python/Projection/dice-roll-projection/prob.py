import random
from typing import Dict
from tqdm import trange
from taskmgr import TaskPool


random = random.SystemRandom()

ITEMS: Dict[str, int] = {
    "NORMAL_1": 20,
    "NORMAL_2": 20,
    "NORMAL_3": 20,
    "NORMAL_4": 20,
    "MEDIUM_1": 15,
    "RAREST_1": 5,
}

async def get_item() -> str:
    return random.choices(list(ITEMS.keys()), weights=list(ITEMS.values()))[0]

async def run_many_trials():
    AMT: int = 1_000_000_000
    outs: Dict[str, int] = {_: 0 for _ in ITEMS.keys()}
    for _ in trange(AMT, ascii=True, desc="Starting trials"):
        outs[get_item()] += 1
    outs = sorted(outs.items(), key=lambda x: x[1], reverse=True)
    for item, count in outs:
        print(f"{item}: {count}")
    print("Percentages:")
    for item, count in outs:
        print(f"{item}: {count / AMT * 1000:.2f}%")


if __name__ == "__main__":
    run_many_trials()
