from utils.ai_helper import ask_ai


def chat_with_pdf(question, pdf_text):
    """
    Answers the student's question using the uploaded PDF.
    """

    if not question or not question.strip():
        return "Please enter a question."

    if not pdf_text or not pdf_text.strip():
        return "Please upload a PDF first."

    # Limit PDF text separately
    MAX_PDF_CHARACTERS = 80000

    if len(pdf_text) > MAX_PDF_CHARACTERS:
        pdf_text = pdf_text[:MAX_PDF_CHARACTERS]

    # IMPORTANT:
    # Put the student's question BEFORE the PDF.
    # This ensures it is not cut off by the AI safety limit.

    prompt = f"""
You are Study Buddy AI, an academic study assistant.

The student has uploaded study material and is asking you
a question about that material.

STUDENT QUESTION:
{question}

Now answer the student's question using the study material below.

STUDY MATERIAL:
------------------------------
{pdf_text}
------------------------------

IMPORTANT INSTRUCTIONS:

1. Answer the student's question directly.
2. Use the study material as the primary source.
3. Do not invent information.
4. Explain the answer clearly and simply.
5. If the answer is present in the study material, explain it
   using the terminology used in the material.
6. If the answer cannot be found in the study material, say:
   "This information is not available in the uploaded PDF."
7. Do not say that the student failed to ask a question.
8. Always answer the STUDENT QUESTION above.

ANSWER:
"""

    try:
        answer = ask_ai(prompt)

        return answer

    except Exception as e:
        return f"❌ Chatbot error: {str(e)}"