i

🎙️ Homie — AI Viva & Interview Practice Buddy

Homie is a AI Assisted Interview and Viva practice coach built for students who freeze up during college vivas, oral exams, and technical interviews. Instead of only judging what you say, Homie listens to how you speak—tracking nervous rushing, filler words, and factual accuracy in a warm, low-pressure conversation. It interviews you in a low pressure environment and asks 3 questions before summarizing a Final Report highlighting: • Your Strong Points 
• Areas to improve • A motivating closing note



✨ Key Features

• Dual Practice Modes: Switch between College/School Viva and Job/Internship Interview 

• Real-Time Speech Pacing (analyzer.py): Calculates Words per 15 seconds (to catch sudden nervous rushing), Words Per Minute (WPM), and Filler Word Count (um, uh, basically, like, etc.).

• Verbatim Voice Transcription (Saaras): Captures exact spoken transcripts without scrubbing out hesitations or filler words.

• Supportive AI Evaluation & Follow-Ups (Sarvam 105B): Gently verifies factual accuracy, explains missing concepts in simple words, and asks relevant follow-up questions.

• Natural Indian-English Voice & Interactive Avatar (Bulbul): Speaks questions aloud automatically with a custom SVG suit-and-tie interviewer avatar.

• 3-Question Final Report Card: Wraps up every session with an encouraging 3-bullet summary highlighting strengths, one gentle tip, and a motivating closing note.


🛠️ Sarvam AI Stack Used

1. Sarvam 105B (sarvam-105b-conversations): Generates tailored viva/interview questions, checks factual correctness, and writes the Final Report Card.

2. Saaras (saaras:v4): Transcribes recorded user audio in verbatim mode to preserve filler words for speech analysis.

3. Bulbul (bulbul:v4-flash): Converts Homie's responses into natural Indian-English speech (24kHz WAV). The voice assistant is specifically designed to mimic the speaking tone and persona of an interviewer.

📂 Project Structure

AI-Assisted-Interview-Assistant/
├── app.py              # Streamlit UI, audio loop, SVG avatar & session state
├── sarvam_helpers.py   # Sarvam SDK wrappers (LLM, STT, TTS)
├── analyzer.py         # Custom WPM, 15-sec pace, and filler word analyzer
├── requirements.txt    # Python dependencies
└── .gitignore          # Excludes .env, __pycache__, and temporary .wav files
