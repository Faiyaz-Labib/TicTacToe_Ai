"""Game logic for 5x5 Tic-Tac-Toe with dynamic obstacles.

Responsibilities of this module (owner: Faiyaz Labib):
  - board representation and helper queries
  - win and draw detection
  - fair obstacle placement and obstacle timing

Other modules (ai_search.py, gui.py) import from here, so keep the
function names and their inputs and outputs stable.
"""

import random

SIZE = 5               # board is SIZE x SIZE
K_TO_WIN = 4           # marks in a row needed to win
START_OBSTACLES = 2    # obstacles placed when a new game starts

EMPTY = " "
OBSTACLE = "#"


# ---------------------------
# Board basics
# ---------------------------
def create_board():
    """Return a new empty board as a list of rows."""
    return [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]


def get_empty_cells(board):
    """Return every empty cell as a (row, column) tuple."""
    return [(row, column) for row in range(SIZE) for column in range(SIZE)
            if board[row][column] == EMPTY]


def is_draw(board):
    """The game is a draw when no empty cell is left."""
    return len(get_empty_cells(board)) == 0


def get_adjacent_cells(row, column):
    """Return the (up to 8) cells touching (row, column), inside the board."""
    adjacent_cells = set()
    for row_offset in (-1, 0, 1):
        for column_offset in (-1, 0, 1):
            if row_offset == 0 and column_offset == 0:
                continue
            neighbour_row = row + row_offset
            neighbour_column = column + column_offset
            if 0 <= neighbour_row < SIZE and 0 <= neighbour_column < SIZE:
                adjacent_cells.add((neighbour_row, neighbour_column))
    return adjacent_cells


# ---------------------------
# Win detection
# ---------------------------
def check_win(board, player, K=K_TO_WIN):
    """Return True if player has K marks in a row (line, column or diagonal)."""
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    for row in range(SIZE):
        for column in range(SIZE):
            if board[row][column] != player:
                continue
            for row_step, column_step in directions:
                count = 0
                current_row, current_column = row, column
                while (0 <= current_row < SIZE and 0 <= current_column < SIZE
                       and board[current_row][current_column] == player):
                    count += 1
                    if count >= K:
                        return True
                    current_row += row_step
                    current_column += column_step
    return False


def winning_moves(board, player, K=K_TO_WIN):
    """Return the set of empty cells where player would win immediately."""
    winning_cells = set()
    for row, column in get_empty_cells(board):
        board[row][column] = player
        if check_win(board, player, K=K):
            winning_cells.add((row, column))
        board[row][column] = EMPTY
    return winning_cells


# ---------------------------
# Obstacles
# ---------------------------
def obstacle_frequency(board):
    """Moves between obstacles: 6 late in the game (8 or fewer empty), else 4."""
    return 6 if len(get_empty_cells(board)) <= 8 else 4


def add_obstacle_fair(board, last_move=None, K=K_TO_WIN, players=("X", "O")):
    """Place one obstacle on a random empty cell, following fairness rules.

    Rules are relaxed in this order when no cell qualifies:
      A. not adjacent to last_move AND not a winning cell  (preferred)
      B. may be adjacent, still not a winning cell
      C. not adjacent, may be a winning cell
      D. any empty cell
    Returns the (row, column) used, or False if the board has no empty cell.
    """
    empty_cells = get_empty_cells(board)
    if not empty_cells:
        return False

    winning_cells = set()
    for player in players:
        winning_cells |= winning_moves(board, player, K=K)

    forbidden_adjacent = set()
    if last_move is not None:
        forbidden_adjacent = get_adjacent_cells(*last_move)

    candidate_groups = [
        [cell for cell in empty_cells
         if cell not in forbidden_adjacent and cell not in winning_cells],  # A
        [cell for cell in empty_cells if cell not in winning_cells],        # B
        [cell for cell in empty_cells if cell not in forbidden_adjacent],   # C
        empty_cells,                                                        # D
    ]
    for candidates in candidate_groups:
        if candidates:
            row, column = random.choice(candidates)
            board[row][column] = OBSTACLE
            return (row, column)


def init_obstacles(board, n=START_OBSTACLES, K=K_TO_WIN):
    """Place the n starting obstacles at the beginning of a game."""
    for _ in range(n):
        add_obstacle_fair(board, last_move=None, K=K)
