import streamlit as st
import numpy as np

st.title("Ex4: Vector Operations")

n = st.slider("Enter n (max value)", 5, 50, 20)

if st.button("Calculate"):
    v = np.arange(1, n + 1)
    vp = v[v % 2 == 0]

    v_sum = np.sum(vp)
    v_mean = np.mean(vp)
    v_std = np.std(vp)
    v_reversed = v[::-1]

    st.markdown("### Results")
    st.write(f"**Original Vector (1 to {n}):**")
    st.write(v)

    st.write(f"**Even Numbers:**")
    st.write(vp)

    st.write(f"**Sum of even numbers:** {v_sum}")
    st.write(f"**Mean:** {v_mean:.2f}")
    st.write(f"**Standard Deviation:** {v_std:.4f}")

    st.write("**Reversed Vector:**")
    st.write(v_reversed)
