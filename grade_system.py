import streamlit as st
import re

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="Student Grade Calculator",
    page_icon="🎓",
    layout="centered"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🎓 Student Grade Calculator")

st.write("Enter the student details and subject marks to calculate the result.")

# --------------------------------------------------
# STUDENT DETAILS
# --------------------------------------------------

st.subheader("👤 Student Details")

# --------------------------------------------------
# STUDENT NAME
# --------------------------------------------------

student_name = st.text_input(
    "Student Name",
    placeholder="Enter student name"
)

# Information message for name
st.info("ℹ️ Student name should contain alphabets and spaces only.")

# Validate student name immediately
if student_name:

    if not re.fullmatch(r"[A-Za-z ]+", student_name):
        st.error("❌ Invalid name! Please enter alphabets only.")

# --------------------------------------------------
# STANDARD
# --------------------------------------------------

standard = st.selectbox(
    "Standard",
    ["Select Standard"] + [str(i) for i in range(1, 11)]
)

st.info("ℹ️ Please select the student's standard from 1 to 10.")

# --------------------------------------------------
# SECTION
# --------------------------------------------------

section = st.selectbox(
    "Class Section",
    ["Select Section", "A", "B", "C", "D"]
)

st.info("ℹ️ Please select the class section from A to D.")

# --------------------------------------------------
# SUBJECT MARKS
# --------------------------------------------------

st.subheader("📚 Subject Marks")

st.info("ℹ️ Enter marks between 0 and 100 for each subject.")

# --------------------------------------------------
# TAMIL
# --------------------------------------------------

tamil = st.number_input(
    "Tamil",
    min_value=0,
    max_value=100,
    value=0
)

st.info("Tamil mark should be between 0 and 100.")

# --------------------------------------------------
# ENGLISH
# --------------------------------------------------

english = st.number_input(
    "English",
    min_value=0,
    max_value=100,
    value=0
)

st.info("English mark should be between 0 and 100.")

# --------------------------------------------------
# MATHS
# --------------------------------------------------

maths = st.number_input(
    "Maths",
    min_value=0,
    max_value=100,
    value=0
)

st.info("Maths mark should be between 0 and 100.")

# --------------------------------------------------
# SCIENCE
# --------------------------------------------------

science = st.number_input(
    "Science",
    min_value=0,
    max_value=100,
    value=0
)

st.info("Science mark should be between 0 and 100.")

# --------------------------------------------------
# SOCIAL
# --------------------------------------------------

social = st.number_input(
    "Social",
    min_value=0,
    max_value=100,
    value=0
)

st.info("Social mark should be between 0 and 100.")

# --------------------------------------------------
# CALCULATE RESULT BUTTON
# --------------------------------------------------

if st.button("🧮 Calculate Result"):

    # --------------------------------------------------
    # VALIDATE STUDENT NAME
    # --------------------------------------------------

    if student_name == "":
        st.warning("⚠️ Please enter the student name.")

    elif not re.fullmatch(r"[A-Za-z ]+", student_name):
        st.error("❌ Student name should contain alphabets only.")

    # --------------------------------------------------
    # VALIDATE STANDARD
    # --------------------------------------------------

    elif standard == "Select Standard":
        st.warning("⚠️ Please select the standard.")

    # --------------------------------------------------
    # VALIDATE SECTION
    # --------------------------------------------------

    elif section == "Select Section":
        st.warning("⚠️ Please select the class section.")

    else:

        # --------------------------------------------------
        # CALCULATE TOTAL
        # --------------------------------------------------

        total = tamil + english + maths + science + social

        # --------------------------------------------------
        # CALCULATE AVERAGE
        # --------------------------------------------------

        average = total / 5

        # --------------------------------------------------
        # CALCULATE GRADE
        # --------------------------------------------------

        if average >= 90:
            grade = "A"

        elif average >= 80:
            grade = "B"

        elif average >= 70:
            grade = "C"

        elif average >= 60:
            grade = "D"

        else:
            grade = "E"

        # --------------------------------------------------
        # CALCULATE PASS / FAIL
        # --------------------------------------------------

        # Student must score at least 35 in every subject
        if (
            tamil >= 35
            and english >= 35
            and maths >= 35
            and science >= 35
            and social >= 35
        ):
            result = "PASS"
        else:
            result = "FAIL"

        # --------------------------------------------------
        # DISPLAY RESULT
        # --------------------------------------------------

        st.success("✅ Result Generated Successfully!")

        st.subheader("📋 Student Result")

        # Student information
        st.write("**Student Name:**", student_name)
        st.write("**Standard:**", standard)
        st.write("**Section:**", section)

        # --------------------------------------------------
        # SUBJECT MARKS
        # --------------------------------------------------

        st.write("### 📚 Subject Marks")

        st.write("**Tamil:**", tamil)
        st.write("**English:**", english)
        st.write("**Maths:**", maths)
        st.write("**Science:**", science)
        st.write("**Social:**", social)

        # --------------------------------------------------
        # MARK SUMMARY
        # --------------------------------------------------

        st.write("### 📊 Mark Summary")

        st.write("**Total Marks:**", total, "/ 500")
        st.write("**Average:**", average)
        st.write("**Grade:**", grade)

        # --------------------------------------------------
        # PASS / FAIL
        # --------------------------------------------------

        if result == "PASS":
            st.success("🎉 Result: PASS")

        else:
            st.error("❌ Result: FAIL")