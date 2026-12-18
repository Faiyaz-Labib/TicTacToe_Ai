# Adaptive 5×5 Tic-Tac-Toe with Dynamic Obstacles and AI

A Tic-Tac-Toe game on a 5×5 board where **4 in a row wins** and **random obstacles**
(`#`) appear as the game goes on. The computer opponent uses **Minimax with
Alpha-Beta pruning** and a window-based scoring function. The game runs in a
desktop window built with **Python and Tkinter**.

Course area: Artificial Intelligence (adversarial search).

## Team

| Member | Responsibility |
|---|---|
| Faiyaz Labib (team leader) | Repository, board, win check, obstacle rules (`game_logic.py`) |
| Farhan Lazim | Scoring function and AI search (`ai_search.py`) |
| Mir Riasad Faruk Zidan | Tkinter interface and testing (`gui.py`, `main.py`) |

## Game rules

- Board: 5×5. Win: 4 in a row (line, column or diagonal).
- 2 random obstacles at the start (configurable).
- A new obstacle appears every 4 moves, or every 6 moves when 8 or fewer cells are empty.
- Fair placement: never next to the last move and never on a cell that gives either player an immediate win. If no cell qualifies, the rules are relaxed step by step.

## Project structure

```
game_logic.py        board, win check, obstacles           (done)
test_game_logic.py   unit tests for game_logic.py          (done)
ai_search.py         scoring, Minimax, Alpha-Beta          (in progress)
gui.py               Tkinter window                        (in progress)
main.py              starts the game                       (in progress)
```

## Requirements and running

- Python 3.8 or newer. Only the standard library is used (Tkinter ships with Python;
  on Ubuntu install it with `sudo apt install python3-tk`).
- Run the tests: `python -m unittest -v`
- Start the game (once `main.py` is added): `python main.py`

## Progress

- [x] Repository and README
- [x] Board, win detection, obstacle placement and tests
- [ ] Heuristic scoring and first AI move
- [ ] Tkinter board display and clicks
- [ ] Minimax, Alpha-Beta pruning, obstacle sampling
- [ ] Settings, scoreboard, depth comparison
