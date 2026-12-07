print("TEST STARTED")
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

print("ENV FILE LOADED")

api_key = os.getenv("GROQ_API_KEY")
print("API key detected:", bool(api_key))

if not api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")
print("Connecting to Groq...")
client = Groq(api_key=api_key)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "user",
            "content": "Reply with exactly: Groq API connection successful."
        }
    ],
    temperature=0,
    max_tokens=200
)

print("Response received!")

print("Finish reason:", response.choices[0].finish_reason)
print("AI response:", repr(response.choices[0].message.content))