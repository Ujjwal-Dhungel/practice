
import streamlit as st
import random

st.set_page_config(page_title="Rock Paper Scissors", page_icon="🎮")

st.title("Rock Paper Scissors Game")
st.write("Choose your move and play against the computer!")

items = ["rock", "paper", "scissors"]

# Initialize scores
if "user_score" not in st.session_state:
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.attempt = 0
    st.session_state.result = ""

st.subheader("Choose your option")

user_choice = st.radio(
    "Your choice:",
    ["rock", "paper", "scissors"],
    horizontal=True
)

if st.button("Play"):
    if st.session_state.attempt < 5:
        computer_choice = random.choice(items)
        st.session_state.attempt += 1

        st.write(f"Your choice: **{user_choice}**")
        st.write(f"Computer choice: **{computer_choice}**")

        if user_choice == computer_choice:
            st.session_state.result = "It's a Draw!"

        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or (user_choice == "paper" and computer_choice == "rock")
            or (user_choice == "scissors" and computer_choice == "paper")
        ):
            st.session_state.user_score += 1
            st.session_state.result = "You Win!"

        else:
            st.session_state.computer_score += 1
            st.session_state.result = "Computer Wins!"

        st.subheader(st.session_state.result)

    else:
        st.warning("Game Over! You have completed 5 rounds.")

st.write("---")

st.subheader("Scoreboard")

col1, col2 = st.columns(2)

col1.metric("Your Score", st.session_state.user_score)
col2.metric("Computer Score", st.session_state.computer_score)

st.write(f"Rounds played: {st.session_state.attempt}/5")

if st.session_state.attempt == 5:
    st.success("Game Over!")

if st.button("Restart Game"):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.attempt = 0
    st.session_state.result = ""
    st.rerun()

