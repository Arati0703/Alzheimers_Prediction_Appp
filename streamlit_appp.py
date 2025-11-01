import streamlit as st

st.set_page_config(page_title="Alzheimer’s Risk Predictor", page_icon="🧠", layout="centered")

st.title("🧠 Alzheimer’s Disease Risk Prediction Web App")
st.markdown("### Welcome! Let's check your memory and lifestyle to estimate your Alzheimer’s risk.")

# ---------------------------
# MEMORY GAME SECTION
# ---------------------------

if "current_question" not in st.session_state:
    st.session_state.current_question = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "completed" not in st.session_state:
    st.session_state.completed = False

questions = [
    {"q": "What color was the start button shown earlier?", "options": ["Red", "Green", "Blue"], "answer": "Green"},
    {"q": "Which day comes after Wednesday?", "options": ["Monday", "Thursday", "Friday"], "answer": "Thursday"},
    {"q": "How many sides does a hexagon have?", "options": ["5", "6", "8"], "answer": "6"},
    {"q": "Which animal is called the 'King of the Jungle'?", "options": ["Lion", "Tiger", "Elephant"], "answer": "Lion"},
    {"q": "Remember this number: 4279 (next question will ask)", "options": ["Okay!"], "answer": "Okay!"},
    {"q": "What was the number shown earlier?", "options": ["4729", "4279", "4297"], "answer": "4279"},
]

st.header("🎯 Memory Quiz")

if not st.session_state.completed:
    q = questions[st.session_state.current_question]
    st.subheader(f"Question {st.session_state.current_question + 1}: {q['q']}")
    choice = st.radio("Select your answer:", q["options"], key=f"q{st.session_state.current_question}")

    if st.button("Next"):
        if choice == q["answer"]:
            st.session_state.score += 1

        st.session_state.current_question += 1
        if st.session_state.current_question >= len(questions):
            st.session_state.completed = True
        st.rerun()

else:
    st.success(f"🎯 Your Memory Score: {st.session_state.score} / {len(questions)}")

    if st.session_state.score == 6:
        st.balloons()
        st.info("🌟 Excellent memory! You remembered everything perfectly!")
    elif st.session_state.score >= 4:
        st.info("💪 Good memory! Just a little more practice and you’ll ace it!")
    else:
        st.warning("🧩 Keep practicing memory games to strengthen your recall!")

    if st.button("Restart Quiz"):
        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.completed = False
        st.rerun()

# ---------------------------
# USER INPUT SECTION
# ---------------------------

st.divider()
st.header("📋 Lifestyle & Health Details")

st.markdown("Please select your details below:")

age = st.selectbox("Age group:", ["Below 40", "40-59", "60 and above"])
sleep = st.selectbox("Average sleep per night:", ["Less than 5 hours", "5-7 hours", "7+ hours"])
activity = st.selectbox("Physical activity level:", ["Low", "Moderate", "High"])
diet = st.selectbox("Diet quality:", ["Unhealthy", "Average", "Healthy"])
stress = st.selectbox("Stress level:", ["High", "Medium", "Low"])
family_history = st.selectbox("Family history of Alzheimer’s:", ["Yes", "No"])
mood = st.selectbox("Current mood:", ["Sad / Irritable", "Normal", "Happy"])
education = st.selectbox("Highest education level:", ["School", "College", "Postgraduate"])
memory_score = st.session_state.score  # auto from quiz

# ---------------------------
# PREDICTION LOGIC
# ---------------------------

if st.button("Predict Alzheimer’s Risk"):
    score = 0

    if age == "60 and above":
        score += 2
    if diet == "Unhealthy":
        score += 2
    if activity == "Low":
        score += 2
    if stress == "High":
        score += 1
    if family_history == "Yes":
        score += 2
    if education == "School":
        score += 1
    score += (6 - memory_score)

    # Show results
    st.divider()
    st.header("🧾 Prediction Result")

    if score <= 3:
        st.success("✅ **Low Risk of Alzheimer’s Disease**\n\nYour lifestyle and cognitive health suggest a **low risk**. Keep maintaining good habits — sleep well, stay active, and challenge your brain daily!")
        st.progress(30)
        st.caption("🌼 Every healthy habit strengthens your brain.")
    elif 4 <= score <= 6:
        st.warning("⚠️ **Moderate Risk Detected**\n\nSome lifestyle patterns may increase risk. Focus on balanced sleep, exercise, and positive mental activity to improve brain health.")
        st.progress(60)
        st.caption("💪 You’ve already taken a great step toward awareness!")
    else:
        st.error("🚨 **High Risk of Alzheimer’s Disease**\n\nYour inputs suggest a higher risk. Please consult a medical professional for further advice and lifestyle guidance.")
        st.progress(90)
        st.caption("🌻 Courage and early awareness are key to prevention.")




       
