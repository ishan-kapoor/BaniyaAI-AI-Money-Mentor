import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
# If you get a "model not found" error, open Google AI Studio and copy a current model name here.
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

FALLBACK_TEXT = """⚠️ AI service unavailable. Showing a general summary instead.

• Your financial position looks stable.
• Keep saving a steady portion of your income.
• Try to reduce unnecessary expenses.
• Focus on building an emergency fund and consistent savings.
• Consider extending your timeline if your goal feels tight.
"""

_client = genai.Client(api_key=API_KEY) if API_KEY else None


def ask_llm(prompt: str) -> str:
    """Return the model's answer, or a clearly labelled fallback if the call fails."""
    if _client is None:
        print("[llm] GEMINI_API_KEY is not set")
        return FALLBACK_TEXT
    try:
        response = _client.models.generate_content(model=MODEL, contents=prompt)
        return response.text or FALLBACK_TEXT
    except Exception as e:
        print(f"[llm] Gemini call failed: {e}")
        return FALLBACK_TEXT
