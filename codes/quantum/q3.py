import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal
N = 1000
x = np.linspace(0, 8, N)
dx = x[1] - x[0]
xi = x[1:-1]
V = (5.0 / 6.0) * xi**2
diag = (1.0 / dx**2) + V
off_diag = -0.5 / dx**2 * np.ones(len(xi) - 1)
evals, evecs = eigh_tridiagonal(diag, off_diag)
plt.figure(figsize=(8, 4))
plt.plot(xi, evecs[:, 0] / np.sqrt(dx), label=f'Ground state (E={evals[0]:.3f})')
plt.plot(xi, evecs[:, 1] / np.sqrt(dx), label=f'1st excited state (E={evals[1]:.3f})')
plt.xlabel('x (dimensionless)')
plt.ylabel('y(x)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()