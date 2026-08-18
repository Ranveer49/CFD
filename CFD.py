# ============================================================
# 2D Steady-State Heat Conduction
# Finite Difference Method (Gauss-Seidel)
# Left Wall  = 100°C
# Right Wall = 50°C
# Top & Bottom = Insulated
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# ============================================================
# Grid Parameters
# ============================================================

Nx = 21
Ny = 21

Lx = 1.0
Ly = 1.0

dx = Lx / (Nx - 1)
dy = Ly / (Ny - 1)

# ============================================================
# Temperature Field
# ============================================================

T = np.zeros((Ny, Nx))

# Boundary Conditions
T[:, 0] = 100        # Left
T[:, -1] = 50        # Right

# ============================================================
# Solver Parameters
# ============================================================

tolerance = 1e-6
max_iterations = 10000

error_history = []
frames = []

print("Starting Gauss-Seidel Solver...\n")

# ============================================================
# Gauss-Seidel Iteration
# ============================================================

for iteration in range(max_iterations):

    T_old = T.copy()

    # -----------------------------------------
    # Neumann Boundary Conditions
    # -----------------------------------------

    T[0, :] = T[1, :]      # Bottom insulated
    T[-1, :] = T[-2, :]    # Top insulated

    # -----------------------------------------
    # Gauss-Seidel Update
    # -----------------------------------------

    for j in range(1, Ny - 1):
        for i in range(1, Nx - 1):

            T[j, i] = 0.25 * (
                T[j + 1, i] +
                T[j - 1, i] +
                T[j, i + 1] +
                T[j, i - 1]
            )

    # -----------------------------------------
    # Reapply Dirichlet BC
    # -----------------------------------------

    T[:, 0] = 100
    T[:, -1] = 50

    # -----------------------------------------
    # Error
    # -----------------------------------------

    error = np.max(np.abs(T - T_old))

    error_history.append(error)

    # -----------------------------------------
    # Store Animation Frames
    # -----------------------------------------

    if iteration % 20 == 0:
        frames.append(T.copy())

    # -----------------------------------------
    # Progress
    # -----------------------------------------

    if iteration % 100 == 0:
        print(f"Iteration {iteration:5d}   Error = {error:.8e}")

    # -----------------------------------------
    # Convergence
    # -----------------------------------------

    if error < tolerance:

        print("\nConverged Successfully!")
        print(f"Iterations = {iteration}")
        print(f"Final Error = {error:.8e}")

        break

else:
    print("\nMaximum iterations reached!")

# ============================================================
# Animation
# ============================================================

fig, ax = plt.subplots(figsize=(6, 6))

image = ax.imshow(
    frames[0],
    cmap='hot',
    origin='lower',
    extent=(0, Lx, 0, Ly),
    vmin=50,
    vmax=100
)

plt.colorbar(image, ax=ax, label="Temperature (°C)")

ax.set_xlabel("X")
ax.set_ylabel("Y")


def update(frame):

    image.set_array(frames[frame])

    ax.set_title(f"Temperature Distribution\nIteration {frame*20}")

    return [image]


ani = FuncAnimation(
    fig,
    update,
    frames=len(frames),
    interval=200,
    blit=True
)

# Save GIF
print("\nSaving GIF...")

ani.save(
    "temperature_distribution.gif",
    writer="pillow",
    fps=8
)

print("GIF Saved Successfully!")

plt.show()

# ============================================================
# Final Heatmap
# ============================================================

plt.figure(figsize=(6,6))

plt.imshow(
    T,
    cmap='hot',
    origin='lower',
    extent=(0, Lx, 0, Ly)
)

plt.colorbar(label="Temperature (°C)")

plt.title("Final Temperature Heatmap")

plt.xlabel("X")

plt.ylabel("Y")

plt.tight_layout()

plt.show()

# ============================================================
# Final Contour Plot
# ============================================================

x = np.linspace(0, Lx, Nx)
y = np.linspace(0, Ly, Ny)

X, Y = np.meshgrid(x, y)

plt.figure(figsize=(6,6))

contour = plt.contourf(
    X,
    Y,
    T,
    levels=20,
    cmap='hot'
)

plt.colorbar(contour, label="Temperature (°C)")

plt.title("Final Temperature Contour")

plt.xlabel("X")

plt.ylabel("Y")

plt.tight_layout()

plt.show()

# ============================================================
# Convergence Graph
# ============================================================

plt.figure(figsize=(7,5))

plt.semilogy(error_history, linewidth=2)

plt.grid(True)

plt.xlabel("Iteration")

plt.ylabel("Maximum Error")

plt.title("Gauss-Seidel Convergence History")

plt.tight_layout()

plt.show()