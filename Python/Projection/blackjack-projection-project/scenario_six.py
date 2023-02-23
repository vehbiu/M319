from common import Card, Deck, Ranks, Suits
from typing import List

DEBUG: bool = False

log = lambda *args, **kwargs: None
if DEBUG: log = lambda msg: print("(!)", msg)

def run_scenario_six():
    global_deck = Deck()
    player_hand: List[Card] = global_deck.deal_hand(26)
    computer_hand: List[Card] = global_deck.deal_hand(26)
    times: int = 0
    while not (len(player_hand) == 0 or len(computer_hand) == 0):
        times += 1
        player_card: Card = player_hand.pop()
        computer_card: Card = computer_hand.pop()
        log(f"Player: {player_card}, Computer: {computer_card}")
        if player_card.rank == computer_card.rank:
            log("WAR!")
            if len(player_hand) <= 2:
                log("Computer wins!")
                break
            elif len(computer_hand) <= 2:
                log("Player wins!")
                break
            player_turned = [player_hand.pop(), player_hand.pop()]
            computer_turned = [computer_hand.pop(), computer_hand.pop()]
            # done: bool = False
            # done_times: int = 0
            # while not done:
            #     done_times += 1
            #     log(done_times)
            log(f"Player turned: {player_turned}, Computer turned: {computer_turned}")
            if player_turned[-1].rank > computer_turned[-1].rank:
                log("Player wins!")
                player_hand.extend([player_card, computer_card] + player_turned + computer_turned)
            elif player_turned[-1].rank < computer_turned[-1].rank:
                log("Computer wins!")
                computer_hand.extend([player_card, computer_card] + player_turned + computer_turned)
            else:
                if len(player_hand) <= 2:
                    log("Computer wins!")
                    break
                elif len(computer_hand) <= 2:
                    log("Player wins!")
                    break
                player_hand.extend([player_hand.pop(), player_hand.pop()])
                computer_hand.extend([computer_hand.pop(), computer_hand.pop()])

        elif player_card.rank > computer_card.rank:
            log("Player wins!")
            player_hand.extend([player_card, computer_card])
        else:
            log("Computer wins!")
            computer_hand.extend([player_card, computer_card])
    if len(player_hand) == 0:
        log("Computer wins!")
    else:
        log("Player wins!")


    log(times)
    return times

def run_x_times(amount: int) -> None:
    times: List[int] = []
    for i in range(amount):
        times.append(run_scenario_six())
    print(f"Average: {sum(times) / len(times)}")

if __name__ == "__main__":
    # run_scenario_six()
    run_x_times(10_000)
