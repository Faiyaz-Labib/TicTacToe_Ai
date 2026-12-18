"""Unit tests for game_logic.py. Run with:  python -m unittest -v"""

import unittest

from game_logic import (EMPTY, OBSTACLE, SIZE, add_obstacle_fair, check_win,
                        create_board, get_adjacent_cells, get_empty_cells,
                        init_obstacles, is_draw, obstacle_frequency,
                        winning_moves)


class BoardTests(unittest.TestCase):
    def test_new_board_is_empty(self):
        board = create_board()
        self.assertEqual(len(get_empty_cells(board)), SIZE * SIZE)

    def test_draw_when_full(self):
        board = [["X"] * SIZE for _ in range(SIZE)]
        self.assertTrue(is_draw(board))

    def test_adjacent_cells_centre_corner(self):
        self.assertEqual(len(get_adjacent_cells(2, 2)), 8)
        self.assertEqual(len(get_adjacent_cells(0, 0)), 3)


class WinTests(unittest.TestCase):
    def test_row_column_and_both_diagonals(self):
        cases = [
            [(1, 0), (1, 1), (1, 2), (1, 3)],
            [(0, 4), (1, 4), (2, 4), (3, 4)],
            [(0, 0), (1, 1), (2, 2), (3, 3)],
            [(0, 4), (1, 3), (2, 2), (3, 1)],
        ]
        for cells in cases:
            board = create_board()
            for row, column in cells:
                board[row][column] = "X"
            self.assertTrue(check_win(board, "X"), cells)

    def test_three_in_a_row_is_not_a_win(self):
        board = create_board()
        for column in range(3):
            board[0][column] = "X"
        self.assertFalse(check_win(board, "X"))

    def test_winning_moves_finds_completing_cell(self):
        board = create_board()
        for column in range(3):
            board[1][column] = "X"
        self.assertIn((1, 3), winning_moves(board, "X"))
        self.assertEqual(board[1][3], EMPTY)  # board left unchanged


class ObstacleTests(unittest.TestCase):
    def test_start_obstacles_count(self):
        board = create_board()
        init_obstacles(board, n=2)
        count = sum(row.count(OBSTACLE) for row in board)
        self.assertEqual(count, 2)

    def test_obstacle_avoids_neighbours_and_winning_cell(self):
        for _ in range(200):
            board = create_board()
            for column in range(3):
                board[0][column] = "X"      # (0, 3) is a winning cell
            board[2][2] = "O"               # last move
            row, column = add_obstacle_fair(board, last_move=(2, 2))
            self.assertNotIn((row, column), get_adjacent_cells(2, 2))
            self.assertNotEqual((row, column), (0, 3))

    def test_full_board_returns_false(self):
        board = [["X"] * SIZE for _ in range(SIZE)]
        self.assertFalse(add_obstacle_fair(board))

    def test_obstacle_frequency(self):
        board = create_board()
        self.assertEqual(obstacle_frequency(board), 4)
        for row, column in get_empty_cells(board)[:SIZE * SIZE - 8]:
            board[row][column] = "X"
        self.assertEqual(obstacle_frequency(board), 6)


if __name__ == "__main__":
    unittest.main()
