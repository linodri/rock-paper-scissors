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

result_label = tk.Label(
    window,
    text="",
    font=("Arial", 12),
    bg="#1e1e2e",
    fg="white",
)
result_label.pack(pady=10)

options = ["rock", "paper", "scissors"]
comp_pick = random.choice(options)


def play():
    global comp_pick
    user_pick = user_input.get().strip().lower()
    comp_pick = random.choice(options)

    if user_pick not in options:
        result_label.config(text="Please type rock, paper, or scissors")
    elif user_pick == comp_pick:
        result_label.config(text=f"Computer chose {comp_pick}. It's a tie!")
    elif (
        (user_pick == "rock" and comp_pick == "scissors")
        or (user_pick == "paper" and comp_pick == "rock")
        or (user_pick == "scissors" and comp_pick == "paper")
    ):
        result_label.config(text=f"Computer chose {comp_pick}. You win!")
    else:
        result_label.config(text=f"Computer chose {comp_pick}. You lose!")


def Reset():
    global comp_pick
    user_input.delete(0, tk.END)
    result_label.config(text="")
    comp_pick = random.choice(options)


def Exit():
    window.destroy()


window.mainloop()
