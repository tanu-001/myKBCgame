import streamlit as st

# --- Data Structure ---
questions = {
    "this is - q1":1, "this is - q2":2, "this is - q3":3, "this is - q4":4, #level1
    "this is - q5":2, "this is - q6":4, "this is - q7":3, "this is - q8":1, #level2
    "this is - q9":1, "this is - q10":4,"this is - q11":2,                  #level3
    "this is - q12":3,"this is - q13":1,                                    #level4
    "this is - q14":4                                                       #level5
}

options = {
    "q1":{1:"a1", 2:"b1", 3:"c1", 4:"d1"},
    "q2":{1:"a2", 2:"b2", 3:"c2", 4:"d2"},
    "q3":{1:"a3", 2:"b3", 3:"c3", 4:"d3"},
    "q4":{1:"a4", 2:"b4", 3:"c4", 4:"d4"},
    "q5":{1:"a5", 2:"b5", 3:"c5", 4:"d5"},
    "q6":{1:"a6", 2:"b6", 3:"c6", 4:"d6"},
    "q7":{1:"a7", 2:"b7", 3:"c7", 4:"d7"},
    "q8":{1:"a8", 2:"b8", 3:"c8", 4:"d8"},
    "q9":{1:"a9", 2:"b9", 3:"c9", 4:"d9"},
    "q10":{1:"a10",2:"b10",3:"c10",4:"d10"},
    "q11":{1:"a11",2:"b11",3:"c11",4:"d11"},
    "q12":{1:"a12",2:"b12",3:"c12",4:"d12"},
    "q13":{1:"a13",2:"b13",3:"c13",4:"d13"},
    "q14":{1:"a14",2:"b14",3:"c14",4:"d14"},
}

level_boundaries = [4, 8, 11, 13, 14] # Indices where levels end
questions_list = list(questions.keys())

# --- Session State Initialization ---
# This ensures variables are kept across button clicks
if 'index' not in st.session_state:
    st.session_state.index = 0
    st.session_state.money = 0
    st.session_state.level_money = 0
    st.session_state.game_over = False
    st.session_state.message = ""

# --- Helper Functions ---
def check_answer(user_choice, correct_choice):
    if user_choice == correct_choice:
        st.session_state.money += 100
        st.session_state.message = f"✅ Correct! You earned Rs {st.session_state.money}"
        st.session_state.index += 1
        
        # Check level completion
        if st.session_state.index in level_boundaries:
            st.session_state.level_money = st.session_state.money
            current_level = level_boundaries.index(st.session_state.index) + 1
            st.session_state.message += f" | 🎉 Level {current_level} finished! Safe amount: Rs {st.session_state.level_money}"
    else:
        st.session_state.money = st.session_state.level_money
        st.session_state.message = f"❌ Wrong answer! You drop back to Rs {st.session_state.level_money}."
        st.session_state.game_over = True

def restart_game():
    st.session_state.index = 0
    st.session_state.money = 0
    st.session_state.level_money = 0
    st.session_state.game_over = False
    st.session_state.message = ""

# --- UI Rendering ---
st.title("💸 Python KBC")

# Display status messages
if st.session_state.message:
    st.info(st.session_state.message)

# Game Over Screen
if st.session_state.game_over:
    st.error(f"GAME OVER. You take home Rs {st.session_state.money}")
    st.button("Play Again", on_click=restart_game)
    st.stop() # Halts rendering of the rest of the app

# Victory Screen
if st.session_state.index >= len(questions_list):
    st.success(f"CONGRATULATIONS!!! You completed all levels. You take home Rs {st.session_state.money}")
    st.balloons()
    st.button("Play Again", on_click=restart_game)
    st.stop()

# Load Current Question
current_q_text = questions_list[st.session_state.index]
correct_ans = questions[current_q_text]
# Extract "q1" from "this is - q1"
q_key = current_q_text.split("-")[1].strip() 
current_options = options[q_key]

# Calculate current level for display
current_level = 1
for i, boundary in enumerate(level_boundaries):
    if st.session_state.index < boundary:
        current_level = i + 1
        break

st.subheader(f"Level {current_level} | Question {st.session_state.index + 1}")
st.write(f"**{current_q_text}**")

# Layout options in a 2x2 grid
col1, col2 = st.columns(2)
with col1:
    st.button(f"A: {current_options[1]}", on_click=check_answer, args=(1, correct_ans), use_container_width=True)
    st.button(f"C: {current_options[3]}", on_click=check_answer, args=(3, correct_ans), use_container_width=True)
with col2:
    st.button(f"B: {current_options[2]}", on_click=check_answer, args=(2, correct_ans), use_container_width=True)
    st.button(f"D: {current_options[4]}", on_click=check_answer, args=(4, correct_ans), use_container_width=True)