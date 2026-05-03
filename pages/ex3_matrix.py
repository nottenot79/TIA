import streamlit as st
import numpy as np

st.title("Ex3: Matrix Operations")

st.markdown("### Enter Matrix A (4x4)")

rows = 4
cols = 4

cols_ui = st.columns(4)
A_vals = []
for j in range(cols):
    with cols_ui[j]:
        st.markdown(f"**Column {j + 1}**")
        row_vals = []
        for i in range(rows):
            val = st.number_input(
                f"A[{i + 1},{j + 1}]", value=float(i == j), step=1.0, key=f"a{i}{j}"
            )
            row_vals.append(val)
        A_vals.append(row_vals)

A = np.array(A_vals).T

st.markdown("### Enter Vector B (4x1)")
b_vals = []
for i in range(4):
    b_val = st.number_input(f"B[{i + 1}]", value=1.0, step=1.0, key=f"b{i}")
    b_vals.append(b_val)
B = np.array(b_vals)

if st.button("Calculate"):
    st.markdown("### Results")
    st.write("**Matrix A:**")
    st.write(A)
    st.write("**Vector B:**")
    st.write(B)

    A_trans = A.T
    st.write("**Transpose of A:**")
    st.write(A_trans)

    det_A = np.linalg.det(A)
    st.write(f"**Determinant of A:** {det_A:.4f}")

    if abs(det_A) > 1e-10:
        A_inv = np.linalg.inv(A)
        st.write("**Inverse of A:**")
        st.write(np.round(A_inv, 4))
    else:
        st.warning("Matrix is not invertible (det ≈ 0)")

    if abs(det_A) > 1e-10:
        X = np.linalg.solve(A, B)
        st.write("**Solution X (AX = B):**")
        st.write(np.round(X, 4))
        st.write("**Verification (AX):")
        st.write(np.round(A @ X, 4))
