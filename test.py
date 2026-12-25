import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()
client = SarvamAI(api_subscription_key=os.getenv("SARVAM_API_KEY"))

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "system", "content": "You are a warm, supportive viva examiner."},
        {"role": "user", "content": "Hi, I'm a 1st-year student practicing for a Python viva."}
    ]
)

print(response.choices[0].message.content)
