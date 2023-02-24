from common import Card, Deck
from random import choice
from typing import List

ace_value = int(input("What value do you want to assign to the ace? (1 or 11): "))

def gen_deck(deck: Deck, amount: int = 1) -> List[Card]:
    return deck.deal_hand(amount)

def get_dSum(hand: List[Card]) -> int:
    return sum(card.get_blackjack_value(ace_value) for card in hand)

def run_scenario_three():
    """ returns true if dealer busts """
    deck = Deck()
    hand = gen_deck(deck, 2)
    while get_dSum(hand) > 21:
        hand = gen_deck(deck, 2)
    dealer_hand = gen_deck(deck, 2)
    if get_dSum(dealer_hand) < 17:
        dealer_hand.append(deck.deal_card())
    if get_dSum(dealer_hand) > 21:
        return True
        # print("BUSTED")
    elif get_dSum(hand) > get_dSum(dealer_hand):
        return True
        # print("You win!")
    elif get_dSum(hand) == get_dSum(dealer_hand):
        return run_scenario_three()
        # print("Tied!")
    elif get_dSum(hand) < get_dSum(dealer_hand):
        return False
        # print("You lose!")
    # while (get_dSum(dealer_hand) < 21) or get_dSum(dealer_hand) < 21:
    #     dealer_hand.append(deck.deal_card())
    #     hand.append(deck.deal_card())
    # if get_dSum(hand) > get_dSum(dealer_hand):
    #     print("You win!")
    # elif get_dSum(hand) == get_dSum(dealer_hand):
    #     print("Tied!")
    # elif get_dSum(hand) < get_dSum(dealer_hand):
    #     # cotinue
    #     print("You lose!")

def run_many():
    ITERATIONS: int = 1_000
    results = [run_scenario_three() for _ in range(ITERATIONS)]
    print(f"Your deck has a {results.count(True) / ITERATIONS * 100}% chance of not busting")

if __name__ == "__main__":
    run_many()
