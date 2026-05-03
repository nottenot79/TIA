import streamlit as st
import numpy as np

st.title("Ex12: Jacobi Method")

st.markdown("Solving AX = B using Jacobi iterative method")

st.markdown("### Enter Matrix A (3x3)")
cols = st.columns(3)
A_vals = []
for j in range(3):
    with cols[j]:
        st.markdown(f"**Col {j + 1}**")
        row_vals = []
        for i in range(3):
            default = 1.0 if i == j else 0.0
            if i == 0 and j == 0:
                default = 1.0
            if i == 0 and j == 1:
                default = 2.0
            if i == 0 and j == 2:
                default = 3.0
            if i == 1 and j == 0:
                default = 2.0
            if i == 1 and j == 1:
                default = 1.0
            if i == 1 and j == 2:
                default = 2.0
            if i == 2 and j == 0:
                default = 3.0
            if i == 2 and j == 1:
                default = 2.0
            if i == 2 and j == 2:
                default = 1.0
            val = st.number_input(
                f"A[{i + 1},{j + 1}]",
                value=float(default),
                step=1.0,
                key=f"jacobi_a{i}{j}",
            )
            row_vals.append(val)
        A_vals.append(row_vals)
A = np.array(A_vals).T

st.markdown("### Enter Vector B (3x1)")
b_vals = []
for i in range(3):
    default = 14 if i == 0 else (10 if i == 1 else 10)
    b_val = st.number_input(
        f"B[{i + 1}]", value=float(default), step=1.0, key=f"jacobi_b{i}"
    )
    b_vals.append(b_val)
B = np.array(b_vals)

st.write("**Matrix A:**")
st.write(A)
st.write("**Vector B:**")
st.write(B)

iterations = st.slider("Number of iterations", 10, 200, 50)

if st.button("Solve"):
    x = np.zeros(3)
    for k in range(iterations):
        for i in range(3):
            sigma = A[i, :] @ x - A[i, i] * x[i]
            x[i] = (B[i] - sigma) / A[i, i]

    st.markdown("### Result")
    st.write("**Solution vector x:**")
    st.write(np.round(x, 6))
    st.write("**Verification (AX):")
    st.write(np.round(A @ x, 6))
