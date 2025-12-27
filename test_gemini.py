from google import genai
from google.genai import Client
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client()

print("Testing Gemini Connection...")

try:
    # Interaction API requires 'model' and 'input'
    response = client.models.generate_content(
    model="gemini-2.5-flash", contents="Explain how AI works in a few words"
    )

    # The response structure might vary based on the model/endpoint, 
    # but usually, it's strictly text in the result for simple interactions.
    # If using the 'interactions' experimental endpoint, check the specific return type.
    # For safety, let's print the whole result to inspect or specific field if known.
    print("✅ Gemini working. Response:", response) 

except Exception as e:
    print("❌ Gemini error:", e)