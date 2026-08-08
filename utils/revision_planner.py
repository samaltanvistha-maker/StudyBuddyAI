from utils.ai_helper import ask_ai


def generate_revision_plan(text):
    prompt = f"""
You are an expert academic study planner.

Create a 7-day revision plan based on the following study notes.

Use this format:

# 7-Day Revision Plan

## Day 1
**Topics:**
- Topic 1
- Topic 2

**Tasks:**
- Study important concepts
- Make short notes
- Practice questions

## Day 2
...

Continue until Day 7.

At the end include:

## Final Revision Tips
- Tip 1
- Tip 2
- Tip 3

Requirements:
- Divide the topics logically across 7 days.
- Start with fundamental concepts.
- Include revision and practice.
- Keep the workload realistic.
- Base the plan only on the uploaded notes.

STUDY NOTES:
{text}

Create the revision plan now.
"""

    return ask_ai(prompt)