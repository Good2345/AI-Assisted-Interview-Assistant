import wave
import base64
import time
import streamlit as st
from analyzer import analyze_speech
from sarvam_helpers import ask_homie, transcribe_audio, speak_text
def homie_avatar(mood="asking"):
    if mood == "asking":
        face = '<path d="M36 31 Q42 28 48 31 M52 31 Q58 28 64 31" stroke="#1F2937" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="42" cy="41" r="2.5" fill="#1F2937"/><circle cx="58" cy="41" r="2.5" fill="#1F2937"/><path d="M43 52 Q50 58 57 52" stroke="#1F2937" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    else:
        face = '<path d="M36 32 L47 32 M53 27 Q58 24 64 28" stroke="#1F2937" stroke-width="2.5" fill="none" stroke-linecap="round"/><circle cx="44" cy="39" r="2.5" fill="#1F2937"/><circle cx="60" cy="39" r="2.5" fill="#1F2937"/><circle cx="50" cy="54" r="2.5" fill="#1F2937"/><circle cx="80" cy="24" r="2.5" fill="#64748B"/><circle cx="86" cy="18" r="4" fill="#64748B"/><circle cx="93" cy="11" r="5.5" fill="#64748B"/>'
    return f'<svg width="72" height="72" viewBox="0 0 100 100" xmlns="http://w3.org"><circle cx="50" cy="50" r="48" fill="#E8F0FE"/><path d="M20 95 C20 72, 80 72, 80 95 Z" fill="#1E293B"/><polygon points="44,73 56,73 50,86" fill="#FFFFFF"/><polygon points="48,74 52,74 54,93 50,96 46,93" fill="#EF4444"/><circle cx="50" cy="43" r="21" fill="#FDBA74"/><path d="M29 40 C29 20, 71 20, 71 40 C66 28, 34 28, 29 40 Z" fill="#1F2937"/>{face}</svg>'

if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_question" not in st.session_state:
    st.session_state.current_question = ""
if "question_audio" not in st.session_state:
    st.session_state.question_audio = None
if "q_count" not in st.session_state:
    st.session_state.q_count = 0
if "last_transcript" not in st.session_state:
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
    col_avatar, col_text = st.columns([1,6])
    with col_avatar:
        avatar_box = st.empty()
        avatar_box.markdown(homie_avatar("asking"),unsafe_allow_html= True)
    with col_text:
        st.subheader("Homie asks:" if st.session_state.q_count <=3 else "Homie's Final Report Card:")
        st.write(st.session_state.current_question)
    
    if st.session_state.question_audio:
       st.audio(
           st.session_state.question_audio,
           format="audio/wav",
           autoplay= True,
          
         )
audio_answer =   st.audio_input("Record your answer" , key =f"mic_{st.session_state.q_count}")
if audio_answer is not None and st.button("Submit Answer"):
    avatar_box.markdown(homie_avatar("Thinking..."), unsafe_allow_html=True)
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
        spoken_text = transcript.strip() if transcript.strip() else "(The Student stayed silent or could not answer.)"
        if st.session_state.q_count >=3:
            user_msg = (
                f"{spoken_text}\n\n"
                "[Instruction:That was my 3rd and final answer.Give me a warm encouraging" "3-bullet final report card covering what i did well, one gentle tip to improve, ]"
            )
        else:
            user_msg = spoken_text
        st.session_state.messages.append({"role":"user","content":user_msg})   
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

if st.button("Practice another Topic"):
    st.session_state.clear()
    st.rerun()       
