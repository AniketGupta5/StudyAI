import streamlit as st
from groq import Groq

# ── 1. Page setup ─────────────────────────────────────────────────────────────
st.set_page_config(page_title="StudyAI", page_icon="📚", layout="centered")

# ── 2. Connect to Groq — paste your key below ─────────────────────────────────
client = Groq(api_key="PASTE_YOUR_GROQ_KEY_HERE")

# ── 3. UI ─────────────────────────────────────────────────────────────────────
st.title("📚 StudyAI")
st.caption("Turn any notes or topic into summaries, quizzes, flashcards, and more — instantly.")
st.divider()

# Big text box for notes
notes = st.text_area(
    "📋 Paste your notes or type a topic",
    height=220,
    placeholder="e.g. Paste your lecture notes here, or just type 'The French Revolution'"
)

# What does the user want?
mode = st.radio(
    "What do you need?",
    ["📝 Summarize", "❓ Quiz Questions", "🃏 Flashcards", "🧒 Explain Simply"],
    horizontal=True
)

# Generate button
if st.button("✨ Generate", use_container_width=True, type="primary"):

    # If user didn't type anything, show a warning
    if not notes.strip():
        st.warning("Please enter some text or a topic first!")

    else:
        # Build the right prompt depending on what the user wants
        if mode == "📝 Summarize":
            prompt = f"Summarize the following in 5 clear bullet points:\n\n{notes}"

        elif mode == "❓ Quiz Questions":
            prompt = f"Create 5 multiple-choice questions (4 options each, mark the correct answer) from this:\n\n{notes}"

        elif mode == "🃏 Flashcards":
            prompt = f"Create 6 flashcards in this format — Term | Definition — from this text:\n\n{notes}"

        else:  # Explain Simply
            prompt = f"Explain this topic in very simple terms that a school student would understand:\n\n{notes}"

        # Call the AI and show the result
        with st.spinner("Generating with AI..."):
            response = client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model="llama-3.3-70b-versatile",
            )
            result = response.choices[0].message.content

        st.divider()
        st.markdown(result)

        # Let the user download the result
        st.download_button(
            label="⬇️ Download Result",
            data=result,
            file_name="studyai_result.txt",
            mime="text/plain"
        )
