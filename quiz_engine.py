"""
Quiz Engine module for AI Study Buddy.
Manages interactive quiz rendering, state tracking, real-time score evaluation,
and explanation popups in Streamlit.
"""

import streamlit as st
from typing import List, Dict, Any


def init_quiz_state(quiz_data: List[Dict[str, Any]]):
    """
    Initializes quiz session state variables.
    """
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0


def reset_quiz():
    """
    Resets user quiz answers and submission state.
    """
    st.session_state.quiz_answers = {}
    st.session_state.quiz_submitted = False
    st.session_state.quiz_score = 0


def render_quiz_section(quiz_data: List[Dict[str, Any]], topic: str, difficulty: str):
    """
    Renders the interactive quiz interface in Streamlit.
    """
    if not quiz_data:
        st.info("No quiz questions available for this topic.")
        return

    init_quiz_state(quiz_data)

    st.markdown(f"### 🎯 Interactive Knowledge Check: {topic}")
    st.caption(f"Difficulty Level: **{difficulty}** | Total Questions: **{len(quiz_data)}**")
    
    st.divider()

    # Form to hold user answers
    with st.form(key="quiz_form"):
        user_selections = {}
        
        for idx, q in enumerate(quiz_data, start=1):
            st.markdown(f"#### Question {idx}: {q['question']}")
            
            options = q.get("options", [])
            # Store selected index
            selected_option = st.radio(
                label=f"Select your answer for Q{idx}:",
                options=options,
                key=f"q_{idx}",
                index=st.session_state.quiz_answers.get(idx, 0),
                label_visibility="collapsed"
            )
            user_selections[idx] = options.index(selected_option) if selected_option in options else 0
            st.markdown("---")

        submit_btn = st.form_submit_button("🚀 Submit Answers", use_container_width=True, type="primary")

    if submit_btn:
        st.session_state.quiz_answers = user_selections
        st.session_state.quiz_submitted = True
        
        # Calculate score
        correct_count = 0
        for idx, q in enumerate(quiz_data, start=1):
            if user_selections.get(idx) == q.get("answer_index"):
                correct_count += 1
        st.session_state.quiz_score = correct_count
        st.rerun()

    # Display results after submission
    if st.session_state.quiz_submitted:
        total_q = len(quiz_data)
        score = st.session_state.quiz_score
        percentage = int((score / total_q) * 100) if total_q > 0 else 0

        # Score Banner
        st.markdown(f"""
        <div class="score-banner">
            🎉 Quiz Completed! Score: {score} / {total_q} ({percentage}%)
        </div>
        """, unsafe_allow_html=True)

        if percentage == 100:
            st.balloons()
            st.success("🌟 Perfect Score! You've mastered this topic at the selected level.")
        elif percentage >= 70:
            st.info("👍 Great job! You have a solid grasp of the concepts.")
        else:
            st.warning("💪 Good effort! Review the explanations below and try again to improve your score.")

        st.markdown("### 📋 Detailed Answer Review & Explanations")

        for idx, q in enumerate(quiz_data, start=1):
            user_idx = st.session_state.quiz_answers.get(idx)
            correct_idx = q.get("answer_index")
            is_correct = (user_idx == correct_idx)

            opts = q.get("options", [])
            user_ans_str = opts[user_idx] if user_idx is not None and user_idx < len(opts) else "N/A"
            correct_ans_str = opts[correct_idx] if correct_idx is not None and correct_idx < len(opts) else "N/A"

            if is_correct:
                st.markdown(f"✅ **Question {idx}**: Correct! Your answer: *{user_ans_str}*")
            else:
                st.markdown(f"❌ **Question {idx}**: Incorrect. Your answer: *{user_ans_str}* | Correct answer: **{correct_ans_str}**")

            with st.expander(f"💡 Explanation for Q{idx}"):
                st.write(q.get("explanation", "No detailed explanation provided."))

        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("🔄 Retake Quiz", use_container_width=True):
                reset_quiz()
                st.rerun()
