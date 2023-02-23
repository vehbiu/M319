from common import Deck

def run_scenario_two():
    deck = Deck()
    hand_sum: int = 0
    tries: int = 0
    while hand_sum < 21:
        tries += 1
        card = deck.deal_card()
        hand_sum += card.value
        print(f"Dealt {card}, hand sum is {hand_sum}")
    print(f"Busted after {tries} tries")
    return tries


def run_thousand_times():
    TRIALS: int = 1000
    tries: int = 0
    for _ in range(TRIALS):
        tries += run_scenario_two()
    print(f"Average tries: {tries / TRIALS}")


if __name__ == "__main__":
    run_thousand_times()
