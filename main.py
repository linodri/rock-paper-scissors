import tkinter as tk
import random

window = tk.Tk()
window.title("Rock Paper Scissors SHOOT!")
window.geometry("400x400")
window.configure(bg="#1e1e2e")

Result = tk.StringVar()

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

result_entry = tk.Entry(
    window,
    textvariable=Result,
    font=("Arial", 12),
    justify="center",
    width=35,
    state="readonly",
)
result_entry.pack(pady=10)

options = ["rock", "paper", "scissors"]
comp_pick = random.choice(options)


def play():
    global comp_pick
    user_pick = user_input.get().strip().lower()
    comp_pick = random.choice(options)

    if user_pick not in options:
        Result.set("Please type rock, paper, or scissors")
    elif user_pick == comp_pick:
        Result.set(f"Computer chose {comp_pick}. It's a tie!")
    elif (
        (user_pick == "rock" and comp_pick == "scissors")
        or (user_pick == "paper" and comp_pick == "rock")
        or (user_pick == "scissors" and comp_pick == "paper")
    ):
        Result.set(f"Computer chose {comp_pick}. You win!")
    else:
        Result.set(f"Computer chose {comp_pick}. You lose!")


def Reset():
    global comp_pick
    user_input.delete(0, tk.END)
    Result.set("")
    comp_pick = random.choice(options)


def Exit():
    window.destroy()


button_frame = tk.Frame(window, bg="#1e1e2e")
button_frame.pack(pady=20)

play_button = tk.Button(
    button_frame, text="PLAY", font=("Arial", 12, "bold"), width=8, command=play
)
play_button.pack(side="left", padx=5)

reset_button = tk.Button(
    button_frame, text="RESET", font=("Arial", 12, "bold"), width=8, command=Reset
)
reset_button.pack(side="left", padx=5)

exit_button = tk.Button(
    button_frame, text="EXIT", font=("Arial", 12, "bold"), width=8, command=Exit
)
exit_button.pack(side="left", padx=5)

window.mainloop()
