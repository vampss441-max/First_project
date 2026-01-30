import streamlit as st
import pandas as pd

st.title("Student Performance Analyzer")

# 1. Student Name
name = st.text_input("Enter Student Name")

# 2. Marks
marks = st.number_input("Enter Marks", min_value=0, max_value=100)

# 3. Department (instead of Class Level)
department = st.selectbox(
    "Select Department",
    ["Computer Science", "Data Science", "AI", "Software Engineering"]
)

# 4. Subjects
subjects = st.multiselect(
    "Select Subjects",
    ["Math", "Statistics", "Python", "Machine Learning"]
)

# 5. Pass / Fail Check
check_status = st.checkbox("Check Pass / Fail")

status = ""
if check_status:
    if marks >= 50:
        status = "Pass"
        st.success("Student has PASSED")
    else:
        status = "Fail"
        st.error("Student has FAILED")

# 6. Submit Button
if st.button("Submit"):
    data = {
        "Name": [name],
        "Marks": [marks],
        "Department": [department],
        "Subjects": [", ".join(subjects)],
        "Status": [status]
    }

    df = pd.DataFrame(data)

    # 7. Display DataFrame
    st.dataframe(df)

