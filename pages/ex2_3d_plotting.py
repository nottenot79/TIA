import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

st.title("Ex2: 3D Plotting")

function_choice = st.selectbox(
    "Select Function",
    [
        "F1: sin(x) - cos(y)",
        "F2: cos(x + ay)",
        "F3: e^(y-x+a) / y",
        "F4: sqrt(y/x)",
        "F5: sin(x² + y²)",
        "F6: sin(x)cos(y) / (a + x² + y²)",
        "F7: sin(√(x²+y²)) / √(x²+y²)",
        "F8: (x²+y²) * e^-(x²+y²)",
    ],
)

a = st.number_input("Parameter a", value=1.0, step=0.5)

x_min = st.slider("X min", -5.0, 0.0, -3.0)
x_max = st.slider("X max", 0.0, 5.0, 3.0)
resolution = st.slider("Resolution", 20, 100, 50)

plot_type = st.selectbox("Plot Type", ["surf", "mesh", "contour3"])
colormap = st.selectbox(
    "Colormap", ["jet", "parula", "hot", "cool", "summer", "hsv", "copper"]
)

x = np.linspace(x_min, x_max, resolution)
y = np.linspace(x_min, x_max, resolution)
X, Y = np.meshgrid(x, y)

if function_choice.startswith("F1"):
    Z = np.sin(X) - np.cos(Y)
elif function_choice.startswith("F2"):
    Z = np.cos(X + a * Y)
elif function_choice.startswith("F3"):
    Y3 = Y[Y != 0]
    if len(Y3) > 0:
        X3, Y3 = np.meshgrid(x, Y3)
        X3 = X3[:, : len(Y3)]
        Z = np.exp(Y3 - X3 + a) / Y3
        Z = np.nan_to_num(Z, nan=0, posinf=0, neginf=0)
        Y = Y3
    else:
        Z = np.zeros_like(X)
elif function_choice.startswith("F4"):
    x4 = np.linspace(0.1, x_max, 30)
    y4 = np.linspace(0.1, x_max, 30)
    X, Y = np.meshgrid(x4, y4)
    Z = np.sqrt(Y / X)
elif function_choice.startswith("F5"):
    Z = np.sin(X**2 + Y**2)
elif function_choice.startswith("F6"):
    Z = (np.sin(X) * np.cos(Y)) / (a + X**2 + Y**2)
elif function_choice.startswith("F7"):
    R = np.sqrt(X**2 + Y**2)
    R[R == 0] = 0.001
    Z = np.sin(R) / R
elif function_choice.startswith("F8"):
    R = X**2 + Y**2
    Z = R * np.exp(-R)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection="3d")

if plot_type == "surf":
    ax.plot_surface(X, Y, Z, cmap=colormap, alpha=0.9)
elif plot_type == "mesh":
    ax.plot_wireframe(X, Y, Z, cmap=colormap)
elif plot_type == "contour3":
    ax.contour3(X, Y, Z, 25, cmap=colormap)

ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("f(x,y)")
ax.set_title(f"{function_choice} - {plot_type}")
st.pyplot(fig)
