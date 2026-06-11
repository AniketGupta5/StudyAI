# SpecKit — StudyAI

## Project Title
**StudyAI: AI-Powered Study Assistant**

## Team
Solo Participant · Open Theme

---

## Problem Statement

Students spend hours trying to make sense of dense lecture notes. Summarizing, creating quizzes, and making flashcards manually is time-consuming and inefficient. There is no single, simple tool that can instantly transform raw notes into multiple useful study formats.

---

## Proposed Solution

**StudyAI** is a minimal web app where a student pastes their notes (or just types a topic) and gets:
- A clean bullet-point **summary**
- **Multiple-choice quiz questions** for self-testing
- **Flashcards** (Term | Definition format)
- A **plain-English explanation** for tough concepts

One input. One click. Instant AI output.

---

## Key Features

| Feature | Description |
|---|---|
| Text Input | Paste notes or just type a topic name |
| 4 Modes | Summarize / Quiz / Flashcards / Explain Simply |
| AI-Powered | Google Gemini 1.5 Flash generates all output |
| Download | Save any result as a .txt file |
| No Login | Open and use instantly |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit (Python) |
| AI Engine | Google Gemini 1.5 Flash |
| Language | Python 3.10+ |

---

## How It Works

```
User pastes notes
       ↓
Selects mode (Summary / Quiz / Flashcards / Explain)
       ↓
Clicks Generate
       ↓
App sends custom prompt to Gemini API
       ↓
Gemini response displayed + downloadable
```

---

## Impact

- Saves students 30–60 minutes of manual note-processing per subject
- Works for any topic, any language, any level
- Accessible to anyone with a browser — zero setup for end users

---

## Future Scope

- Upload PDF notes directly
- Save history of past generations
- WhatsApp/Telegram bot integration for mobile-first students
- Spaced repetition scheduler for flashcards

---

*Hackathon 2 · Open Theme · June 2026*
