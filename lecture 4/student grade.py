import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Grade System", layout="centered")

st.title("🎓 Student Grade System")
st.markdown("Enter student names and scores. Scores must be between 0 and 100.")

# Lists to store names and scores
if "names" not in st.session_state:
    st.session_state.names = []
if "scores" not in st.session_state:
    st.session_state.scores = []

# Input form
with st.form("student_form"):
    name = st.text_input("Student Name")
    score = st.text_input("Score (0-100)")
    submitted = st.form_submit_button("Add Student")
    
    if submitted:
        if name.lower() == "done":
            st.info("Finished entering students.")
        else:
            try:
                score_val = float(score)
                if score_val < 0 or score_val > 100:
                    st.warning("Score out of range! Must be 0-100.")
                else:
                    st.session_state.names.append(name)
                    st.session_state.scores.append(score_val)
                    st.success(f"Added {name} with score {score_val}")
            except ValueError:
                st.error("Invalid score! Enter a number.")

# Display the student table
if st.session_state.names:
    df = pd.DataFrame({
        "Student": st.session_state.names,
        "Score": st.session_state.scores
    })
    st.subheader("📋 Student Scores")
    st.table(df)

    # Metrics
    st.subheader("📊 Statistics")
    average = sum(st.session_state.scores) / len(st.session_state.scores)
    highest = max(st.session_state.scores)
    lowest = min(st.session_state.scores)
    total_students = len(st.session_state.scores)
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Average Score", f"{average:.2f}")
    col2.metric("Highest Score", f"{highest}")
    col3.metric("Lowest Score", f"{lowest}")
    col4.metric("Total Students", total_students)

# Reset button
if st.button("🔄 Reset Data"):
    st.session_state.names = []
    st.session_state.scores = []
    st.success("Data cleared!")
