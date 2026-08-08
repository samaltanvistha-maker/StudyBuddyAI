from utils.ai_helper import ask_ai


def generate_summary(text):
    prompt = f"""
You are an expert study assistant.

Read the following study notes and create a clear exam-oriented summary.

Requirements:
- Use clear headings.
- Explain the important concepts.
- Use bullet points where appropriate.
- Include important definitions, facts, formulas, and examples.
- Do not add information that is not present in the notes.
- Make it easy for a college student to study.

STUDY NOTES:
{text}

Create the summary now.
"""

    return ask_ai(prompt)