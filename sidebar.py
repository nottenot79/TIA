import streamlit as st

def get_exercises():
    return [
        ("Ex1: 2D Plotting", "pages/ex1_2d_plotting.py"),
        ("Ex2: 3D Plotting", "pages/ex2_3d_plotting.py"),
        ("Ex3: Matrix Operations", "pages/ex3_matrix.py"),
        ("Ex4: Vector Operations", "pages/ex4_vector.py"),
        ("Ex5: Matrix Analysis", "pages/ex5_matrix_analysis.py"),
        ("Ex6: Grade/Mention", "pages/ex6_grade.py"),
        ("Ex7: Series Sum", "pages/ex7_series.py"),
        ("Ex8: Vector Stats", "pages/ex8_stats.py"),
        ("Ex9: Derivatives", "pages/ex9_derivatives.py"),
        ("Ex10: Temperature Data", "pages/ex10_temperature.py"),
        ("Ex11: Student Grades", "pages/ex11_grades.py"),
        ("Ex12: Jacobi Method", "pages/ex12_jacobi.py"),
        ("Ex13: Simpson Integration", "pages/ex13_simpson.py"),
        ("Ex14: Newton Interpolation", "pages/ex14_newton.py"),
    ]

def setup_sidebar():
    st.sidebar.title("TP1 - Exercises")
    for label, page in get_exercises():
        st.sidebar.page_link(page, label=label)
