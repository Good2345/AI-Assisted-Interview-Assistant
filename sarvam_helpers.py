import os
import base64
from urllib import response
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
        response = client.speech_to_text.transcribe(file=audio_file, model="saaras:v4", mode="verbatim")
        return response.transcript
def speak_text(text):
   response = client.text_to_speech.convert(text=text,language_code= "en-IN", speaker="simran_en_conversation",model="bulbul:v4-flash",speech_sample_rate = 24000,output_audio_codec ="wav")
   return base64.b64decode(response.audios[0]) 


if __name__ == "__main__":
    audio_bytes = speak_text("Hey! I'm homie, ready to practice for your viva?")
    with open("hello.wav", "wb") as f:
        f.write(audio_bytes)
        print("Saved hello.wav")



    