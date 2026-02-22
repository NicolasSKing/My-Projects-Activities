import tkinter as tk
from tkinter import messagebox

class SpidersRibbonsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🕷️ Spiders & Ribbons 🎀")
        self.root.geometry("400x500")
        self.root.configure(bg="#1e1e2f")

        self.board = {i: " " for i in range(1, 10)}
        self.current_player = "🎀"   # 🎀 ribbon emoji

        # Title
        self.title_label = tk.Label(root, text="Spiders & Ribbons", font=("Arial", 20, "bold"),
                                    bg="#1e1e2f", fg="#ffcc00")
        self.title_label.pack(pady=20)

        # Status
        self.status_label = tk.Label(root, text=f"Player {self.current_player}'s turn",
                                     font=("Arial", 14), bg="#1e1e2f", fg="#33c4ff")
        self.status_label.pack(pady=10)

        # Board buttons
        self.buttons = {}
        self.board_frame = tk.Frame(root, bg="#1e1e2f")
        self.board_frame.pack()

        for i in range(1, 10):
            btn = tk.Button(self.board_frame, text=" ", font=("Segoe UI Emoji", 24, "bold"),
                            width=4, height=2, bg="#2e2e3f", fg="white",
                            command=lambda i=i: self.make_move(i))
            self.buttons[i] = btn
            row, col = divmod(i - 1, 3)
            btn.grid(row=row, column=col, padx=5, pady=5)

        # Reset button
        self.reset_btn = tk.Button(root, text="🔄 Reset Game", font=("Arial", 12, "bold"),
                                   bg="#ff5733", fg="white", command=self.reset_game)
        self.reset_btn.pack(pady=20)

    def make_move(self, position):
        # Ignore if already filled or game finished
        if self.board[position] != " " or self.is_game_over():
            return

        # Place move
        self.board[position] = self.current_player
        self.buttons[position].config(text=self.current_player)

        # Check winner
        if self.check_winner(self.current_player):
            self.status_label.config(text=f"Player {self.current_player} WINS!")
            messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            self.disable_board()
            return  # <-- stop immediately

        # Check draw
        if self.board_full():
            self.status_label.config(text="It's a DRAW!")
            messagebox.showinfo("Game Over", "It's a DRAW!")
            self.disable_board()
            return  # <-- stop immediately

        # Switch player
        self.current_player = "🕷" if self.current_player == "🎀" else "🎀"
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def check_winner(self, player):
        win_combinations = [
            (1, 2, 3), (4, 5, 6), (7, 8, 9),
            (1, 4, 7), (2, 5, 8), (3, 6, 9),
            (1, 5, 9), (3, 5, 7)
        ]
        return any(self.board[a] == self.board[b] == self.board[c] == player
                   for a, b, c in win_combinations)

    def board_full(self):
        return all(space != " " for space in self.board.values())

    def disable_board(self):
        for btn in self.buttons.values():
            btn.config(state="disabled")

    def reset_game(self):
        self.board = {i: " " for i in range(1, 10)}
        self.current_player = "🎀"
        for btn in self.buttons.values():
            btn.config(text=" ", state="normal")
        self.status_label.config(text=f"Player {self.current_player}'s turn")

    def is_game_over(self):
        # Helper: returns True if someone already won or board is full
        return self.check_winner("🎀") or self.check_winner("🕷") or self.board_full()

# --- Run App ---
root = tk.Tk()
game = SpidersRibbonsGame(root)
root.mainloop()
