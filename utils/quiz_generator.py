from utils.ai_helper import ask_ai


def generate_quiz(text):
    prompt = f"""
You are an expert college examination quiz generator.

Create a quiz from the following study notes.

Generate 10 multiple-choice questions.

For every question use exactly this format:

### Question 1
Question text

A. Option A
B. Option B
C. Option C
D. Option D

**Answer:** B

**Explanation:** Brief explanation of why the answer is correct.

Requirements:
- Questions must be based only on the provided notes.
- Include easy, medium, and difficult questions.
- Avoid duplicate questions.
- Make the options realistic.
- Clearly show the correct answer.

STUDY NOTES:
{text}

Generate the quiz now.
"""

    return ask_ai(prompt)