import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal

hbarc = 1973.27
mc2 = 940e6
D = 0.755501
alpha = 1.44
r0 = 0.131349
N = 2000

r = np.linspace(0.01, 2.5, N)
dr = r[1] - r[0]
f = 2 * mc2 / hbarc**2

ri = r[1:-1]
rp = (ri - r0) / ri

def V(rp):
    return D * (np.exp(-2 * alpha * rp) - np.exp(-alpha * rp))

V_i = V(rp)

main_diag = 2.0 / (f * dr**2) + V_i
off_diag = -1.0 / (f * dr**2) * np.ones(len(ri) - 1)

E_vals, y_vecs = eigh_tridiagonal(main_diag, off_diag, select='i', select_range=(0, 0))

y = np.zeros(N)
y[1:-1] = y_vecs[:, 0]
y /= np.sqrt(np.trapezoid(y**2, r))

plt.figure(figsize=(8, 5))
plt.plot(r, y, label=f"n = 0, E = {E_vals[0]:.4f} eV")
plt.title("s-wave Radial Wavefunction y(r)")
plt.xlabel("r (Å)")
plt.ylabel("y(r)")
plt.xlim(0.01, 1.0)
plt.legend()
plt.grid(True)
plt.show()