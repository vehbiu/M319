# Probability Projections

Python programs that simulate coin flips, dice, card games and Yahtzee many times over to estimate probabilities.

![Demo](docs/demo.gif)

The Yahtzee run above uses 1,000,000 trials to keep it short. The program's default is 150,000,000.

## Screenshots

Card game scenarios:

![Blackjack scenarios](docs/blackjack.png)

Drawing cards until the hand reaches 21 or more:

![Blackjack draws](docs/blackjack-draws.png)

Coin flips, single-threaded and with threads (the `thread.py` run here uses 100 flips per thread; the default is 10,000):

![Coin flips](docs/coin-flip.png)

## Programs

All under `Python/Projection/`.

| Folder | What it simulates |
| --- | --- |
| `coin-flip-projection/` | `main.py` flips a coin 10,000,000 times and counts heads and tails. `thread.py` flips 150,000,000 coins across 15,000 threads and also prints the heads percentage. |
| `dice-roll-projection/` | `main.py` opens boxes with one of 6 random prizes until all 6 are collected, 100,000 times, and prints the average and highest number of boxes. `fivex.py` flips a coin until it lands heads 5 times in a row and prints the average and highest number of flips. `prob.py` is an unfinished weighted item drop simulation. |
| `yahtzee-projection/` | Rolls 5 dice, keeps the most common value and rerolls the rest until all 5 match, and prints the average number of rerolled dice. |
| `blackjack-projection-project/` | `scenario_one.py` asks for your cards and estimates the chance the next card keeps you under 21. `scenario_two.py` draws cards until the hand reaches 21 or more and prints the average number of cards. `scenario_three.py` and `scenario_four.py` play a hand against a dealer and estimate how often you win (four asks for the ace value). `scenario_six.py` plays the card game War and prints the average number of rounds per game. |

## Built with

- Python 3
- tqdm for progress bars
- `random` and `threading` from the standard library

## Running it

```sh
pip install tqdm
cd Python/Projection/dice-roll-projection
python main.py
```

The same works in `coin-flip-projection/` and `yahtzee-projection/`. In `blackjack-projection-project/` run a scenario file, for example `python scenario_two.py`.
