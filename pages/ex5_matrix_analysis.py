import streamlit as st
import numpy as np

st.title("Ex5: Matrix Analysis")

threshold = st.number_input("Threshold value (replace < threshold with 0)", value=10)

if st.button("Generate & Calculate"):
    A = np.random.randint(0, 21, (5, 5))

    st.write("**Original Matrix (5x5, values 0-20):**")
    st.write(A)

    A_modified = A.copy()
    A_modified[A_modified < threshold] = 0

    st.write(f"**Modified Matrix (values < {threshold} replaced by 0):**")
    st.write(A_modified)

    main_diag = np.diag(A_modified)
    st.write("**Main Diagonal:**")
    st.write(main_diag)

    max_per_row = np.max(A_modified, axis=1)
    st.write("**Maximum of each row:**")
    st.write(max_per_row)

    matrix_rank = np.linalg.matrix_rank(A_modified)
    st.write(f"**Rank of matrix:** {matrix_rank}")
