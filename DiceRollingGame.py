import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
from threading import Thread


class UltimateDiceGame:
    def __init__(self, root):
        self.root = root
        self.root.title("ULTIMATE DICE GAME")
        self.root.geometry("900x650")
        self.root.configure(bg="#050505")
        self.root.resizable(False, False)

        self.dice_faces = {
            1: "⚀",
            2: "⚁",
            3: "⚂",
            4: "⚃",
            5: "⚄",
            6: "⚅"
        }

        self.player_score = 0
        self.computer_score = 0

        self.create_ui()

    # ---------------- UI ---------------- #
    def create_ui(self):

        # Header
        title = tk.Label(
            self.root,
            text="🎲 ULTIMATE DICE GAME 🎲",
            font=("Orbitron", 28, "bold"),
            fg="#00ffe5",
            bg="#050505"
        )
        title.pack(pady=20)

        # Mode Selection
        mode_frame = tk.Frame(self.root, bg="#050505")
        mode_frame.pack()

        tk.Label(
            mode_frame,
            text="Select Game Mode:",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#050505"
        ).grid(row=0, column=0, padx=10)

        self.mode = tk.StringVar(value="double")

        modes = [
            ("Single Dice", "single"),
            ("Double Dice", "double"),
            ("2 Players", "players"),
            ("Player vs Computer", "computer")
        ]

        col = 1
        for text, value in modes:
            rb = tk.Radiobutton(
                mode_frame,
                text=text,
                variable=self.mode,
                value=value,
                font=("Arial", 11),
                fg="white",
                bg="#050505",
                activebackground="#050505",
                activeforeground="#00ffe5",
                selectcolor="#111111"
            )
            rb.grid(row=0, column=col, padx=10)
            col += 1

        # Dice Display
        self.dice_frame = tk.Frame(self.root, bg="#050505")
        self.dice_frame.pack(pady=40)

        self.dice1 = tk.Label(
            self.dice_frame,
            text="⚀",
            font=("Arial", 130),
            fg="white",
            bg="#050505"
        )
        self.dice1.grid(row=0, column=0, padx=40)

        self.dice2 = tk.Label(
            self.dice_frame,
            text="⚀",
            font=("Arial", 130),
            fg="white",
            bg="#050505"
        )
        self.dice2.grid(row=0, column=1, padx=40)

        # Result Text
        self.result = tk.Label(
            self.root,
            text="Click Roll Dice To Start",
            font=("Arial", 18, "bold"),
            fg="#ffd500",
            bg="#050505"
        )
        self.result.pack(pady=15)

        # Scoreboard
        self.scoreboard = tk.Label(
            self.root,
            text="Player: 0     Computer: 0",
            font=("Consolas", 16, "bold"),
            fg="#00ffe5",
            bg="#050505"
        )
        self.scoreboard.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(self.root, bg="#050505")
        btn_frame.pack(pady=30)

        self.roll_btn = tk.Button(
            btn_frame,
            text="🎲 ROLL DICE",
            command=self.start_roll_animation,
            font=("Arial", 16, "bold"),
            bg="#00ffe5",
            fg="black",
            padx=25,
            pady=12,
            relief="flat",
            cursor="hand2"
        )
        self.roll_btn.grid(row=0, column=0, padx=20)

        self.reset_btn = tk.Button(
            btn_frame,
            text="🔄 RESET",
            command=self.reset_game,
            font=("Arial", 16, "bold"),
            bg="#ff4d6d",
            fg="white",
            padx=25,
            pady=12,
            relief="flat",
            cursor="hand2"
        )
        self.reset_btn.grid(row=0, column=1, padx=20)

        self.exit_btn = tk.Button(
            btn_frame,
            text="❌ EXIT",
            command=self.exit_game,
            font=("Arial", 16, "bold"),
            bg="#222222",
            fg="white",
            padx=25,
            pady=12,
            relief="flat",
            cursor="hand2"
        )
        self.exit_btn.grid(row=0, column=2, padx=20)

        # Footer
        footer = tk.Label(
            self.root,
            text="Professional GUI Dice Simulator • Python Tkinter",
            font=("Arial", 10),
            fg="gray",
            bg="#050505"
        )
        footer.pack(side="bottom", pady=10)

    # ---------------- Dice Animation ---------------- #
    def animate_dice(self):
        for _ in range(15):
            d1 = random.randint(1, 6)
            d2 = random.randint(1, 6)

            self.dice1.config(text=self.dice_faces[d1])
            self.dice2.config(text=self.dice_faces[d2])

            self.root.update()
            time.sleep(0.08)

        self.final_roll()

    def start_roll_animation(self):
        Thread(target=self.animate_dice).start()

    # ---------------- Final Roll Logic ---------------- #
    def final_roll(self):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)

        self.dice1.config(text=self.dice_faces[d1])
        self.dice2.config(text=self.dice_faces[d2])

        total = d1 + d2
        mode = self.mode.get()

        if mode == "single":
            self.result.config(
                text=f"Single Dice Result: {d1}",
                fg="#00ff99"
            )

        elif mode == "double":
            self.result.config(
                text=f"Dice Total: {total}",
                fg="#00ff99"
            )

        elif mode == "players":
            winner = "Player 1 Wins!" if d1 > d2 else \
                     "Player 2 Wins!" if d2 > d1 else \
                     "It's a Tie!"

            self.result.config(
                text=f"P1: {d1}   P2: {d2}   ➜ {winner}",
                fg="#00ff99"
            )

        elif mode == "computer":

            player = d1
            computer = d2

            if player > computer:
                self.player_score += 1
                status = "🔥 Player Wins!"
            elif computer > player:
                self.computer_score += 1
                status = "💻 Computer Wins!"
            else:
                status = "🤝 Tie Match!"

            self.scoreboard.config(
                text=f"Player: {self.player_score}     Computer: {self.computer_score}"
            )

            self.result.config(
                text=f"Player: {player}  Computer: {computer}   ➜ {status}",
                fg="#00ff99"
            )

    # ---------------- Reset ---------------- #
    def reset_game(self):

        self.player_score = 0
        self.computer_score = 0

        self.scoreboard.config(
            text="Player: 0     Computer: 0"
        )

        self.dice1.config(text="⚀")
        self.dice2.config(text="⚀")

        self.result.config(
            text="Game Reset Successfully",
            fg="#ffd500"
        )

    # ---------------- Exit ---------------- #
    def exit_game(self):

        answer = messagebox.askyesno(
            "Exit Game",
            "Are you sure you want to exit?"
        )

        if answer:
            self.root.destroy()


# ---------------- Main ---------------- #
if __name__ == "__main__":

    root = tk.Tk()

    app = UltimateDiceGame(root)

    root.mainloop()