import tkinter as tk
import random

# -------------------- GAME SETUP -------------------- #
choices = ["rock", "paper", "scissors"]

user_score = 0
ai_score = 0

user_history = {
    "rock": 0,
    "paper": 0,
    "scissors": 0
}

# -------------------- AI LOGIC -------------------- #
def ai_choice():
    if sum(user_history.values()) == 0:
        return random.choice(choices)

    predicted_user = max(user_history, key=user_history.get)

    if predicted_user == "rock":
        return "paper"
    elif predicted_user == "paper":
        return "scissors"
    else:
        return "rock"

# -------------------- GAME LOGIC -------------------- #
def get_winner(user, computer):
    global user_score, ai_score

    if user == computer:
        return "Draw!"

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        user_score += 1
        return "You Win!"

    else:
        ai_score += 1
        return "AI Wins!"

def play(user_choice):
    # Update user history
    user_history[user_choice] += 1

    computer_choice = ai_choice()
    result = get_winner(user_choice, computer_choice)

    # Update UI
    user_label.config(text=f"You chose: {user_choice}")
    ai_label.config(text=f"AI chose: {computer_choice}")
    result_label.config(text=result)

    score_label.config(text=f"Score → You: {user_score} | AI: {ai_score}")

# -------------------- UI DESIGN -------------------- #
root = tk.Tk()
root.title("Rock-Paper-Scissors AI")
root.geometry("400x400")
root.configure(bg="#1e1e2f")

title = tk.Label(root, text="🎮 Rock-Paper-Scissors", font=("Arial", 16, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=10)

user_label = tk.Label(root, text="You chose: ", font=("Arial", 12), bg="#1e1e2f", fg="white")
user_label.pack()

ai_label = tk.Label(root, text="AI chose: ", font=("Arial", 12), bg="#1e1e2f", fg="white")
ai_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#1e1e2f", fg="yellow")
result_label.pack(pady=10)

score_label = tk.Label(root, text="Score → You: 0 | AI: 0", font=("Arial", 12), bg="#1e1e2f", fg="lightgreen")
score_label.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#1e1e2f")
btn_frame.pack(pady=20)

rock_btn = tk.Button(btn_frame, text="🪨 Rock", width=10, command=lambda: play("rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(btn_frame, text="📄 Paper", width=10, command=lambda: play("paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(btn_frame, text="✂️ Scissors", width=10, command=lambda: play("scissors"))
scissors_btn.grid(row=0, column=2, padx=5)

# Exit Button
exit_btn = tk.Button(root, text="Exit", command=root.quit, bg="red", fg="white")
exit_btn.pack(pady=10)

# -------------------- RUN APP -------------------- #
root.mainloop()