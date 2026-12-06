# 📚 AI Study Buddy: Personalized Generative AI Learning Assistant

**AI Study Buddy** is a personalized learning web application built with **Python** and **Streamlit**. It uses Generative AI to adapt educational content to a student's chosen difficulty level (**Beginner**, **Intermediate**, **Advanced**). It generates comprehensive explanations, key concepts, summaries, interactive quizzes with real-time scoring, detailed answer explanations, and downloadable revision guides.

---

## 🌟 Key Features

1. **🎯 Level-Adaptive Content Generation**:
   - **🌱 Beginner**: Simple analogies, intuitive explanations, no heavy jargon or math.
   - **🚀 Intermediate**: Balanced technical details, core formulas, code examples, practical applications.
   - **🔬 Advanced**: Rigorous theoretical analysis, mathematical derivations, edge cases, and optimization techniques.

2. **⚡ Multi-LLM & Offline Support**:
   - **Google Gemini API**: Native integration with `gemini-2.5-flash` / `gemini-1.5-flash`.
   - **OpenAI GPT API**: Full compatibility with `gpt-4o-mini` / `gpt-4o`.
   - **Offline Demo Mode**: Built-in smart generator for testing UI functionality instantly without requiring API keys.

3. **🎮 Interactive Quiz & Assessment**:
   - Real-time score calculation and percentage breakdown.
   - Instant visual answer validation (✅ Correct / ❌ Incorrect).
   - Expandable detailed explanations for every question option.

4. **📝 Revision Cheat Sheet & Flashcards**:
   - Bulleted key takeaways and formulas to memorize.
   - Interactive flip/expand flashcards for fast recall.

5. **📥 Exportable Study Kit**:
   - One-click export to formatted **Markdown (.md)** and **PDF (.pdf)** documents.

---

## 🛠️ Installation & Quickstart

### Prerequisites
- **Python 3.9+**
- `pip` package manager

### 1. Clone or Navigate to Project Directory
```bash
cd AI_Study_Buddy
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Environment Setup (Optional for API Keys)
Copy `.env.example` to `.env` and configure your API key(s):
```env
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```
*(Note: If no API key is set, the application operates seamlessly in **Offline Demo Mode**).*

### 4. Launch Application
```bash
python -m streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🏗️ Project Architecture & File Overview

```
├── app.py                # Main Streamlit UI layout and tab views
├── config.py             # App constants, visual styling CSS, difficulty definitions
├── prompt_templates.py   # Level-specific structured prompt engineering
├── llm_handler.py        # Unified engine for Gemini, OpenAI, and Offline Demo
├── quiz_engine.py        # State tracking, answer evaluation, and quiz UI
├── export_utils.py      # Markdown & PDF export generators
├── requirements.txt      # Dependency specification
├── .env.example          # Template for environment variables
└── README.md             # Project documentation
```

---

## ☁️ Deployment (Streamlit Community Cloud)

1. Push this repository to **GitHub**.
2. Connect your repository to [Streamlit Community Cloud](https://streamlit.io/cloud).
3. Set `app.py` as the main file path.
4. Add `GEMINI_API_KEY` or `OPENAI_API_KEY` under **Advanced Settings ➔ Secrets**.
5. Click **Deploy**!

---

## 📄 License
Licensed under the MIT License.
