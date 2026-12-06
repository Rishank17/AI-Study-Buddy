"""
AI Study Buddy - Main Streamlit Application
A Generative AI Assistant for Personalized Learning.
"""

import os
import streamlit as st
from dotenv import load_dotenv

# Load local environment variables if available
load_dotenv()

from config import (
    APP_TITLE, APP_SUBTITLE, APP_ICON, VERSION,
    DIFFICULTY_LEVELS, POPULAR_TOPICS, CUSTOM_CSS
)
from llm_handler import generate_study_kit
from quiz_engine import render_quiz_section, reset_quiz
from export_utils import generate_markdown_study_guide, generate_pdf_study_guide

# Page Configuration
st.set_page_config(
    page_title=f"{APP_TITLE} - Personalized AI Learning",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom CSS
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Session State Initialization
if "study_kit" not in st.session_state:
    st.session_state.study_kit = None
if "topic_history" not in st.session_state:
    st.session_state.topic_history = []
if "status_msg" not in st.session_state:
    st.session_state.status_msg = ""
if "flashcard_indices" not in st.session_state:
    st.session_state.flashcard_indices = {}


# --- SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.image("https://img.icons8.com/isometric-folders/100/graduation-cap.png", width=70)
    st.title("⚙️ AI Configuration")
    
    provider = st.selectbox(
        "Select AI Provider",
        options=["Offline Demo Mode 🚀", "Google Gemini ⚡", "OpenAI GPT 🤖"],
        index=0,
        help="Choose between Google Gemini, OpenAI, or the built-in Offline Demo Mode."
    )
    
    api_key = ""
    model_name = ""
    
    if "Gemini" in provider:
        default_gemini_key = os.getenv("GEMINI_API_KEY", "")
        api_key = st.text_input("Google Gemini API Key", value=default_gemini_key, type="password")
        model_name = st.selectbox("Gemini Model", ["gemini-2.5-flash", "gemini-1.5-flash", "gemini-1.5-pro"])
        if not api_key:
            st.info("💡 Enter your API key above or switch to Demo Mode.")
    elif "OpenAI" in provider:
        default_openai_key = os.getenv("OPENAI_API_KEY", "")
        api_key = st.text_input("OpenAI API Key", value=default_openai_key, type="password")
        model_name = st.selectbox("OpenAI Model", ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"])
        if not api_key:
            st.info("💡 Enter your API key above or switch to Demo Mode.")
    else:
        st.success("✅ Demo Mode is active. No API Key required!")
        
    st.divider()

    st.markdown("### 🎓 Learning Level Settings")
    difficulty_choice = st.select_slider(
        "Difficulty Level",
        options=["Beginner", "Intermediate", "Advanced"],
        value="Beginner"
    )

    diff_info = DIFFICULTY_LEVELS[difficulty_choice]
    st.markdown(f"**Selected Level**: {diff_info['badge']}")
    st.caption(diff_info["description"])

    st.divider()

    st.markdown("### 💡 Preset Topics")
    preset_topic = st.selectbox("Quick Select Popular Topics:", ["-- Select Topic --"] + POPULAR_TOPICS)

    if st.session_state.topic_history:
        st.divider()
        st.markdown("### 📜 Topic History")
        for prev in reversed(st.session_state.topic_history[-5:]):
            st.text(f"• {prev}")


# --- MAIN HEADER ---
st.markdown(f"""
<div class="header-box">
    <div class="header-title">{APP_ICON} {APP_TITLE}</div>
    <div class="header-sub">{APP_SUBTITLE} (v{VERSION})</div>
</div>
""", unsafe_allow_html=True)


# --- TOPIC & REQUEST INPUT AREA ---
col_input, col_request = st.columns([2, 2])

with col_input:
    initial_val = preset_topic if preset_topic != "-- Select Topic --" else ""
    topic_input = st.text_input(
        "Enter Topic or Subject:",
        value=initial_val,
        placeholder="e.g. Overfitting in Machine Learning, Quantum Entanglement, Cellular Respiration"
    )

with col_request:
    custom_instructions = st.text_input(
        "Optional Custom Instructions:",
        placeholder="e.g. Include real-life analogies, focus on Python code, or add 5 MCQs"
    )

col_btn, col_blank = st.columns([1, 2])
with col_btn:
    generate_btn = st.button("✨ Generate Study Buddy Kit", type="primary", use_container_width=True)


# --- GENERATION LOGIC ---
if generate_btn:
    if not topic_input.strip():
        st.error("Please enter a valid study topic to continue.")
    else:
        with st.spinner(f"🧠 Generating personalized study kit for '{topic_input}' at {difficulty_choice} level..."):
            
            p_type = "demo"
            if "Gemini" in provider:
                p_type = "gemini"
            elif "OpenAI" in provider:
                p_type = "openai"

            study_kit, status_msg = generate_study_kit(
                provider_type=p_type,
                topic=topic_input.strip(),
                difficulty=difficulty_choice,
                custom_request=custom_instructions.strip(),
                api_key=api_key,
                model_name=model_name
            )

            st.session_state.study_kit = study_kit
            st.session_state.status_msg = status_msg
            reset_quiz()

            # Record in history
            history_item = f"{topic_input.strip()} ({difficulty_choice})"
            if history_item not in st.session_state.topic_history:
                st.session_state.topic_history.append(history_item)


# --- DISPLAY STUDY KIT RESULTS ---
if st.session_state.study_kit:
    kit = st.session_state.study_kit
    
    if st.session_state.status_msg:
        st.caption(st.session_state.status_msg)

    # Top Level Overview Bar
    current_diff = kit.get("difficulty", "Beginner")
    badge_class = f"badge-{current_diff.lower()}"
    
    st.markdown(f"""
    <div class="study-card">
        <h2>{kit.get('topic', 'Study Guide')}</h2>
        <span class="badge {badge_class}">{kit.get('difficulty', 'Beginner')} Level</span>
    </div>
    """, unsafe_allow_html=True)

    # Navigation Tabs
    tab_explain, tab_quiz, tab_revision, tab_export = st.tabs([
        "📖 Explanation & Concepts",
        "🎯 Interactive Quiz",
        "📝 Revision & Flashcards",
        "📥 Export Study Guide"
    ])

    # --- TAB 1: EXPLANATION & CONCEPTS ---
    with tab_explain:
        col1, col2 = st.columns([3, 2])
        
        with col1:
            st.markdown("### 📖 Detailed Explanation")
            st.markdown(kit.get("explanation", "No explanation available."))
            
        with col2:
            st.markdown("### 🎯 Executive Summary")
            st.info(kit.get("summary", "No summary available."))
            
            st.markdown("### 🔑 Key Concepts")
            concepts = kit.get("key_concepts", [])
            for kc in concepts:
                st.markdown(f"- {kc}")

    # --- TAB 2: INTERACTIVE QUIZ ---
    with tab_quiz:
        quiz_data = kit.get("quiz", [])
        render_quiz_section(quiz_data, kit.get("topic", ""), kit.get("difficulty", ""))

    # --- TAB 3: REVISION & FLASHCARDS ---
    with tab_revision:
        col_rev, col_fc = st.columns([1, 1])

        with col_rev:
            st.markdown("### 📌 Revision Cheat Sheet")
            notes = kit.get("revision_notes", [])
            for note in notes:
                st.markdown(f"- {note}")

        with col_fc:
            st.markdown("### 🃏 Interactive Flashcards")
            flashcards = kit.get("flashcards", [])
            if not flashcards:
                st.info("No flashcards generated for this topic.")
            else:
                for idx, fc in enumerate(flashcards, start=1):
                    with st.expander(f"🎴 Card {idx}: {fc.get('front')}"):
                        st.markdown(f"**Answer / Definition:**")
                        st.success(fc.get('back'))

    # --- TAB 4: EXPORT STUDY GUIDE ---
    with tab_export:
        st.markdown("### 📥 Download & Export Options")
        st.write("Download your personalized study material in formatted Markdown or PDF format.")

        md_content = generate_markdown_study_guide(kit)
        pdf_bytes = generate_pdf_study_guide(kit)

        import re
        raw_topic = kit.get("topic", "study_guide").lower().strip()
        safe_topic_filename = re.sub(r"[^a-z0-9_-]+", "_", raw_topic).strip("_") or "study_guide"

        col_dl1, col_dl2 = st.columns([1, 1])

        with col_dl1:
            st.download_button(
                label="📄 Download as Markdown (.md)",
                data=md_content,
                file_name=f"{safe_topic_filename}_study_guide.md",
                mime="text/markdown",
                use_container_width=True
            )

        with col_dl2:
            st.download_button(
                label="📕 Download as PDF (.pdf)",
                data=pdf_bytes,
                file_name=f"{safe_topic_filename}_study_guide.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        st.divider()
        st.markdown("### 👁️ Study Guide Preview (Markdown)")
        st.code(md_content, language="markdown")

else:
    # Landing page message before first search
    st.info("👈 Enter a topic above or select one from the sidebar preset list to begin your personalized learning journey!")
