import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Ex10: Temperature Data")

st.markdown("Generate random temperature data")

seed = st.number_input("Random seed (optional)", value=42)
if seed > 0:
    np.random.seed(int(seed))

n = st.slider("Number of values", 10, 500, 100)
temp_min = st.number_input("Min temperature", value=15.0)
temp_max = st.number_input("Max temperature", value=35.0)

if st.button("Generate"):
    T = temp_min + (temp_max - temp_min) * np.random.rand(n)
    avg_temp = np.mean(T)
    std_temp = np.std(T)
    high_values = T[T > 30]

    st.markdown("### Results")
    st.write(f"**Average Temperature:** {avg_temp:.2f} °C")
    st.write(f"**Std Deviation:** {std_temp:.2f} °C")
    st.write(f"**Min:** {np.min(T):.2f} °C, **Max:** {np.max(T):.2f} °C")
    st.write(f"**Number of values > 30°C:** {len(high_values)}")
    if len(high_values) > 0:
        st.write(f"**Max high value:** {np.max(high_values):.2f} °C")

    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(T, linewidth=1.5)
    ax.axhline(y=30, color="r", linestyle="--", label="30°C threshold")
    ax.set_title("Temperature Evolution")
    ax.set_xlabel("Time")
    ax.set_ylabel("Temperature (°C)")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)
