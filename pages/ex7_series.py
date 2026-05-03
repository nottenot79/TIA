import streamlit as st
import numpy as np

st.title("Ex7: Series Sum")

st.markdown("Calculate: S = Σ(1/k^p)")
st.markdown("Common cases: p=2 → π²/6 ≈ 1.644934, p=4 → π⁴/90 ≈ 1.082323")

p = st.number_input("Power p", value=2.0, step=0.5)
n = st.number_input("Number of terms n", min_value=1, max_value=10000, value=100)

theoretical_vals = {
    1: ("Divergent", float("inf")),
    2: ("π²/6", np.pi**2 / 6),
    3: ("ζ(3)", 1.2020569),
    4: ("π⁴/90", np.pi**4 / 90),
}

if st.button("Calculate"):
    if p <= 0:
        st.error("p must be positive")
    else:
        S = sum(1 / (k**p) for k in range(1, int(n) + 1))

        st.markdown("### Results")
        st.write(f"**Approximate value S:** {S:.6f}")

        if p in theoretical_vals:
            name, exact = theoretical_vals[p]
            if exact != float("inf"):
                st.write(f"**Theoretical value ({name}):** {exact:.6f}")
                st.write(f"**Error:** {abs(exact - S):.6f}")
            else:
                st.write(f"**Theoretical:** {name}")
        else:
            st.write(f"Sum after {n} terms = {S:.6f}")
