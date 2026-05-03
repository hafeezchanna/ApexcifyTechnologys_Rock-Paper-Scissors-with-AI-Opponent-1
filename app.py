import streamlit as st
import random

# -------------------- INIT SESSION -------------------- #
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
    st.session_state.ai_score = 0
    st.session_state.user_history = {"rock": 0, "paper": 0, "scissors": 0}
    st.session_state.last_user = ""
    st.session_state.last_ai = ""
    st.session_state.result = ""

choices = ["rock", "paper", "scissors"]

# -------------------- AI LOGIC -------------------- #
def ai_choice():
    history = st.session_state.user_history
    
    if sum(history.values()) == 0:
        return random.choice(choices)

    predicted_user = max(history, key=history.get)

    if predicted_user == "rock":
        return "paper"
    elif predicted_user == "paper":
        return "scissors"
    else:
        return "rock"

# -------------------- GAME LOGIC -------------------- #
def get_winner(user, ai):
    if user == ai:
        return "Draw!"
    elif (user == "rock" and ai == "scissors") or \
         (user == "paper" and ai == "rock") or \
         (user == "scissors" and ai == "paper"):
        st.session_state.user_score += 1
        return "You Win!"
    else:
        st.session_state.ai_score += 1
        return "AI Wins!"

def play(user_choice):
    st.session_state.user_history[user_choice] += 1

    ai = ai_choice()
    result = get_winner(user_choice, ai)

    st.session_state.last_user = user_choice
    st.session_state.last_ai = ai
    st.session_state.result = result

# -------------------- UI -------------------- #
st.set_page_config(page_title="RPS AI Game", layout="centered")

st.title("🎮 Rock–Paper–Scissors AI")
st.write("Play against an AI that learns your moves!")

# Buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("🪨 Rock"):
        play("rock")

with col2:
    if st.button("📄 Paper"):
        play("paper")

with col3:
    if st.button("✂️ Scissors"):
        play("scissors")

st.markdown("---")

# Display results
st.subheader("📊 Game Status")

st.write(f"**You chose:** {st.session_state.last_user}")
st.write(f"**AI chose:** {st.session_state.last_ai}")
st.write(f"**Result:** {st.session_state.result}")

st.markdown("### 🏆 Score")
st.write(f"You: {st.session_state.user_score} | AI: {st.session_state.ai_score}")

# Show learning
st.markdown("### 🧠 AI Learning (Your Pattern)")
st.write(st.session_state.user_history)

# Reset button
if st.button("🔄 Reset Game"):
    st.session_state.user_score = 0
    st.session_state.ai_score = 0
    st.session_state.user_history = {"rock": 0, "paper": 0, "scissors": 0}
    st.session_state.last_user = ""
    st.session_state.last_ai = ""
    st.session_state.result = ""
    st.success("Game Reset!")