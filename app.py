import wave
import streamlit as st
from analyzer import analyze_speech
from sarvam_helpers import ask_homie, transcribe_audio, speak_text
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_question" not in st.session_state:
    st.session_state.current_question = ""
if "question_audio" not in st.session_state:
    st.session_state.question_audio = None

title = st.title("Homie - Your AI Viva & Interview Practice Buddy")
mode = st.radio("Select Practice Mode:", ["College/School Viva","Job/Internship Interview"], horizontal=True)
topic = st.text_input("Topic or subject for your viva or interview practice:", key="topic_input")
background = st.text_input("Your Background:", key="background_input")
if st.button("Start Practice"):
    if topic and background:
        st.session_state.messages = [
            {
                "role": "system",
                "content": (
                    f"You are Homie, a warm, supportive {mode} coach."
                    "Ask one short ,clear question at a time based on student's background and topic"
                    "When the student answers, 1) Gently Verify if their answer is factually correct, partially correct or incorrect. and briefly explain any wrong concept in simple words"
                    "Try to mimic the style and thinking of a real viva examiner or interviewer"
                    "Keep your tone encouraging, conversational and concise (under 3 Sentences)"
                )
            },
            {
                "role": "user",
                "content" : f"Topic: {topic}. Background: {background}. Please ask me the first question."
            }
        ]
        with st.spinner("Homie is preparing your first question..."):
            q1 = ask_homie(st.session_state.messages)
            st.session_state.messages.append({"role": "assistant", "content": q1})
            st.session_state.current_question = q1
            st.session_state.question_audio = speak_text(q1)
    else:
        st.warning("Please enter both topic and background first!")

if st.session_state.current_question:
    st.subheader("Homie asks:")
    st.write(st.session_state.current_question)
    if st.session_state.question_audio:
        st.audio(st.session_state.question_audio, format="audio/wav", autoplay=True)
        
