import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Ex11: Student Grades")

st.markdown("Analyze student grades data")

seed = st.number_input("Random seed", value=42)
if seed > 0:
    np.random.seed(int(seed))

n_students = st.slider("Number of students", 5, 100, 30)
n_exams = st.slider("Number of exams", 2, 10, 5)
grade_min = st.number_input("Min grade", value=0)
grade_max = st.number_input("Max grade", value=20)

if st.button("Generate & Calculate"):
    grades = np.random.randint(grade_min, grade_max + 1, (n_students, n_exams))
    student_means = np.mean(grades, axis=1)
    exam_means = np.mean(grades, axis=0)

    sorted_means = np.sort(student_means)[::-1]
    sorted_indices = np.argsort(student_means)[::-1]

    st.markdown("### Results")
    st.write(f"**Number of students:** {n_students}")
    st.write(f"**Number of exams:** {n_exams}")
    st.write(f"**Overall average:** {np.mean(student_means):.2f}")
    st.write(
        f"**Highest average:** {sorted_means[0]:.2f} (Student {sorted_indices[0] + 1})"
    )
    st.write(
        f"**Lowest average:** {sorted_means[-1]:.2f} (Student {sorted_indices[-1] + 1})"
    )
    st.write(f"**Exam averages:** {np.round(exam_means, 2)}")

    col1, col2 = st.columns(2)
    with col1:
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.hist(student_means, bins=10, edgecolor="black")
        ax.set_title("Distribution of Student Means")
        ax.set_xlabel("Average")
        ax.set_ylabel("Count")
        ax.grid(True)
        st.pyplot(fig)
    with col2:
        fig2, ax2 = plt.subplots(figsize=(5, 4))
        ax2.bar(range(1, n_exams + 1), exam_means)
        ax2.set_title("Average per Exam")
        ax2.set_xlabel("Exam")
        ax2.set_ylabel("Average")
        ax2.set_xticks(range(1, n_exams + 1))
        ax2.grid(True)
        st.pyplot(fig2)
