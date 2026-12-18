"""AI for 5x5 Tic-Tac-Toe: board scoring and a first simple move chooser.

Responsibilities of this module (owner: Farhan Lazim):
  - Stage 1 (this file): window scoring (heuristic) and a depth-1 AI move
  - Stage 2 (next):      Minimax, Alpha-Beta pruning, obstacle sampling

The AI plays "O" and the human plays "X" by default.
"""

import random

from game_logic import (EMPTY, OBSTACLE, SIZE, K_TO_WIN, get_empty_cells,
                        winning_moves)

AI_DEPTH = 3           # used from Stage 2 (Minimax); Stage 1 looks 1 move ahead
SAMPLE_OBSTACLES = 6   # used from Stage 2 (obstacle sampling)


# ---------------------------
# Scoring
# ---------------------------
def evaluate_window(window, ai, human):
    """Score one window of K consecutive cells (positive is good for the AI)."""
    if OBSTACLE in window:
        return 0

    ai_count = window.count(ai)
    human_count = window.count(human)
    empty_count = window.count(EMPTY)

    if ai_count > 0 and human_count > 0:
        return 0          # both players present: nobody can complete it
    if ai_count == 4:
        return 100000
    if human_count == 4:
        return -100000

    score = 0
    if ai_count == 3 and empty_count == 1:
        score += 200
    elif ai_count == 2 and empty_count == 2:
        score += 30
    elif ai_count == 1 and empty_count == 3:
        score += 5

    if human_count == 3 and empty_count == 1:
        score -= 220
    elif human_count == 2 and empty_count == 2:
        score -= 35
    elif human_count == 1 and empty_count == 3:
        score -= 6
    return score


def heuristic(board, ai="O", human="X", K=K_TO_WIN):
    """Add up the scores of every window of K cells on the board."""
    total = 0
    last_start = SIZE - K + 1

    for row in range(SIZE):                       # rows
        for column in range(last_start):
            window = [board[row][column + i] for i in range(K)]
            total += evaluate_window(window, ai, human)

    for column in range(SIZE):                    # columns
        for row in range(last_start):
            window = [board[row + i][column] for i in range(K)]
            total += evaluate_window(window, ai, human)

    for row in range(last_start):                 # diagonals down-right
        for column in range(last_start):
            window = [board[row + i][column + i] for i in range(K)]
            total += evaluate_window(window, ai, human)

    for row in range(last_start):                 # diagonals down-left
        for column in range(K - 1, SIZE):
            window = [board[row + i][column - i] for i in range(K)]
            total += evaluate_window(window, ai, human)
    return total


# ---------------------------
# Move choice (Stage 1: look one move ahead)
# ---------------------------
def immediate_tactics_order(board, ai, human, K=K_TO_WIN):
    """Order empty cells: AI winning moves, then blocks, then the rest."""
    empty_cells = get_empty_cells(board)
    ai_wins = winning_moves(board, ai, K=K)
    human_wins = winning_moves(board, human, K=K)

    ordered = [cell for cell in empty_cells if cell in ai_wins]
    ordered += [cell for cell in empty_cells
                if cell in human_wins and cell not in ordered]
    ordered += [cell for cell in empty_cells if cell not in ordered]
    return ordered


def choose_ai_move(board, ai="O", human="X", depth=1, K=K_TO_WIN,
                   total_moves=0, last_move=None, sample_obstacles=6):
    """Return the AI's chosen (row, column), or None if the board is full.

    Stage 1: try each move, score the resulting board with heuristic(), and
    keep the best. The extra arguments (depth, total_moves, last_move,
    sample_obstacles) are accepted now so Stage 2 (Minimax) can use them
    without changing how gui.py calls this function.
    """
    best_score = None
    best_moves = []
    for row, column in immediate_tactics_order(board, ai, human, K=K):
        board[row][column] = ai
        score = heuristic(board, ai=ai, human=human, K=K)
        board[row][column] = EMPTY
        if best_score is None or score > best_score:
            best_score, best_moves = score, [(row, column)]
        elif score == best_score:
            best_moves.append((row, column))

    if not best_moves:
        return None
    # An AI winning move is first in the order and scores 100000 or more.
    return best_moves[0] if best_score >= 100000 else random.choice(best_moves)
