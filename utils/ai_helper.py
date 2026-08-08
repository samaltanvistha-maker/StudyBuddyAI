import os
from dotenv import load_dotenv
import google.generativeai as genai


# =========================================================
# LOAD ENVIRONMENT VARIABLES
# =========================================================

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(
        "GOOGLE_API_KEY not found. "
        "Please check your .env file."
    )


# =========================================================
# CONFIGURE GEMINI
# =========================================================

genai.configure(api_key=api_key)


# =========================================================
# LOAD GEMINI MODEL
# =========================================================

model = genai.GenerativeModel(
    "gemini-3.6-flash"
)


# =========================================================
# AI FUNCTION
# =========================================================

def ask_ai(prompt):
    """
    Sends a prompt to Gemini and returns the response.

    A character limit is applied to prevent very large
    PDF prompts from exceeding Gemini input limits.
    """

    # Safety limit
    MAX_PROMPT_CHARACTERS = 100000

    if len(prompt) > MAX_PROMPT_CHARACTERS:

        prompt = prompt[:MAX_PROMPT_CHARACTERS]

    try:

        response = model.generate_content(prompt)

        if response is None:
            return "❌ Gemini returned no response."

        if not response.text:
            return "❌ Gemini returned an empty response."

        return response.text

    except Exception as e:

        error_message = str(e)

        # Handle Gemini quota error
        if "429" in error_message or "ResourceExhausted" in error_message:

            return (
                "⚠️ **Gemini API quota exceeded.**\n\n"
                "The request was too large or the current API "
                "quota has been reached.\n\n"
                "Please wait for the quota to reset or use a "
                "smaller PDF/chapter."
            )

        # Other errors
        return f"❌ Gemini API Error:\n\n{error_message}"