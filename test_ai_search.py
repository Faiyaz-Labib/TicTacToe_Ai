"""Unit tests for ai_search.py. Run with:  python -m unittest -v"""

import unittest

from ai_search import choose_ai_move, evaluate_window, heuristic
from game_logic import EMPTY, OBSTACLE, create_board


class ScoringTests(unittest.TestCase):
    def test_window_scores(self):
        self.assertEqual(evaluate_window(["O", "O", "O", EMPTY], "O", "X"), 200)
        self.assertEqual(evaluate_window(["X", "X", "X", EMPTY], "O", "X"), -220)
        self.assertEqual(evaluate_window(["O", "O", EMPTY, EMPTY], "O", "X"), 30)
        self.assertEqual(evaluate_window(["X", "O", EMPTY, EMPTY], "O", "X"), 0)
        self.assertEqual(evaluate_window(["O", OBSTACLE, EMPTY, EMPTY], "O", "X"), 0)

    def test_empty_board_scores_zero(self):
        self.assertEqual(heuristic(create_board()), 0)


class MoveTests(unittest.TestCase):
    def test_ai_takes_winning_move(self):
        board = create_board()
        for column in range(3):
            board[0][column] = "O"
        board[4][0] = board[4][1] = "X"
        self.assertEqual(choose_ai_move(board), (0, 3))

    def test_ai_blocks_human_win(self):
        board = create_board()
        for column in range(3):
            board[2][column] = "X"
        board[0][0] = "O"
        self.assertEqual(choose_ai_move(board), (2, 3))

    def test_full_board_returns_none(self):
        board = [["X"] * 5 for _ in range(5)]
        self.assertIsNone(choose_ai_move(board))


if __name__ == "__main__":
    unittest.main()
