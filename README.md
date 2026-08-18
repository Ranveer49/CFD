# 2D Steady-State Heat Conduction Using Finite Difference Method

## Overview

This project implements a numerical solution for two-dimensional steady-state heat conduction using the Finite Difference Method (FDM) and the Gauss-Seidel iterative technique.

The temperature distribution is calculated over a 2D rectangular domain subject to prescribed-temperature and insulated boundary conditions.

## Problem Description

A square 2D domain is considered with the following boundary conditions:

- Left wall: 100 °C
- Right wall: 50 °C
- Top wall: Insulated
- Bottom wall: Insulated

### Computational Domain

- Length: 1 m
- Height: 1 m
- Grid: 21 × 21 nodes

## Governing Equation

For steady-state heat conduction with constant thermal conductivity and no internal heat generation, the governing equation is the two-dimensional Laplace equation:

$$
\frac{\partial^2 T}{\partial x^2}
+
\frac{\partial^2 T}{\partial y^2}
= 0
$$

For the current implementation, a uniform grid is used such that:

$$
\Delta x = \Delta y
$$

The finite difference discretization is:

$$
T_{i,j}
=
\frac{1}{4}
\left(
T_{i+1,j}
+
T_{i-1,j}
+
T_{i,j+1}
+
T_{i,j-1}
\right)
$$

## Boundary Conditions

### Dirichlet Boundary Conditions

The left and right walls have prescribed temperatures:

$$
T(0,y)=100^\circ C
$$

$$
T(L_x,y)=50^\circ C
$$

### Neumann Boundary Conditions

The top and bottom walls are insulated:

$$
\frac{\partial T}{\partial y}=0
$$

The zero-gradient condition is implemented numerically using:

$$
T_{\text{boundary}}=T_{\text{adjacent}}
$$

## Numerical Method

The Gauss-Seidel iterative method is used to solve the discretized system.

During each iteration:

1. The insulated boundary conditions are applied.
2. Interior grid temperatures are updated using the Gauss-Seidel equation.
3. The fixed-temperature boundary conditions are reapplied.
4. The maximum absolute change in temperature is calculated.
5. The iteration continues until the specified convergence tolerance is reached.

The convergence criterion is:

$$
E =
\max_{i,j}
\left|
T_{i,j}^{(n)}
-
T_{i,j}^{(n-1)}
\right|
$$

The convergence tolerance used in the current implementation is:

$$
10^{-6}
$$

with a maximum of 10,000 iterations.

## Results

The program generates:

- Temperature distribution animation
- Final temperature heatmap
- Final temperature contour plot
- Gauss-Seidel convergence history

The temperature field approaches a steady-state distribution between the 100 °C and 50 °C boundaries.

## Requirements

The project requires Python and the following libraries:

- NumPy
- Matplotlib
- Pillow

Install the dependencies using:

```bash
pip install numpy matplotlib pillow
