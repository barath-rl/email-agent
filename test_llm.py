import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

prompt = """
Write a professional email.

User Request:
Tell my manager the project has been completed successfully.

Return:

Subject:
Body:
"""

response = model.generate_content(prompt)

print(response.text)