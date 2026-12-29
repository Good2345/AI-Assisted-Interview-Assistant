import os
import base64
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()
client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

def ask_homie(messages):
    response = client.chat.completions(
        model="sarvam-105b-conversations",
        messages=messages
    )
    return response.choices[0].message.content
def transcribe_audio(audio_file_path):
    with open(audio_file_path, "rb") as audio_file:
        response = client.speech_to_text.transcribe(file=("user_answer.wav", audio_file, "audio/wav"), model="saaras:v3", mode="verbatim", language_code ="en-IN")
        return response.transcript
def speak_text(text):
   response = client.text_to_speech.convert(text=text,language_code= "en-IN", speaker="kalpit_en_edtech",model="bulbul:v4-flash",pace = 0.95,speech_sample_rate = 24000,output_audio_codec ="wav")
   return base64.b64decode(response.audios[0]) 





    