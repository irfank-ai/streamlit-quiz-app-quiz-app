import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="🧠 JavaScript Quiz", layout="centered")
st.title("🧠 JavaScript Quiz for Grade 09")
st.markdown("Answer all 10 questions and check your score at the end. Teacher can view results of each student.")

# Ask for student name
student_name = st.text_input("👤 Enter your name:")

# Question list with options and correct answers
questions = [
    {
        "question": "1. What is JavaScript mainly used for?",
        "options": ["Styling web pages", "Making web pages interactive", "Creating databases", "Writing emails"],
        "answer": "Making web pages interactive"
    },
    {
        "question": "2. Which symbol is used to write a single-line comment in JavaScript?",
        "options": ["<!-- -->", "/* */", "#", "//"],
        "answer": "//"
    },
    {
        "question": "3. Which of the following is a correct way to declare a variable in JavaScript?",
        "options": ["let name = \"Ali\";", "int name = \"Ali\";", "String name = Ali;", "var: name = 'Ali'"],
        "answer": "let name = \"Ali\";"
    },
    {
        "question": "4. How do you display something on the screen in JavaScript?",
        "options": ["print()", "echo()", "console.log()", "show()"],
        "answer": "console.log()"
    },
    {
        "question": "5. Which one is a JavaScript data type?",
        "options": ["banana", "integer", "text", "boolean"],
        "answer": "boolean"
    },
    {
        "question": "6. What will 5 + '5' result in?",
        "options": ["10", "55", "Error", "undefined"],
        "answer": "55"
    },
    {
        "question": "7. How do you write a function in JavaScript?",
        "options": ["def myFunction() {}", "function myFunction() {}", "func myFunction[]", "function: myFunction()"],
        "answer": "function myFunction() {}"
    },
    {
        "question": "8. Which of these runs JavaScript in the browser?",
        "options": ["Java", "HTML", "Web server", "Web browser"],
        "answer": "Web browser"
    },
    {
        "question": "9. What does alert(\"Hello\") do?",
        "options": ["Prints Hello in the console", "Shows a pop-up box with Hello", "Displays Hello on the page", "Starts the webpage"],
        "answer": "Shows a pop-up box with Hello"
    },
    {
        "question": "10. What is the result of typeof 7?",
        "options": ["number", "text", "7", "undefined"],
        "answer": "number"
    },
]

# Display questions and store user answers
score = 0
user_answers = []

for idx, q in enumerate(questions):
    st.markdown(f"#### {q['question']}")
    user_choice = st.radio("", q['options'], key=f"q{idx}")
    user_answers.append(user_choice)

# Buttons
col1, col2 = st.columns([1, 1])

with col1:
    submit = st.button("✅ Submit Quiz")
with col2:
    retry = st.button("🔁 Retry")

# Evaluate score
if submit:
    if not student_name.strip():
        st.error("Please enter your name before submitting.")
    else:
        for i in range(len(questions)):
            if user_answers[i] == questions[i]['answer']:
                score += 1

        st.markdown("---")
        st.success(f"✅ {student_name}, Your Score: {score}/10")

        if score == 10:
            st.balloons()
            st.info("🎉 Perfect score! You're a JavaScript whiz!")
        elif score >= 7:
            st.info("👍 Great job! You know your basics.")
        elif score >= 4:
            st.warning("📘 Not bad, but you could study a bit more.")
        else:
            st.error("❗Keep practicing. JavaScript takes time to master.")

        # Show correct and incorrect answers
        st.markdown("---")
        st.subheader("📝 Review Your Answers")
        for i in range(len(questions)):
            is_correct = user_answers[i] == questions[i]['answer']
            result_text = "✅ Correct" if is_correct else f"❌ Wrong (Correct: {questions[i]['answer']})"
            st.markdown(f"**Q{i+1}:** {questions[i]['question']}  ")
            st.markdown(f"Your Answer: `{user_answers[i]}`  ")
            st.markdown(result_text)
            st.markdown("---")

        # Save to CSV
        results_file = "student_results.csv"
        result_row = {"Name": student_name, "Score": score}

        if os.path.exists(results_file):
            df = pd.read_csv(results_file)
            df = df.append(result_row, ignore_index=True)
        else:
            df = pd.DataFrame([result_row])

        df.to_csv(results_file, index=False)
        st.success("✅ Result saved to student_results.csv")

# Clear session state if retry is clicked
if retry:
    for i in range(len(questions)):
        st.session_state.pop(f"q{i}", None)
    st.experimental_rerun()
