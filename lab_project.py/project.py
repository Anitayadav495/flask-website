import tkinter as tk
import random
from functools import partial

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Two-Player Card Matching Game")
        self.buttons = []
        self.first_card = None
        self.second_card = None
        self.matches_found = 0
        self.current_player = 1
        self.scores = {1: 0, 2: 0}
        self.status_label = tk.Label(root, text="Player 1's turn", font=("Arial", 14))
        self.status_label.grid(row=0, column=0, columnspan=4, pady=10)
        self.create_board()

    def create_board(self):
        symbols = list("😊😂😍😒😁😘😜😎😢😉🤩😗")
        symbols = symbols * 2
        random.shuffle(symbols)

        for i in range(4):
            row = []
            for j in range(4):
                btn = tk.Button(
                    self.root,
                    text="❓",
                    width=6,
                    height=3,
                    command=partial(self.reveal_card, i, j)
                )
                btn.grid(row=i+1, column=j, padx=5, pady=5)
                row.append({"button": btn, "symbol": symbols.pop()})
            self.buttons.append(row)

        self.score_label = tk.Label(
            self.root,
            text=self.get_score_text(),
            font=("Arial", 12)
        )
        self.score_label.grid(row=5, column=0, columnspan=4, pady=10)

    def get_score_text(self):
        return f"Player 1: {self.scores[1]} | Player 2: {self.scores[2]}"

    def reveal_card(self, i, j):
        card = self.buttons[i][j]
        btn = card["button"]

        if btn["text"] != "❓" or self.second_card:
            return

        btn.config(text=card["symbol"])

        if not self.first_card:
            self.first_card = (i, j)
        else:
            self.second_card = (i, j)
            self.root.after(800, self.check_match)

    def check_match(self):
        i1, j1 = self.first_card
        i2, j2 = self.second_card
        c1 = self.buttons[i1][j1]
        c2 = self.buttons[i2][j2]

        if c1["symbol"] == c2["symbol"]:
            c1["button"].config(bg="lightgreen", state="disabled")
            c2["button"].config(bg="lightgreen", state="disabled")
            self.matches_found += 1
            self.scores[self.current_player] += 1
        else:
            c1["button"].config(text="❓")
            c2["button"].config(text="❓")
            # Switch turn
            self.current_player = 2 if self.current_player == 1 else 1

        self.first_card = None
        self.second_card = None

        if self.matches_found == 8:
            self.win_message()
        else:
            self.update_status()

    def update_status(self):
        self.status_label.config(text=f"Player {self.current_player}'s turn")
        self.score_label.config(text=self.get_score_text())

    def win_message(self):
        for row in self.buttons:
            for card in row:
                card["button"].config(state="disabled")
        winner = (
            "Tie!"
            if self.scores[1] == self.scores[2]
            else f"Player {1 if self.scores[1] > self.scores[2] else 2} wins!"
        )
        win_label = tk.Label(self.root, text=f"🎉 {winner} 🎉", font=("Arial", 18))
        win_label.grid(row=6, column=0, columnspan=4, pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    game = MemoryGame(root)
    root.mainloop()
