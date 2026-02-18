import streamlit as st

from ml_learn.content import TOPIC_MAP, TOPIC_NAMES
from ml_learn.examples import run_example
from ml_learn.exporter import build_notes_doc
from ml_learn.quiz_bank import QUIZ_QUESTIONS

st.set_page_config(page_title="DS + ML Learning Lab", layout="wide")
st.title("Data Science + ML Learning Lab")
st.caption("Local-first interactive learning experience")

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False

selected_topic = st.sidebar.selectbox("Choose topic", TOPIC_NAMES)
st.sidebar.markdown("### Learning Path")
for i, t in enumerate(TOPIC_NAMES, 1):
    st.sidebar.write(f"{i}. {t}")

tab_learn, tab_commands, tab_quiz, tab_notes = st.tabs(
    ["Theory + Example", "Commands", "Quiz", "Notes Export (.docx)"]
)

with tab_learn:
    topic = TOPIC_MAP[selected_topic]
    st.subheader(f"{selected_topic}: Theory")
    for line in topic["theory"]:
        st.write(f"- {line}")

    st.subheader("Runnable Example (with output)")
    run_example(selected_topic)

with tab_commands:
    topic = TOPIC_MAP[selected_topic]
    st.subheader(f"{selected_topic}: Command Cheat Sheet")
    st.code("\n".join(topic["commands"]), language="python")
    st.info("Copy these commands into a notebook or Python shell to practice.")

with tab_quiz:
    st.subheader("Multiple Choice Quiz")
    topic_questions = [q for q in QUIZ_QUESTIONS if q["topic"] == selected_topic]
    if not topic_questions:
        st.info("Quiz questions for this topic will be added in the next iteration.")
    else:
        user_answers = []
        for i, q in enumerate(topic_questions):
            st.markdown(f"**Q{i + 1}. {q['question']}**")
            user_answers.append(st.radio("Select one", q["options"], key=f"quiz_{selected_topic}_{i}"))

        if st.button("Submit Quiz"):
            score = 0
            for i, q in enumerate(topic_questions):
                selected = user_answers[i]
                correct = q["options"][q["answer"]]
                if selected == correct:
                    score += 1
            st.session_state.quiz_submitted = True
            st.session_state.quiz_score = (score, len(topic_questions))

        if st.session_state.quiz_submitted:
            score, total = st.session_state.quiz_score
            st.success(f"Score: {score}/{total}")
            for i, q in enumerate(topic_questions):
                st.write(f"Q{i + 1} answer: {q['options'][q['answer']]}")
                st.caption(q["explanation"])

with tab_notes:
    st.subheader("Export Notes to Word")
    title = st.text_input("Document title", value="My Data Science & ML Notes")
    notes = st.text_area("Your notes", height=220, placeholder="Write what you learned here...")

    docx_bytes = build_notes_doc(title=title, topic=selected_topic, notes=notes)
    st.download_button(
        label="Download .docx",
        data=docx_bytes,
        file_name=f"{selected_topic.lower().replace(' ', '_')}_notes.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )

st.divider()
st.markdown("### Next planned additions")
st.write("- Interactive coding exercises with hidden tests")
st.write("- Progress tracking and difficulty levels")
st.write("- Optional local AI tutor (Ollama-compatible free models)")
