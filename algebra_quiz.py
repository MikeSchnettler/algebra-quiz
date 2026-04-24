import streamlit as st
import random

st.set_page_config(page_title="Algebra Quiz", page_icon="📐", layout="centered")

QUESTIONS = [
    {
        "topic": "Solving Linear Equations",
        "question": "Solve for x: 2x + 5 = 13",
        "answer": 4,
        "answer_display": "x = 4",
        "steps": [
            ("Start with the equation", "2x + 5 = 13"),
            ("Subtract 5 from both sides", "2x + 5 − 5 = 13 − 5  →  2x = 8"),
            ("Divide both sides by 2", "2x ÷ 2 = 8 ÷ 2  →  x = 4"),
            ("Check: substitute x = 4", "2(4) + 5 = 8 + 5 = 13 ✓"),
        ],
    },
    {
        "topic": "Solving Linear Equations",
        "question": "Solve for x: 3x − 7 = 11",
        "answer": 6,
        "answer_display": "x = 6",
        "steps": [
            ("Start with the equation", "3x − 7 = 11"),
            ("Add 7 to both sides", "3x − 7 + 7 = 11 + 7  →  3x = 18"),
            ("Divide both sides by 3", "3x ÷ 3 = 18 ÷ 3  →  x = 6"),
            ("Check: substitute x = 6", "3(6) − 7 = 18 − 7 = 11 ✓"),
        ],
    },
    {
        "topic": "Distributive Property",
        "question": "Simplify: 4(x + 3) − 2x",
        "answer": "2x+12",
        "answer_display": "2x + 12",
        "steps": [
            ("Start with the expression", "4(x + 3) − 2x"),
            ("Apply the distributive property: multiply 4 by each term inside", "4·x + 4·3 − 2x  =  4x + 12 − 2x"),
            ("Combine like terms (4x − 2x)", "(4x − 2x) + 12  =  2x + 12"),
            ("Final answer", "2x + 12"),
        ],
    },
    {
        "topic": "Solving Equations with Variables on Both Sides",
        "question": "Solve for x: 5x − 3 = 2x + 9",
        "answer": 4,
        "answer_display": "x = 4",
        "steps": [
            ("Start with the equation", "5x − 3 = 2x + 9"),
            ("Subtract 2x from both sides to collect x terms on the left", "5x − 2x − 3 = 9  →  3x − 3 = 9"),
            ("Add 3 to both sides", "3x − 3 + 3 = 9 + 3  →  3x = 12"),
            ("Divide both sides by 3", "x = 4"),
            ("Check: 5(4) − 3 = 17  and  2(4) + 9 = 17 ✓", "Both sides equal 17"),
        ],
    },
    {
        "topic": "Factoring",
        "question": "Factor the expression: x² + 5x + 6",
        "answer": "(x+2)(x+3)",
        "answer_display": "(x + 2)(x + 3)",
        "steps": [
            ("Start with the quadratic", "x² + 5x + 6"),
            ("Find two numbers that multiply to 6 and add to 5", "2 × 3 = 6  and  2 + 3 = 5 ✓"),
            ("Write the factored form using those numbers", "(x + 2)(x + 3)"),
            ("Verify by expanding: (x+2)(x+3)", "x² + 3x + 2x + 6 = x² + 5x + 6 ✓"),
        ],
    },
    {
        "topic": "Slope of a Line",
        "question": "What is the slope of the line through (2, 3) and (6, 11)?",
        "answer": 2,
        "answer_display": "slope = 2",
        "steps": [
            ("Use the slope formula", "m = (y₂ − y₁) / (x₂ − x₁)"),
            ("Substitute the points (2, 3) and (6, 11)", "m = (11 − 3) / (6 − 2)"),
            ("Simplify the numerator and denominator", "m = 8 / 4"),
            ("Divide", "m = 2"),
        ],
    },
    {
        "topic": "Inequalities",
        "question": "Solve for x: 3x + 4 < 19  (enter the largest integer solution)",
        "answer": 4,
        "answer_display": "x < 5, so largest integer = 4",
        "steps": [
            ("Start with the inequality", "3x + 4 < 19"),
            ("Subtract 4 from both sides", "3x < 15"),
            ("Divide both sides by 3", "x < 5"),
            ("The largest integer less than 5 is 4", "Answer: 4"),
        ],
    },
    {
        "topic": "Systems of Equations",
        "question": "Solve: x + y = 10  and  x − y = 4.  What is x?",
        "answer": 7,
        "answer_display": "x = 7",
        "steps": [
            ("Write the two equations", "Eq 1: x + y = 10\nEq 2: x − y = 4"),
            ("Add the equations to eliminate y", "(x + y) + (x − y) = 10 + 4  →  2x = 14"),
            ("Divide both sides by 2", "x = 7"),
            ("Find y using Eq 1: 7 + y = 10", "y = 3"),
            ("Check in Eq 2: 7 − 3 = 4 ✓", ""),
        ],
    },
    {
        "topic": "Quadratic Formula",
        "question": "Using the quadratic formula, solve x² − 5x + 6 = 0. What is the larger root?",
        "answer": 3,
        "answer_display": "x = 3",
        "steps": [
            ("Identify a, b, c from ax² + bx + c = 0", "a = 1, b = −5, c = 6"),
            ("Quadratic formula", "x = (−b ± √(b² − 4ac)) / 2a"),
            ("Calculate the discriminant: b² − 4ac", "(−5)² − 4(1)(6) = 25 − 24 = 1"),
            ("Apply the formula", "x = (5 ± √1) / 2 = (5 ± 1) / 2"),
            ("Two solutions", "x = (5+1)/2 = 3  or  x = (5−1)/2 = 2"),
            ("The larger root is 3", "x = 3"),
        ],
    },
    {
        "topic": "Exponent Rules",
        "question": "Simplify: x³ · x⁴ = x^?  (enter the exponent)",
        "answer": 7,
        "answer_display": "x⁷  (exponent = 7)",
        "steps": [
            ("Product rule: when multiplying same base, add the exponents", "xᵃ · xᵇ = xᵃ⁺ᵇ"),
            ("Apply the rule", "x³ · x⁴ = x³⁺⁴"),
            ("Add the exponents", "x⁷"),
        ],
    },
]


def normalize(val):
    """Normalize answer strings for comparison."""
    return str(val).replace(" ", "").lower()


def check_answer(user_input, correct):
    return normalize(user_input) == normalize(correct)


def init_state():
    if "quiz_started" not in st.session_state:
        st.session_state.quiz_started = False
    if "questions" not in st.session_state:
        st.session_state.questions = []
    if "current_q" not in st.session_state:
        st.session_state.current_q = 0
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "submitted" not in st.session_state:
        st.session_state.submitted = False
    if "user_answer" not in st.session_state:
        st.session_state.user_answer = ""
    if "was_correct" not in st.session_state:
        st.session_state.was_correct = None
    if "show_steps" not in st.session_state:
        st.session_state.show_steps = False
    if "quiz_done" not in st.session_state:
        st.session_state.quiz_done = False
    if "num_questions" not in st.session_state:
        st.session_state.num_questions = 5


def reset_quiz():
    for key in ["quiz_started", "questions", "current_q", "score",
                "submitted", "user_answer", "was_correct", "show_steps", "quiz_done"]:
        if key in st.session_state:
            del st.session_state[key]


init_state()

st.title("📐 Algebra Quiz")

# ── Start screen ──────────────────────────────────────────────────────────────
if not st.session_state.quiz_started:
    st.markdown(
        "Test your algebra skills! Choose how many questions, then work through "
        "each one. If you get one wrong, we'll walk you through the solution step by step."
    )
    st.session_state.num_questions = st.slider(
        "Number of questions", min_value=3, max_value=len(QUESTIONS), value=5
    )
    if st.button("Start Quiz", type="primary"):
        st.session_state.questions = random.sample(QUESTIONS, st.session_state.num_questions)
        st.session_state.quiz_started = True
        st.rerun()
    st.stop()

# ── Quiz done screen ───────────────────────────────────────────────────────────
if st.session_state.quiz_done:
    total = len(st.session_state.questions)
    score = st.session_state.score
    pct = round(score / total * 100)

    if pct == 100:
        grade_msg = "🏆 Perfect score! Outstanding work!"
    elif pct >= 80:
        grade_msg = "🎉 Great job! You really know your algebra."
    elif pct >= 60:
        grade_msg = "👍 Good effort! Review the topics you missed."
    else:
        grade_msg = "📚 Keep practicing — you'll get there!"

    st.subheader("Quiz Complete!")
    st.metric("Your Score", f"{score} / {total}", f"{pct}%")
    st.markdown(grade_msg)

    if st.button("Play Again", type="primary"):
        reset_quiz()
        st.rerun()
    st.stop()

# ── Active quiz ────────────────────────────────────────────────────────────────
q_idx = st.session_state.current_q
total = len(st.session_state.questions)
q = st.session_state.questions[q_idx]

# Progress bar
progress = q_idx / total
st.progress(progress, text=f"Question {q_idx + 1} of {total}  |  Score: {st.session_state.score}")

st.markdown(f"**Topic:** {q['topic']}")
st.markdown(f"### {q['question']}")

# Answer form — disabled once submitted
with st.form("answer_form"):
    user_input = st.text_input(
        "Your answer:",
        value=st.session_state.user_answer,
        disabled=st.session_state.submitted,
        placeholder="Type your answer here…",
    )
    submit_btn = st.form_submit_button(
        "Submit",
        disabled=st.session_state.submitted,
        type="primary",
    )

if submit_btn and not st.session_state.submitted:
    if not user_input.strip():
        st.warning("Please enter an answer before submitting.")
    else:
        correct = check_answer(user_input, q["answer"])
        st.session_state.submitted = True
        st.session_state.user_answer = user_input
        st.session_state.was_correct = correct
        st.session_state.show_steps = not correct
        if correct:
            st.session_state.score += 1
        st.rerun()

# Feedback after submission
if st.session_state.submitted:
    if st.session_state.was_correct:
        st.success(f"✅ Correct! The answer is **{q['answer_display']}**.")
    else:
        st.error(
            f"❌ Not quite. The correct answer is **{q['answer_display']}**. "
            f"You entered: *{st.session_state.user_answer}*"
        )

        if st.session_state.show_steps:
            st.markdown("#### Step-by-step solution")
            for i, (label, detail) in enumerate(q["steps"], 1):
                with st.expander(f"Step {i}: {label}", expanded=True):
                    if detail:
                        st.markdown(f"`{detail}`")

    # Next / Finish button
    is_last = q_idx + 1 >= total
    btn_label = "Finish Quiz" if is_last else "Next Question →"
    if st.button(btn_label, type="primary"):
        if is_last:
            st.session_state.quiz_done = True
        else:
            st.session_state.current_q += 1
            st.session_state.submitted = False
            st.session_state.user_answer = ""
            st.session_state.was_correct = None
            st.session_state.show_steps = False
        st.rerun()
