import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Ex13: Simpson Integration")

func_choice = st.selectbox(
    "Select Function",
    [
        "cos(x) * sin(x)",
        "x^2 * e^(-x)",
        "sin(x)",
        "cos(x)",
        "x^2",
        "1/(1+x^2)",
    ],
)

a = st.number_input("Lower bound (a)", value=0.0, step=0.1)
b = st.number_input("Upper bound (b)", value=np.pi, step=0.1)
n = st.slider("Number of subintervals (must be even)", 10, 200, 100, step=2)

if n % 2 != 0:
    n = n + 1
    st.info(f"Adjusted to {n} (must be even)")

if st.button("Calculate"):
    h = (b - a) / n
    x = np.arange(a, b + h, h)

    if func_choice == "cos(x) * sin(x)":
        y = np.cos(x) * np.sin(x)
    elif func_choice == "x^2 * e^(-x)":
        y = x**2 * np.exp(-x)
    elif func_choice == "sin(x)":
        y = np.sin(x)
    elif func_choice == "cos(x)":
        y = np.cos(x)
    elif func_choice == "x^2":
        y = x**2
    elif func_choice == "1/(1+x^2)":
        y = 1 / (1 + x**2)

    I = (h / 3) * (y[0] + y[-1] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-2:2]))

    st.markdown("### Results")
    st.write(f"**Integral result:** {I:.6f}")

    exact_vals = {
        "cos(x) * sin(x)": (np.sin(b) ** 2 - np.sin(a) ** 2) / 2,
        "x^2 * e^(-x)": 2
        - np.exp(-b) * (b**2 + 2 * b + 2)
        - (2 - np.exp(-a) * (a**2 + 2 * a + 2)),
        "sin(x)": -np.cos(b) + np.cos(a),
        "cos(x)": np.sin(b) - np.sin(a),
        "x^2": (b**3 - a**3) / 3,
        "1/(1+x^2)": np.arctan(b) - np.arctan(a),
    }
    exact = exact_vals.get(func_choice, 0)
    st.write(f"**Exact value:** {exact:.6f}")
    st.write(f"**Error:** {abs(I - exact):.6f}")

    fig, ax = plt.subplots(figsize=(10, 5))
    x_plot = np.linspace(a, b, 200)
    if func_choice == "cos(x) * sin(x)":
        y_plot = np.cos(x_plot) * np.sin(x_plot)
    elif func_choice == "x^2 * e^(-x)":
        y_plot = x_plot**2 * np.exp(-x_plot)
    elif func_choice == "sin(x)":
        y_plot = np.sin(x_plot)
    elif func_choice == "cos(x)":
        y_plot = np.cos(x_plot)
    elif func_choice == "x^2":
        y_plot = x_plot**2
    elif func_choice == "1/(1+x^2)":
        y_plot = 1 / (1 + x_plot**2)
    ax.plot(x_plot, y_plot, "b-", linewidth=2)
    ax.fill_between(x_plot, y_plot, alpha=0.3)
    ax.set_title(f"f(x) = {func_choice}")
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.grid(True)
    st.pyplot(fig)
