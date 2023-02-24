from common import Card, Deck
from typing import List, Union

def run_scenario_six(selected_cards: List[Card] = None) -> bool: # returns true if they don't bust
    if selected_cards is None:
        selected_cards = []
    else:
        selected_cards = selected_cards.copy()
    deck = Deck()
    get_total = lambda: sum(card.get_blackjack_value(1) for card in selected_cards)
    selected_cards.append(deck.deal_card())
    print(get_total())
    return get_total() < 21


def inp_and_loop():
    ITERATIONS: int = 1_000
    user_deck = []
    for _ in range(int(input("How many cards do you want to get? "))):
        card = input("Enter a card: (i.e. Ace of Hearts): ")
        user_deck.append(Card(*card.lower().split(" of ")))

    results = [run_scenario_six(user_deck) for _ in range(ITERATIONS)]
    print(f"Your deck has a {results.count(True) / ITERATIONS * 100}% chance of not busting")




if __name__ == "__main__":
    inp_and_loop()