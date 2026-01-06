import os
from google import genai

# Read API key from environment variable
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Say OK"
)

print(response.text)
