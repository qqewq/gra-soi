import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from src.landscape import toy_self_boundary_landscape

st.title("GRA Subject-Object Interface Dashboard")

x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)
Z = np.zeros_like(X)
for i in range(len(x)):
    for j in range(len(y)):
        Z[i,j] = toy_self_boundary_landscape(np.array([X[i,j], Y[i,j], 0]))

fig, ax = plt.subplots()
c = ax.contourf(X, Y, Z, levels=20)
plt.colorbar(c)
st.pyplot(fig)
