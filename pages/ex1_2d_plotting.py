import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import math

st.title("Ex1: 2D Plotting")

function_choice = st.selectbox(
    "Select Function",
    [
        "f1: e^x - x + 1",
        "f2: (∫₀^π e^(x-1)dx) / x²",
        "f4: (x-a)^(1/3) [cubic root]",
        "f5: Taylor series of e^x",
        "f6: e^(-ax) * sin(bx)",
        "f7: (x³ - ax + b) / (x² + 1)",
        "f8: ln(x² + a)",
        "f9: |x| / (a + x²)",
        "f10: 1 / (1 + e^(-x)) [Sigmoid]",
        "f11: sin(x) / x [sinc]",
        "f12: e^(-x²/a) [Gaussian]",
        "f13: sqrt((x²+a) / (e^x+b))",
        "f14: ∫₀^x t² e^(-t) dt",
    ],
)

x_range = st.slider("X range", -10.0, 10.0, (-3.0, 3.0))
a = st.number_input("Parameter a", value=1.0, step=0.5)
b = st.number_input("Parameter b", value=1.0, step=0.5)

fig, ax = plt.subplots(figsize=(10, 6))
x = np.linspace(x_range[0], x_range[1], 1000)

if function_choice.startswith("f1"):
    y = np.exp(x) - x + 1
    ax.plot(x, y, "b-", linewidth=2)
    ax.set_title("f(x) = e^x - x + 1")

elif function_choice.startswith("f2"):
    C_int = np.exp(1) * (np.pi - 1) - np.exp(0) * (np.pi - 1)
    x_plot = np.linspace(x_range[0], x_range[1], 1000)
    x_plot = x_plot[x_plot != 0]
    y = C_int / x_plot**2
    ax.plot(x_plot, y, "r-", linewidth=2)
    ax.set_title("f(x) = (∫₀^π e^(x-1)dx) / x²")

elif function_choice.startswith("f4"):
    y = np.cbrt(x - a)
    ax.plot(x, y, "m-", linewidth=2)
    ax.set_title(f"f(x) = ∛(x - {a})")

elif function_choice.startswith("f5"):
    y_series = np.zeros_like(x)
    for k in range(16):
        y_series += x**k / math.factorial(k)
    y_exact = np.exp(x)
    ax.plot(x, y_series, "b-", linewidth=2, label="Series (16 terms)")
    ax.plot(x, y_exact, "r--", linewidth=1.5, label="e^x exact")
    ax.legend()
    ax.set_title("f(x) = Σ x^k/k! (Taylor = e^x)")

elif function_choice.startswith("f6"):
    y = np.exp(-a * x) * np.sin(b * x)
    ax.plot(x, y, "r-", linewidth=2)
    ax.set_title(f"f(x) = e^(-{a}x) · sin({b}x)")

elif function_choice.startswith("f7"):
    y = (x**3 - a * x + b) / (x**2 + 1)
    ax.plot(x, y, "c-", linewidth=2)
    ax.set_title(f"f(x) = (x³ - {a}x + {b}) / (x² + 1)")

elif function_choice.startswith("f8"):
    y = np.log(x**2 + a)
    ax.plot(x, y, "k-", linewidth=2)
    ax.set_title(f"f(x) = ln(x² + {a})")

elif function_choice.startswith("f9"):
    y = np.abs(x) / (a + x**2)
    ax.plot(x, y, "b-", linewidth=2)
    ax.set_title(f"f(x) = |x| / ({a} + x²)")
    max_val = np.max(y)
    max_x = x[np.argmax(y)]
    ax.plot(max_x, max_val, "r^", markersize=10, markerfacecolor="r")
    ax.annotate(f"Max: ({max_x:.2f}, {max_val:.3f})", (max_x, max_val))

elif function_choice.startswith("f10"):
    y = 1 / (1 + np.exp(-x))
    ax.plot(x, y, "r-", linewidth=2)
    ax.set_title("f(x) = 1 / (1 + e^(-x)) [Sigmoid]")

elif function_choice.startswith("f11"):
    x_nonzero = x[x != 0]
    y = np.sin(x_nonzero) / x_nonzero
    ax.plot(x_nonzero, y, "g-", linewidth=2)
    ax.set_title("f(x) = sin(x)/x [sinc]")

elif function_choice.startswith("f12"):
    y = np.exp(-(x**2) / a)
    ax.plot(x, y, "m-", linewidth=2)
    ax.set_title(f"f(x) = e^(-x²/{a}) [Gaussian]")

elif function_choice.startswith("f13"):
    y = np.sqrt((x**2 + a) / (np.exp(x) + b))
    ax.plot(x, y, "c-", linewidth=2)
    ax.set_title(f"f(x) = √((x²+{a})/(e^x+{b}))")

elif function_choice.startswith("f14"):
    x14 = np.linspace(0, 6, 100)
    y = 2 - np.exp(-x14) * (x14**2 + 2 * x14 + 2)
    ax.plot(x14, y, "b-", linewidth=2)
    ax.set_title("f(x) = ∫₀^x t² e^(-t) dt")

ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.grid(True)
st.pyplot(fig)

if function_choice.startswith("f9"):
    st.markdown("### Analysis for f9")
    st.write(f"**Maximum value:** {max_val:.4f} at x = {max_x:.4f}")
