import streamlit as st
from pypdf import PdfReader
import os

from utils.ai_helper import ask_ai
from utils.chatbot import chat_with_pdf
from utils.voice import speak, listen, create_audio


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Study Buddy AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# ATTRACTIVE BACKGROUND
# =========================================================

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background: linear-gradient(
            135deg,
            #f5f3ff 0%,
            #eef7ff 50%,
            #fdf5ff 100%
        );
    }

    /* Main content width */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #eee8ff 0%,
            #eaf5ff 100%
        );
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        font-weight: 600;
        border: 1px solid #d8cef5;
        padding: 0.55rem 1rem;
    }

    .stButton > button:hover {
        border-color: #9b87d4;
    }

    /* File uploader */
    section[data-testid="stFileUploader"] {
        border-radius: 15px;
    }

    /* Chat messages */
    [data-testid="stChatMessage"] {
        border-radius: 14px;
    }

    /* Dividers */
    hr {
        margin-top: 1.5rem;
        margin-bottom: 1.5rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# TITLE
# =========================================================

st.title("📚 Study Buddy AI Agent")

st.write(
    "Your personal AI-powered study companion ✨"
)

st.write(
    "Upload your study PDF and generate summaries, "
    "topics, quizzes, flashcards, revision plans "
    "and interact with your AI study assistant."
)


# =========================================================
# SESSION STATE
# =========================================================

if "pdf_text" not in st.session_state:
    st.session_state.pdf_text = ""

if "file_name" not in st.session_state:
    st.session_state.file_name = ""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "last_answer" not in st.session_state:
    st.session_state.last_answer = ""


# =========================================================
# PDF UPLOAD
# =========================================================

st.header("📄 Upload Your Study Material")

uploaded_file = st.file_uploader(
    "Choose your study PDF",
    type=["pdf"]
)


# =========================================================
# PDF PROCESSING
# =========================================================

if uploaded_file is not None:

    if st.session_state.file_name != uploaded_file.name:

        try:

            reader = PdfReader(uploaded_file)

            text = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

            if text.strip():

                st.session_state.pdf_text = text
                st.session_state.file_name = uploaded_file.name

                # Clear old chat when a new PDF is uploaded
                st.session_state.chat_history = []
                st.session_state.last_answer = ""

                st.success(
                    "✅ PDF uploaded and text extracted successfully!"
                )

            else:

                st.error(
                    "❌ No readable text was found in this PDF."
                )

        except Exception as e:

            st.error(
                "❌ Could not read the PDF."
            )

            st.exception(e)


# =========================================================
# CHECK PDF
# =========================================================

if st.session_state.pdf_text:

    text = st.session_state.pdf_text

    st.info(
        f"📄 File: {st.session_state.file_name} | "
        f"Characters extracted: {len(text):,}"
    )


    # =====================================================
    # SIDEBAR
    # =====================================================

    st.sidebar.title("📚 Study Buddy")

    st.sidebar.write(
        "AI Study Companion"
    )

    st.sidebar.divider()

    option = st.sidebar.radio(
        "Choose a feature:",
        [
            "📖 Extracted Text",
            "📝 Generate Summary",
            "🔍 Extract Topics",
            "❓ Generate Quiz",
            "🗂️ Generate Flashcards",
            "📅 Revision Planner",
            "💬 AI Chatbot"
        ]
    )


    # =====================================================
    # EXTRACTED TEXT
    # =====================================================

    if option == "📖 Extracted Text":

        st.header("📖 Extracted PDF Text")

        st.write(
            "Here is the text extracted from your PDF."
        )

        st.text_area(
            "Content",
            text,
            height=500
        )


    # =====================================================
    # SUMMARY
    # =====================================================

    elif option == "📝 Generate Summary":

        st.header("📝 AI Summary")

        st.write(
            "Generate clear and exam-friendly notes."
        )

        if st.button(
            "✨ Generate Summary",
            type="primary"
        ):

            with st.spinner(
                "🤖 Generating summary..."
            ):

                prompt = f"""
You are an expert academic study assistant.

Read the following study material and create a clear,
accurate and well-structured summary.

Requirements:

1. Use headings and subheadings.
2. Explain important concepts clearly.
3. Include important definitions.
4. Include important formulas or facts if present.
5. Do not add information that is not present in the PDF.
6. Make the summary useful for university exam preparation.
7. Use bullet points where appropriate.

STUDY MATERIAL:

{text}
"""

                try:

                    result = ask_ai(prompt)

                    st.success(
                        "✅ Summary generated!"
                    )

                    st.markdown(result)

                except Exception as e:

                    st.error(
                        "❌ Error generating summary."
                    )

                    st.exception(e)


    # =====================================================
    # TOPIC EXTRACTION
    # =====================================================

    elif option == "🔍 Extract Topics":

        st.header("🔍 Important Topics")

        st.write(
            "Extract important topics and subtopics "
            "from your study material."
        )

        if st.button(
            "✨ Extract Topics",
            type="primary"
        ):

            with st.spinner(
                "🔍 Finding important topics..."
            ):

                prompt = f"""
Analyze the following study material.

Extract the important topics and subtopics
that a student should study.

Format the answer like this:

# Main Topic 1

- Subtopic
- Subtopic
- Important concept

# Main Topic 2

- Subtopic
- Subtopic

Also identify the topics that are most important
for examinations.

Do not invent topics that are not present
in the material.

STUDY MATERIAL:

{text}
"""

                try:

                    result = ask_ai(prompt)

                    st.success(
                        "✅ Topics extracted!"
                    )

                    st.markdown(result)

                except Exception as e:

                    st.error(
                        "❌ Error extracting topics."
                    )

                    st.exception(e)


    # =====================================================
    # QUIZ
    # =====================================================

    elif option == "❓ Generate Quiz":

        st.header("❓ AI Generated Quiz")

        st.write(
            "Create multiple-choice questions from your PDF."
        )

        number_of_questions = st.slider(
            "Number of questions",
            min_value=5,
            max_value=20,
            value=10
        )

        if st.button(
            "✨ Generate Quiz",
            type="primary"
        ):

            with st.spinner(
                "🤖 Generating quiz..."
            ):

                prompt = f"""
Create a university-level quiz from the following
study material.

Generate exactly {number_of_questions}
multiple-choice questions.

For every question provide:

Question:
A)
B)
C)
D)

Correct Answer:
Explanation:

Rules:

1. Questions must be based only on the study material.
2. Avoid duplicate questions.
3. Cover different topics.
4. Include conceptual and factual questions.
5. Make the options realistic.
6. Clearly identify the correct answer.
7. Give a short explanation.

STUDY MATERIAL:

{text}
"""

                try:

                    result = ask_ai(prompt)

                    st.success(
                        "✅ Quiz generated!"
                    )

                    st.markdown(result)

                except Exception as e:

                    st.error(
                        "❌ Error generating quiz."
                    )

                    st.exception(e)


    # =====================================================
    # FLASHCARDS
    # =====================================================

    elif option == "🗂️ Generate Flashcards":

        st.header("🗂️ AI Flashcards")

        st.write(
            "Create quick revision flashcards."
        )

        number_of_cards = st.slider(
            "Number of flashcards",
            min_value=5,
            max_value=30,
            value=10
        )

        if st.button(
            "✨ Generate Flashcards",
            type="primary"
        ):

            with st.spinner(
                "🤖 Creating flashcards..."
            ):

                prompt = f"""
Create exactly {number_of_cards}
study flashcards from the following
study material.

Use this format:

### Flashcard 1

**Question:**
...

**Answer:**
...

### Flashcard 2

**Question:**
...

**Answer:**
...

Rules:

1. Questions should test important concepts.
2. Answers should be concise but complete.
3. Cover different topics.
4. Do not invent information.
5. Make the cards useful for revision.

STUDY MATERIAL:

{text}
"""

                try:

                    result = ask_ai(prompt)

                    st.success(
                        "✅ Flashcards generated!"
                    )

                    st.markdown(result)

                except Exception as e:

                    st.error(
                        "❌ Error generating flashcards."
                    )

                    st.exception(e)


    # =====================================================
    # REVISION PLANNER
    # =====================================================

    elif option == "📅 Revision Planner":

        st.header("📅 Personalized Revision Planner")

        st.write(
            "Create a study schedule based on "
            "your available time."
        )

        days = st.slider(
            "How many days do you have to study?",
            min_value=1,
            max_value=30,
            value=7
        )

        hours = st.slider(
            "Study hours per day",
            min_value=1,
            max_value=12,
            value=3
        )

        if st.button(
            "✨ Create Revision Plan",
            type="primary"
        ):

            with st.spinner(
                "🤖 Creating your revision plan..."
            ):

                prompt = f"""
Create a detailed {days}-day revision plan
using the following study material.

The student can study {hours} hours per day.

Requirements:

1. Divide the material into logical topics.
2. Give each day specific topics.
3. Include revision time.
4. Include practice questions.
5. Include flashcard/review time.
6. Give extra attention to important topics.
7. Keep the workload realistic.
8. Include a final revision/test day if possible.

Use this format:

# Day 1

Topics:

- ...

Study Activities:

- ...

Revision:

- ...

Repeat for all days.

At the end provide:

- Important topics to prioritize
- Suggested revision strategy
- Exam preparation tips

STUDY MATERIAL:

{text}
"""

                try:

                    result = ask_ai(prompt)

                    st.success(
                        "✅ Revision plan generated!"
                    )

                    st.markdown(result)

                except Exception as e:

                    st.error(
                        "❌ Error creating revision plan."
                    )

                    st.exception(e)


    # =====================================================
    # AI CHATBOT + VOICE
    # =====================================================

    elif option == "💬 AI Chatbot":

        st.header("💬 Study Buddy AI Chatbot")

        st.write(
            "Ask questions about your uploaded PDF "
            "using text or voice."
        )


        # -------------------------------------------------
        # CHAT HISTORY
        # -------------------------------------------------

        for message in st.session_state.chat_history:

            with st.chat_message(
                message["role"]
            ):

                st.markdown(
                    message["content"]
                )


        # -------------------------------------------------
        # VOICE ASSISTANT
        # -------------------------------------------------

        st.subheader("🎤 Voice Assistant")

        col1, col2 = st.columns(2)


        # -------------------------------------------------
        # START LISTENING
        # -------------------------------------------------

        with col1:

            if st.button(
                "🎤 Start Listening",
                use_container_width=True
            ):

                with st.spinner(
                    "🎤 Listening... Please speak."
                ):

                    try:

                        voice_question = listen()

                    except Exception as e:

                        voice_question = None

                        st.error(
                            "❌ Voice listening failed."
                        )

                        st.exception(e)


                if voice_question:

                    st.success(
                        f"🗣️ You said: {voice_question}"
                    )


                    st.session_state.chat_history.append(
                        {
                            "role": "user",
                            "content": voice_question
                        }
                    )


                    with st.spinner(
                        "🤖 Thinking..."
                    ):

                        try:

                            answer = chat_with_pdf(
                                voice_question,
                                text
                            )

                        except Exception as e:

                            answer = (
                                "I could not generate an answer."
                            )

                            st.error(
                                "❌ AI response failed."
                            )

                            st.exception(e)


                    st.session_state.chat_history.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                    st.session_state.last_answer = answer


                    st.subheader("🤖 AI Answer")

                    st.write(answer)


                    # Generate voice response

                    with st.spinner(
                        "🔊 Preparing voice response..."
                    ):

                        try:

                            audio_path = create_audio(
                                answer
                            )

                        except Exception as e:

                            audio_path = None

                            st.error(
                                "❌ Could not create audio."
                            )

                            st.exception(e)


                    if (
                        audio_path
                        and os.path.exists(audio_path)
                    ):

                        st.audio(
                            audio_path,
                            format="audio/wav"
                        )

                    else:

                        st.warning(
                            "Answer generated, but "
                            "audio could not be created."
                        )

                else:

                    st.warning(
                        "⚠️ I couldn't understand your voice."
                    )


        # -------------------------------------------------
        # READ LAST ANSWER
        # -------------------------------------------------

        with col2:

            if st.button(
                "🔊 Read Last Answer",
                use_container_width=True
            ):

                latest_answer = (
                    st.session_state.last_answer
                )


                if not latest_answer:

                    for message in reversed(
                        st.session_state.chat_history
                    ):

                        if message["role"] == "assistant":

                            latest_answer = (
                                message["content"]
                            )

                            break


                if latest_answer:

                    with st.spinner(
                        "🔊 Preparing audio..."
                    ):

                        try:

                            audio_path = create_audio(
                                latest_answer
                            )

                        except Exception as e:

                            audio_path = None

                            st.error(
                                "❌ Could not create audio."
                            )

                            st.exception(e)


                    if (
                        audio_path
                        and os.path.exists(audio_path)
                    ):

                        st.audio(
                            audio_path,
                            format="audio/wav"
                        )

                    else:

                        st.warning(
                            "Could not create audio."
                        )

                else:

                    st.info(
                        "There is no AI answer to read yet."
                    )


        st.divider()


        # -------------------------------------------------
        # TEXT CHAT
        # -------------------------------------------------

        st.subheader("⌨️ Ask by Text")

        question = st.chat_input(
            "Ask something about your PDF..."
        )


        if question:

            with st.chat_message("user"):

                st.markdown(question)


            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": question
                }
            )


            with st.chat_message("assistant"):

                with st.spinner(
                    "🤖 Thinking..."
                ):

                    try:

                        answer = chat_with_pdf(
                            question,
                            text
                        )

                    except Exception as e:

                        answer = (
                            "I could not generate an answer."
                        )

                        st.error(
                            "❌ Chatbot error."
                        )

                        st.exception(e)


                st.markdown(answer)


            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            st.session_state.last_answer = answer


        # -------------------------------------------------
        # CLEAR CHAT
        # -------------------------------------------------

        if st.button(
            "🗑️ Clear Chat"
        ):

            st.session_state.chat_history = []

            st.session_state.last_answer = ""

            st.rerun()


# =========================================================
# NO PDF
# =========================================================

else:

    st.info(
        "👆 Please upload a PDF to start using "
        "Study Buddy AI."
    )

    st.subheader("✨ Available Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📖 Extract PDF Text")
        st.info("📝 Generate AI Summary")
        st.info("🔍 Extract Topics")

    with col2:
        st.info("❓ Generate Quiz")
        st.info("🗂️ Generate Flashcards")
        st.info("📅 Revision Planner")

    with col3:
        st.info("💬 AI Chatbot")
        st.info("🎤 Voice Assistant")
        st.info("🔊 Read AI Answers")


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "📚 Study Buddy AI Agent | Powered by Gemini"
)