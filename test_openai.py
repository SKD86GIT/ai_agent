from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

try:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": "Say OK"}],
        max_tokens=5
    )
    print("✅ OpenAI working:", response.choices[0].message.content)
except Exception as e:
    print("❌ OpenAI error:", e)
