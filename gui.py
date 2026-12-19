"""Basic Tkinter window for 5x5 Tic-Tac-Toe with dynamic obstacles.

Responsibilities of this module (owner: Mir Riasad Faruk Zidan):
  - draw the 5x5 board (X, O and obstacle cells)
  - accept the human's clicks and show whose turn it is
  - call game_logic.py for rules and ai_search.py for the computer's move

Stage 1 (this file): playable board with a New Game button.
Stage 2 (next): settings (difficulty, starting obstacles), scoreboard,
winning-line highlight.
"""

import tkinter as tk

from ai_search import choose_ai_move
from game_logic import (EMPTY, K_TO_WIN, OBSTACLE, SIZE, START_OBSTACLES,
                        add_obstacle_fair, check_win, create_board,
                        init_obstacles, is_draw, obstacle_frequency)

HUMAN, AI = "X", "O"
CELL_COLOURS = {HUMAN: "#2F5FD0", AI: "#D0452F", OBSTACLE: "#6B7280", EMPTY: "#1B2440"}


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        root.title("5x5 Tic Tac Toe - Dynamic Obstacles + AI")
        root.configure(bg="#F7F9FC")

        self.status_variable = tk.StringVar()
        tk.Label(root, textvariable=self.status_variable, font=("Arial", 14),
                 bg="#F7F9FC").pack(pady=(12, 6))

        board_frame = tk.Frame(root, bg="#F7F9FC")
        board_frame.pack(padx=16)
        self.cell_buttons = []
        for row in range(SIZE):
            button_row = []
            for column in range(SIZE):
                button = tk.Button(
                    board_frame, width=4, height=2, font=("Arial", 22, "bold"),
                    command=lambda r=row, c=column: self.on_cell_clicked(r, c))
                button.grid(row=row, column=column, padx=3, pady=3)
                button_row.append(button)
            self.cell_buttons.append(button_row)

        tk.Button(root, text="New Game", font=("Arial", 12),
                  command=self.new_game).pack(pady=12)
        self.new_game()

    # ---------------------------
    # Game flow
    # ---------------------------
    def new_game(self):
        self.board = create_board()
        init_obstacles(self.board, n=START_OBSTACLES, K=K_TO_WIN)
        self.total_moves = 0
        self.last_move = None
        self.game_over = False
        self.human_turn = True
        self.set_status("Your turn (X)")
        self.redraw()

    def on_cell_clicked(self, row, column):
        if self.game_over or not self.human_turn or self.board[row][column] != EMPTY:
            return
        self.play_move(row, column, HUMAN)
        if not self.game_over:
            self.human_turn = False
            self.set_status("AI is thinking...")
            self.root.after(300, self.ai_turn)

    def ai_turn(self):
        move = choose_ai_move(self.board, ai=AI, human=HUMAN, depth=1,
                              total_moves=self.total_moves,
                              last_move=self.last_move)
        if move is not None:
            self.play_move(move[0], move[1], AI)
        if not self.game_over:
            self.human_turn = True
            self.set_status("Your turn (X)")

    def play_move(self, row, column, player):
        """Place a mark, then check win, add an obstacle if due, check draw."""
        self.board[row][column] = player
        self.total_moves += 1
        self.last_move = (row, column)

        if check_win(self.board, player, K=K_TO_WIN):
            self.finish("You win!" if player == HUMAN else "AI wins!")
            return
        if self.total_moves % obstacle_frequency(self.board) == 0:
            position = add_obstacle_fair(self.board, last_move=self.last_move,
                                         K=K_TO_WIN, players=(HUMAN, AI))
            if position:
                self.set_status(f"Obstacle added at {position}")
        if is_draw(self.board):
            self.finish("Draw")
        self.redraw()

    def finish(self, message):
        self.game_over = True
        self.set_status(message)
        self.redraw()

    # ---------------------------
    # Drawing
    # ---------------------------
    def set_status(self, text):
        self.status_variable.set(text)

    def redraw(self):
        for row in range(SIZE):
            for column in range(SIZE):
                value = self.board[row][column]
                self.cell_buttons[row][column].config(
                    text=value if value != EMPTY else "",
                    fg="#FFFFFF", disabledforeground="#FFFFFF",
                    bg=CELL_COLOURS[value], activebackground=CELL_COLOURS[value])
