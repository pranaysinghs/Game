import streamlit as st
import random


st.set_page_config(
    page_title="Smart Rock Paper Scissors",
    page_icon="🎮",
    layout="centered"
)


moves = ["rock", "paper", "scissors"]


if "player_history" not in st.session_state:
    st.session_state.player_history = []

if "player_score" not in st.session_state:
    st.session_state.player_score = 0

if "ai_score" not in st.session_state:
    st.session_state.ai_score = 0

if "last_result" not in st.session_state:
    st.session_state.last_result = ""


def get_ai_move(mode):
    if mode == "Easy":
        return random.choice(moves)

    elif mode == "Smart":
        if not st.session_state.player_history:
            return random.choice(moves)

        predicted = max(
            set(st.session_state.player_history),
            key=st.session_state.player_history.count
        )

        counter = {
            "rock": "paper",
            "paper": "scissors",
            "scissors": "rock"
        }

        return counter[predicted]


def decide_winner(player, ai):
    if player == ai:
        return "Draw 🤝"

    if (player == "rock" and ai == "scissors") or \
       (player == "scissors" and ai == "paper") or \
       (player == "paper" and ai == "rock"):

        st.session_state.player_score += 1
        return "Player Wins 🎉"

    st.session_state.ai_score += 1
    return "AI Wins 🤖"


st.title("🎮 Smart Rock–Paper–Scissors")

st.markdown("Play against an AI that can **learn your patterns** 😎")

mode = st.radio("Select AI Difficulty:", ["Easy", "Smart"])

st.markdown("---")
st.markdown("### ✨ Choose Your Move")

col1, col2, col3 = st.columns(3)

player_move = None

with col1:
    if st.button("✊ Rock", use_container_width=True):
        player_move = "rock"

with col2:
    if st.button("✋ Paper", use_container_width=True):
        player_move = "paper"

with col3:
    if st.button("✌ Scissors", use_container_width=True):
        player_move = "scissors"


if player_move:
    ai_move = get_ai_move(mode)
    result = decide_winner(player_move, ai_move)

    st.session_state.player_history.append(player_move)

    st.session_state.last_result = {
        "player": player_move,
        "ai": ai_move,
        "result": result
    }


if st.session_state.last_result:
    res = st.session_state.last_result

    st.markdown("---")
    st.markdown("## 🎯 Round Result")

    st.write(f"**You chose:** {res['player']}")
    st.write(f"**AI chose:** {res['ai']}")

    st.markdown(f"### {res['result']}")


st.markdown("---")
st.markdown("## 🏆 Scoreboard")

score_col1, score_col2 = st.columns(2)

with score_col1:
    st.metric("Player Score", st.session_state.player_score)

with score_col2:
    st.metric("AI Score", st.session_state.ai_score)


with st.expander("📜 Move History"):
    if st.session_state.player_history:
        st.write(st.session_state.player_history)
    else:
        st.write("No moves yet")


st.markdown("---")

if st.button("🔄 Reset Game", use_container_width=True):
    st.session_state.player_history = []
    st.session_state.player_score = 0
    st.session_state.ai_score = 0
    st.session_state.last_result = ""
    st.rerun()
