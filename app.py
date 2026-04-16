import streamlit as st

st.title("AI Mock Interview System")

questions = [
    "Tell me about yourself",
    "What are your strengths?",
    "Why should we hire you?"
]

# initialize
if "index" not in st.session_state:
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.answer = ""

def check_answer(answer):
    if "hardworking" in answer.lower() or "team" in answer.lower():
        return True
    return False

if st.session_state.index < len(questions):
    st.write(questions[st.session_state.index])

    st.session_state.answer = st.text_input("Your answer:")

    if st.button("Next"):
        if check_answer(st.session_state.answer):
            st.success("Good answer 👍")
            st.session_state.score += 1
        else:
            st.warning("Try to improve your answer")

        st.session_state.index += 1
        st.session_state.answer = ""

else:
    st.write("Interview Completed 🎉")
    st.write("Score:", st.session_state.score, "/", len(questions))