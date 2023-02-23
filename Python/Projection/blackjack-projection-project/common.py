from random import shuffle
from typing import List, Tuple

class Ranks:
    ACE: str = "Ace"
    JACK: str = "Jack"
    QUEEN: str = "Queen"
    KING: str = "King"

class Suits:
    HEARTS: str = "Hearts"
    DIAMONDS: str = "Diamonds"
    SPADES: str = "Spades"
    CLUBS: str = "Clubs"

class Card:
    def __init__(self, rank: str, suit: str) -> None:
        self.rank = rank
        self.suit = suit
        self.value = self.get_blackjack_value()

    def get_blackjack_value(self) -> int:
        if self.rank in (Ranks.JACK, Ranks.QUEEN, Ranks.KING):
            return 10
        elif self.rank == Ranks.ACE:
            return 11
        return int(self.rank)

    def __repr__(self) -> str:
        return f"{self.rank} of {self.suit}"


def make_deck() -> List[Card]:
    suits: Tuple[str] = (Suits.HEARTS, Suits.DIAMONDS, Suits.SPADES, Suits.CLUBS)
    ranks: Tuple[str] = (
        "Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King")
    deck: List[Card] = []
    for suit in suits:
        for rank in ranks:
            deck.append(Card(rank, suit))
    return deck


class Deck:
    def __init__(self) -> None:
        self.cards: List[Card] = make_deck()

    def __repr__(self) -> str:
        return f"Deck of {self.count()} cards."

    def _deal(self, amount: int) -> List[Card]:
        if self.count() == 0:
            raise ValueError("All cards have been dealt")
        # To get a random element
        self.shuffle()
        actual: int = min([self.count(), amount])
        cards: List[Card] = self.cards[-actual:]
        self.cards = self.cards[:-actual]
        return cards

    deal_hand = _deal

    def count(self) -> int:
        return len(self.cards)

    def deal_card(self) -> Card:
        return self._deal(1)[0]

    def shuffle(self) -> List[Card]:
        shuffle(self.cards)
        return self.cards
