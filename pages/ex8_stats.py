import streamlit as st
import numpy as np

st.title("Ex8: Vector Stats Function")

st.markdown("### Enter Vector Values")
input_str = st.text_input("Vector (comma separated)", "4, 8, 15, 16, 23, 42")

if st.button("Calculate"):
    try:
        v = np.array([float(x.strip()) for x in input_str.split(",")])

        st.markdown("### Results")
        st.write(f"**Vector:** {v}")
        st.write(f"**Size:** {len(v)}")
        st.write(f"**Minimum:** {np.min(v)}")
        st.write(f"**Maximum:** {np.max(v)}")
        st.write(f"**Sum:** {np.sum(v)}")
        st.write(f"**Mean:** {np.mean(v):.4f}")
        st.write(f"**Std Dev:** {np.std(v):.4f}")
        st.write(f"**Median:** {np.median(v):.4f}")
    except Exception as e:
        st.error(f"Error: {e}")

st.markdown("### Or Generate Random Vector")
n_gen = st.slider("Size", 5, 100, 10)
if st.button("Generate Random"):
    v = np.random.rand(n_gen) * 100
    st.write(f"**Generated:** {np.round(v, 2)}")
    st.write(
        f"**Min:** {np.min(v):.2f}, **Max:** {np.max(v):.2f}, **Mean:** {np.mean(v):.2f}"
    )
