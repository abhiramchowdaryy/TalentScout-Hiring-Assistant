# 🤖 TalentScout — AI Hiring Assistant Chatbot

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Google Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-00D4AA?style=for-the-badge)](LICENSE)

**An intelligent hiring assistant chatbot for TalentScout, a premier recruitment agency specializing in technology placements.**

</div>

---

## 📋 Table of Contents

- [Project Overview](#-project-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Installation](#-installation)
- [Usage Guide](#-usage-guide)
- [Technical Details](#-technical-details)
- [Prompt Design](#-prompt-design)
- [Data Privacy & GDPR](#-data-privacy--gdpr)
- [Challenges & Solutions](#-challenges--solutions)
- [Bonus Features](#-bonus-features)

---

## 🎯 Project Overview

TalentScout is an AI-powered hiring assistant chatbot that conducts initial screening interviews for technology candidates. It automates the first stage of the recruitment pipeline by:

1. **Greeting** candidates warmly and explaining the process
2. **Collecting** essential candidate information (name, contact, experience, etc.)
3. **Generating** tailored technical questions based on the candidate's declared tech stack
4. **Concluding** the conversation professionally with next-step guidance

The chatbot leverages Google's Gemini 2.5 Flash model for natural language understanding and generation, delivering a conversational experience that feels human and professional.

---

## ✨ Features

### Core Features
| Feature | Description |
|---------|-------------|
| 🤝 **Smart Greeting** | Warm, professional introduction with process overview |
| 📝 **Info Gathering** | Collects name, email, phone, experience, position, location, tech stack |
| 🧠 **Tech Questions** | Generates 3-5 tailored questions per technology in the candidate's stack |
| 🔄 **Context Handling** | Maintains full conversation context for natural follow-up |
| 🚫 **Fallback Mechanism** | Gracefully handles unexpected inputs and redirects to screening |
| 👋 **Exit Detection** | Recognizes conversation-ending keywords and closes gracefully |

### Bonus Features
| Feature | Description |
|---------|-------------|
| 😊 **Sentiment Analysis** | Real-time sentiment detection (positive/neutral/negative/anxious) |
| 📥 **Data Export** | Export conversation and candidate data as JSON |
| 🌙 **Premium Dark UI** | Glassmorphism effects, gradient accents, smooth animations |
| 🔒 **GDPR Compliance** | Privacy notice, data anonymization, secure handling |

---

## 🏗 Architecture

```
┌──────────────────────────────────────────────┐
│                  Streamlit UI                │
│         (app.py + styles.py)                 │
│  ┌────────────┐  ┌────────────┐  ┌────────┐ │
│  │ Hero Header│  │ Chat Panel │  │Sidebar │ │
│  └────────────┘  └─────┬──────┘  └────┬───┘ │
└─────────────────────────┼──────────────┼─────┘
                          │              │
┌─────────────────────────▼──────────────▼─────┐
│              HiringAssistant                 │
│              (chatbot.py)                    │
│  ┌──────────┐  ┌───────────┐  ┌───────────┐ │
│  │  State    │  │Conversation│ │ Sentiment │ │
│  │  Machine  │  │  History   │ │  Analysis │ │
│  └──────────┘  └─────┬─────┘ └───────────┘  │
└───────────────────────┼──────────────────────┘
                        │
┌───────────────────────▼──────────────────────┐
│            Google Gemini 2.5 Flash           │
│              (via google-genai)              │
└──────────────────────────────────────────────┘

Supporting Modules:
├── config.py    → Configuration & env variables
├── prompts.py   → System prompts & templates
├── utils.py     → Validation, export, privacy
└── styles.py    → Custom CSS & HTML components
```

### File Structure

```
PG-AGI/
├── app.py               # Main Streamlit application
├── chatbot.py           # Core chatbot logic & LLM integration
├── prompts.py           # Prompt templates & system instructions
├── config.py            # Configuration & environment settings
├── utils.py             # Utility functions (validation, export, etc.)
├── styles.py            # Custom CSS & HTML UI components
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

---

## 🚀 Installation

### Prerequisites
- **Python 3.10+**
- **Google Gemini API Key** — [Get one free](https://aistudio.google.com/apikey)

### Step-by-Step Setup

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/talentscout-hiring-assistant.git
cd talentscout-hiring-assistant

# 2. Create a virtual environment (recommended)
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up your API key
cp .env.example .env
# Edit .env and add your Google Gemini API key

# 5. Run the application
streamlit run app.py
```

The application will open at `http://localhost:8501` in your browser.

> **💡 Tip:** You can also enter the API key directly in the sidebar of the application instead of using a `.env` file.

---

## 📖 Usage Guide

### Starting a Screening

1. **Enter your API Key** in the sidebar (or set it in `.env`)
2. Click **"🚀 Start Screening"** to begin
3. The chatbot will greet you and ask for your name

### During the Screening

- Answer questions naturally — one at a time
- The chatbot follows a structured flow: **Info → Tech Stack → Technical Questions → Conclusion**
- Your sentiment is analyzed in real-time (visible in the sidebar)
- Collected information appears in the sidebar as you provide it

### Ending the Conversation

- Say **"bye"**, **"goodbye"**, **"exit"**, **"quit"**, **"done"**, or **"thank you"** to end
- The chatbot will thank you and confirm next steps
- Click **"📥 Export"** in the sidebar to download your screening data as JSON

### Starting Over

- Click **"🔄 New Chat"** in the sidebar to start a fresh screening

---

## 🔧 Technical Details

### Libraries & Tools

| Library | Version | Purpose |
|---------|---------|---------|
| `streamlit` | ≥1.30.0 | Frontend UI framework |
| `google-genai` | ≥0.1.0 | Google Gemini LLM integration |
| `python-dotenv` | ≥1.0.0 | Environment variable management |

### Model Details

- **Model:** Google Gemini 2.5 Flash (`gemini-2.5-flash`)
- **System Instruction:** Custom system prompt defining the chatbot's role, personality, and conversation flow
- **Conversation:** Uses Gemini's multi-turn chat API for context-aware interactions
- **Sentiment Analysis:** Separate Gemini call for real-time sentiment detection

### Architectural Decisions

1. **Multi-turn Chat API** instead of single-shot prompts — maintains conversation context natively
2. **Session-state management** via Streamlit — persists chat history and candidate data across reruns
3. **Separated concerns** — prompts, styles, config, and logic in distinct modules for maintainability
4. **Defensive LLM usage** — try/except around all API calls with meaningful fallbacks
5. **Custom CSS injection** — bypasses Streamlit's default theme for a premium look

---

## 🎨 Prompt Design

### System Prompt Strategy

The system prompt is the cornerstone of the chatbot's behavior. It uses several key techniques:

1. **Role Definition** — Clearly establishes the bot as "TalentBot" from "TalentScout" with a specific professional persona

2. **Strict Phase Flow** — Defines four mandatory phases (Greeting → Info Gathering → Tech Questions → Conclusion) that the LLM must follow in order

3. **Constraint Rules** — Eleven critical rules prevent the LLM from deviating (e.g., never answer technical questions, never discuss off-topic subjects, one question at a time)

4. **Exit Keyword Handling** — Lists specific keywords and defines exactly how to respond when detected

5. **Response Format Guidelines** — Keeps responses concise (2-4 sentences) and conversational

### Technical Question Generation

The prompt for generating technical questions specifies:
- **Quantity:** 3-5 questions per technology
- **Difficulty:** Intermediate to advanced
- **Focus:** Practical/real-world knowledge over definitions
- **Coverage:** Problem-solving, best practices, architecture, debugging
- **Grouping:** Questions organized by technology, presented one group at a time

### Fallback Mechanism

When unexpected input is detected, the system prompt instructs the LLM to politely redirect the candidate back to the screening process, reminding them what step they're on.

---

## 🔒 Data Privacy & GDPR

| Aspect | Implementation |
|--------|---------------|
| **Data Minimization** | Only essential screening data is collected |
| **Informed Consent** | Privacy notice displayed prominently in sidebar |
| **Data Export** | Candidates can export their data (JSON format) |
| **Anonymization** | PII fields can be hashed for backend storage |
| **Session-Only Storage** | Data lives only in session state; nothing persists to disk |
| **No Third-Party Sharing** | Data is only sent to Google Gemini for processing |
| **Transparency** | Clear explanation of data usage in the UI |

---

## 🧩 Challenges & Solutions

### 1. Maintaining Conversation Flow
**Challenge:** The LLM sometimes skips phases or asks multiple questions at once.  
**Solution:** Explicit phase ordering in the system prompt with "ONE AT A TIME" instructions and constraints. The multi-turn chat API preserves context naturally.

### 2. Handling Diverse Tech Stacks
**Challenge:** Generating relevant questions for any combination of technologies.  
**Solution:** Dynamic prompt injection — the declared tech stack is interpolated into the question-generation prompt, allowing Gemini to leverage its broad training data.

### 3. Exit Keyword Detection
**Challenge:** Differentiating between "thanks for explaining" (not exit) and "thanks, bye" (exit).  
**Solution:** Dual-level detection: first a keyword check in Python, then if triggered, the LLM generates a contextually appropriate farewell rather than abruptly stopping.

### 4. Premium UI in Streamlit
**Challenge:** Streamlit's default theme is minimal and doesn't convey professionalism.  
**Solution:** 300+ lines of custom CSS with glassmorphism, gradient accents, micro-animations, and a dark theme — injected via `st.markdown()`.

### 5. Sentiment Analysis Integration
**Challenge:** Running sentiment analysis without slowing down the main conversation.  
**Solution:** Separate Gemini call for sentiment (lightweight, single-word response), with a fallback to "neutral" if the call fails.

---

## 🌟 Bonus Features

- ✅ **Sentiment Analysis** — Real-time emotion detection with confidence score and visual badge
- ✅ **Multilingual Support** — 10 languages with auto-detection or explicit selection
- ✅ **Experience-Based Personalization** — Question difficulty adapts to junior / mid-level / senior candidates
- ✅ **Premium UI** — Custom dark theme with glassmorphism, gradient accents, and micro-animations
- ✅ **Data Export** — JSON download of full screening data with anonymized PII
- ✅ **GDPR Compliance** — Privacy notice, SHA-256 anonymization, session-only storage
- ✅ **Modular Architecture** — Clean separation of concerns; all config centralized in one file

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
