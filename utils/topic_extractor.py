from utils.ai_helper import ask_ai


def extract_topics(text):
    prompt = f"""
You are a study assistant.

Analyze the following study notes and identify the important topics.

Return the result in this format:

1. Topic Name
   - Short explanation

2. Topic Name
   - Short explanation

3. Topic Name
   - Short explanation

Requirements:
- Identify the major topics and subtopics.
- Keep the explanations simple.
- Arrange topics logically.
- Do not invent topics that are not present in the notes.

STUDY NOTES:
{text}

Extract the important topics now.
"""

    return ask_ai(prompt)