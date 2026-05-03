import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Ex14: Newton Interpolation")

st.markdown("### Input Data Points")
col1, col2 = st.columns(2)
with col1:
    x_input = st.text_input("X values (comma separated)", "0, 1, 2, 3, 4")
with col2:
    y_input = st.text_input("Y values (comma separated)", "-0.5, 0.5, 5.5, 20.5, 51.5")

try:
    X = np.array([float(x.strip()) for x in x_input.split(",")])
    Y = np.array([float(y.strip()) for y in y_input.split(",")])

    if len(X) != len(Y):
        st.error("X and Y must have the same number of values")
    else:
        st.write(f"**Points:** {list(zip(X, Y))}")

        n = len(X)
        D = np.zeros((n, n))
        D[:, 0] = Y

        for j in range(1, n):
            for i in range(n - j):
                D[i, j] = (D[i + 1, j - 1] - D[i, j - 1]) / (X[i + j] - X[i])

        st.markdown("### Divided Difference Table")
        st.write(D)

        st.markdown("### Newton Coefficients")
        coeffs = D[0, :]
        st.write(coeffs)

        if st.button("Plot Interpolation"):
            xx = np.linspace(min(X), max(X), 200)
            P = np.zeros_like(xx)

            for k in range(n):
                term = D[0, k]
                for m in range(k):
                    term *= xx - X[m]
                P += term

            fig, ax = plt.subplots(figsize=(10, 6))
            ax.plot(xx, P, "b-", linewidth=2, label="Interpolation Polynomial")
            ax.plot(X, Y, "ro", markersize=8, markerfacecolor="r", label="Data Points")
            ax.set_title("Newton Interpolation Polynomial")
            ax.set_xlabel("X")
            ax.set_ylabel("P(X)")
            ax.legend()
            ax.grid(True)
            st.pyplot(fig)

except Exception as e:
    st.error(f"Error: {e}")
