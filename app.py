
import streamlit as st
import sqlite3
import pandas as pd

# ---------------- DATABASE CONNECTION ----------------

conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")
conn.commit()


# ---------------- STREAMLIT UI ----------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.write("Manage student records using Streamlit and SQLite3.")

st.divider()

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Operation",
    ["View Students", "Add Student", "Update Student", "Delete Student"]
)


# ---------------- CREATE ----------------

if menu == "Add Student":

    st.subheader("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1, max_value=100, step=1)
        course = st.text_input("Course")
        email = st.text_input("Email")

        submit = st.form_submit_button("Add Student")

        if submit:

            if name and course and email:

                cursor.execute("""
                    INSERT INTO students (name, age, course, email)
                    VALUES (?, ?, ?, ?)
                """, (name, age, course, email))

                conn.commit()

                st.success("Student added successfully!")

            else:
                st.error("Please fill all the fields.")


# ---------------- READ ----------------

elif menu == "View Students":

    st.subheader("📋 All Student Records")

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    if data:

        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Age", "Course", "Email"]
        )

        st.dataframe(df, use_container_width=True)

        st.info(f"Total Students: {len(data)}")

    else:
        st.warning("No student records found.")


# ---------------- UPDATE ----------------

elif menu == "Update Student":

    st.subheader("✏️ Update Student Details")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (selected_id,)
        )

        student = cursor.fetchone()

        with st.form("update_student_form"):

            name = st.text_input("Student Name", value=student[1])
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=student[2]
            )
            course = st.text_input("Course", value=student[3])
            email = st.text_input("Email", value=student[4])

            update = st.form_submit_button("Update Student")

            if update:

                if name and course and email:

                    cursor.execute("""
                        UPDATE students
                        SET name = ?, age = ?, course = ?, email = ?
                        WHERE id = ?
                    """, (name, age, course, email, selected_id))

                    conn.commit()

                    st.success("Student updated successfully!")

                else:
                    st.error("Please fill all the fields.")

    else:
        st.warning("No students available to update.")


# ---------------- DELETE ----------------

elif menu == "Delete Student":

    st.subheader("🗑️ Delete Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        student_ids = [student[0] for student in students]

        selected_id = st.selectbox(
            "Select Student ID to Delete",
            student_ids
        )

        student = next(
            s for s in students if s[0] == selected_id
        )

        st.write("Student Name:", student[1])
        st.write("Course:", student[3])
        st.write("Email:", student[4])

        if st.button("Delete Student"):

            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (selected_id,)
            )

            conn.commit()

            st.success("Student deleted successfully!")

    else:
        st.warning("No students available to delete.")


# ---------------- FOOTER ----------------

st.divider()
st.caption("Student Management System | Python + Streamlit + SQLite3")
