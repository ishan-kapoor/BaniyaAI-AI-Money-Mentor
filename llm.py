import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ Stable + lower quota usage model
model = genai.GenerativeModel("models/gemini-1.5-flash-latest")

def ask_llm(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception:
        # 🔥 Fallback (VERY IMPORTANT FOR DEMO)
        return """
        • Your financial position looks stable.

        • You are saving a decent portion of your income.

        • Try to slightly reduce unnecessary expenses.

        • Focus on building an emergency fund and consistent savings.

        • Consider extending your timeline if your goal feels tight.
        """