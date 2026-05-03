import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Ex9: Derivatives")

func_choice = st.selectbox(
    "Select Function",
    [
        "x^2 * e^(-x)",
        "sin(x)",
        "cos(x)",
        "x^3",
        "ln(x+1)",
    ],
)

x_min = st.slider("X min", 0.0, 5.0, 0.0)
x_max = st.slider("X max", 1.0, 10.0, 5.0)
n_points = st.slider("Number of points", 50, 500, 100)

if st.button("Calculate"):
    x = np.linspace(x_min, x_max, n_points)

    if func_choice == "x^2 * e^(-x)":
        f = x**2 * np.exp(-x)
        df = np.gradient(f, x)
        exact_df = (2 * x - x**2) * np.exp(-x)
    elif func_choice == "sin(x)":
        f = np.sin(x)
        df = np.gradient(f, x)
        exact_df = np.cos(x)
    elif func_choice == "cos(x)":
        f = np.cos(x)
        df = np.gradient(f, x)
        exact_df = -np.sin(x)
    elif func_choice == "x^3":
        f = x**3
        df = np.gradient(f, x)
        exact_df = 3 * x**2
    elif func_choice == "ln(x+1)":
        x = np.linspace(0.01, x_max, n_points)
        f = np.log(x + 1)
        df = np.gradient(f, x)
        exact_df = 1 / (x + 1)

    error = np.mean(np.abs(df - exact_df))

    st.markdown("### Results")
    st.write(f"**Max numerical derivative:** {np.max(np.abs(df)):.4f}")
    st.write(f"**Mean error vs exact:** {error:.6f}")
    st.write(f"**First 5 f(x) values:** {np.round(f[:5], 4)}")
    st.write(f"**First 5 f'(x) values:** {np.round(df[:5], 4)}")

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x, f, "b", linewidth=2, label="f(x)")
    ax.plot(x, df, "r--", linewidth=2, label="f'(x) (numerical)")
    ax.plot(x, exact_df, "g:", linewidth=1, label="f'(x) (exact)")
    ax.set_title(f"f(x) = {func_choice} and its derivative")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)
