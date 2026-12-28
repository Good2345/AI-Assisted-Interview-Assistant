import wave
import base64
import time
import streamlit as st
from analyzer import analyze_speech
from sarvam_helpers import ask_homie, transcribe_audio, speak_text
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_question" not in st.session_state:
    st.session_state.current_question = ""
if "question_audio" not in st.session_state:
    st.session_state.question_audio = None
if "q_count" not in st.session_state:
    st.session_state.q_count = 0
if "last transcript" not in st.session_state:
    st.session_state.last_transcript = ""
if "last_metrics" not in st.session_state:
    st.session_state.last_metrics = None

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
            st.session_state.q_count += 1
    else:
        st.warning("Please enter both topic and background first!")

if st.session_state.current_question:
    st.subheader("Homie asks:")
    st.write(st.session_state.current_question)
    if st.session_state.question_audio:
       st.audio(
           st.session_state.question_audio,
           format="audio/wav",
           autoplay= True,
          
         )
audio_answer =   st.audio_input("Record your answer" , key =f"mic_{st.session_state.q_count}")
if audio_answer is not None and st.button("Submit Answer"):
    with st.spinner("Homie is analyzing your answer..."):
        with open("user_answer.wav", "wb") as f:
            f.write(audio_answer.getvalue())
        with wave.open("user_answer.wav", "rb") as wf:
            duration = wf.getnframes()/ float(wf.getframerate())
        transcript = transcribe_audio("user_answer.wav")
        metrics = analyze_speech(transcript,duration)

        time.sleep(2.5)
        st.session_state.last_transcript = transcript
        st.session_state.last_metrics = metrics
        st.session_state.messages.append({"role": "user", "content": transcript})
        if st.session_state.q_count >=3:
            st.session_state.messages.append({
                "role":"user",
                "content":"That was my 3rd answer. Give me a warm, encoouraging 3-bullet Final Report Card Covering what i did well, one gentle tip to improve."
            })
        next_reply = ask_homie(st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": next_reply})
        st.session_state.current_question = next_reply
        st.session_state.question_audio = speak_text(next_reply)
        st.session_state.q_count += 1
        st.rerun()
if st.session_state.last_metrics:
    st.divider()
    st.write("**What Homie heard.....**",st.session_state.last_transcript or "(No speech detected- try speaking again)")
    col1, col2, col3 = st.columns(3)
    col1.metric("Words per 15s", st.session_state.last_metrics["words_per_15s"],st.session_state.last_metrics["pace_label"])
    col2.metric("Speed(Words per Minute)", st.session_state.last_metrics["wpm"])
    col3.metric("Filler Words Count", st.session_state.last_metrics["filler_count"])
if st.session_state.q_count >=3:
    st.ask_homie({"role": "assistant","content":"warm 3-bullet Final report card"})
if st.button("Practice another Topic"):
    st.session_state.clear()
    st.rerun()       