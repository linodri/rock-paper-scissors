import tkinter as tk
import random

window = tk.Tk()
window.title("Rock Paper Scissors SHOOT!")
window.geometry("400x300")
window.configure(bg="#1e1e2e")

title_label = tk.Label(
    window,
    text="Rock Paper Scissors",
    font=("Arial", 20, "bold"),
    bg="#1e1e2e",
    fg="white",
)
title_label.pack(pady=20)

prompt_label = tk.Label(
    window,
    text="Choose: rock, paper, or scissors",
    font=("Arial", 12),
    bg="#1e1e2e",
    fg="white",
)
prompt_label.pack(pady=10)

user_input = tk.Entry(window, font=("Arial", 14), justify="center")
user_input.pack(pady=10)

options = ["rock", "paper", "scissors"]
comp_pick = random.choice(options)

window.mainloop()
