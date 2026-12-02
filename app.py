import streamlit as st
import pandas as pd
import os
import io
import streamlit as st
if "admin"not in st.session_state:
   st.session_state["admin"]=False
st.set_page_config(
    page_title="Student Feedback Analysis",
    page_icon="🎓"
)

st.title("🎓 Student Feedback Analysis System")
st.write("MCA First Year Mini Project")

st.header("Student Feedback Form")

name = st.text_input("Student Name")

course = st.selectbox(
    "Select Course",
    ["MCA", "MBA", "BCA", "BBA"]
)

teaching = st.slider(
    "Teaching Quality Rating",
    1, 5, 3
)

library = st.slider(
    "Library Facilities Rating",
    1, 5, 3
)

lab = st.slider(
    "Computer Lab Rating",
    1, 5, 3
)

comments = st.text_area("Your Suggestions")

if st.button("Submit Feedback"):

    if name.strip():

        new_data = pd.DataFrame([{
            "Student Name": name,
            "Course": course,
            "Teaching": teaching,
            "Library": library,
            "Computer Lab": lab,
            "Comments": comments
        }])

        file = "feedback.csv"

        if os.path.exists(file):
            old_data = pd.read_csv(file)
            new_data = pd.concat(
                [old_data, new_data],
                ignore_index=True
            )

        new_data.to_csv(file, index=False)

        st.success("Feedback Saved Successfully!")

    else:
        st.warning("Please enter your name.")

if os.path.exists("feedback.csv"):
    if os.path.exists("feedback.csv"):
     if os.path.exists("feedback.csv"):
      data = pd.read_csv("feedback.csv")

    st.header("📊 Feedback Analysis Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Responses", len(data))
    col2.metric("Teaching Average", round(data["Teaching"].mean(), 2))
    col3.metric("Library Average", round(data["Library"].mean(), 2))

    st.subheader("Rating Analysis")

    chart_data = data[["Teaching", "Library", "Computer Lab"]].mean()
    st.bar_chart(chart_data)

    st.subheader("All Student Responses")
    st.dataframe(data)

    excel_file = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Feedback CSV",
        excel_file,
        "Student_Feedback_Report.csv",
        "text/csv"
    )

excel_buffer = io.BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
    data.to_excel(writer, index=False, sheet_name="Feedback")

st.download_button(
    label="Download Excel Report",
    data=excel_buffer.getvalue(),
    file_name="Student_Feedback_Report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
st.sidebar.title("🔐 Admin Panel")

password = st.sidebar.text_input(
    "Enter Admin Password",
    type="password"
)

if st.sidebar.button("Admin Login"):

    if password == "MCA123":
        st.session_state["admin"] = True
        st.sidebar.success("Login Successful!")

    else:
        st.sidebar.error("Incorrect Password")

if st.session_state.get("admin", False):
    st.header("👨‍💻 Admin Dashboard")
    st.write("Welcome Admin!")
    st.write("Total Student Responses:", len(data))
    st.dataframe(data)