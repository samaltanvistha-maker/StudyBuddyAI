from utils.ai_helper import ask_ai


def generate_flashcards(text):
    prompt = f"""
You are an expert study assistant.

Create 10 useful flashcards from the following study notes.

Use exactly this format:

### Flashcard 1

**Question:** What is ...?

**Answer:** ...

### Flashcard 2

**Question:** What is ...?

**Answer:** ...

Requirements:
- Focus on important exam concepts.
- Keep questions short.
- Keep answers clear and accurate.
- Include definitions, concepts, facts, formulas, and examples where appropriate.
- Do not invent information.

STUDY NOTES:
{text}

Generate the flashcards now.
"""

    return ask_ai(prompt)