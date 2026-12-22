import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal
hbarc = 1973.27
mc2 = 940e6
D = 0.755501
alpha = 1.44
r0 = 0.131349
N = 4000
r = np.linspace(0.01, 10, N)
dr = r[1] - r[0]
ri = r[1:-1]
rp = (ri - r0) / ri
V = D * (np.exp(-2 * alpha * rp) - np.exp(-alpha * rp))
c = (hbarc**2) / (2 * mc2 * dr**2)
diag = 2 * c + V
off_diag = -c * np.ones(len(ri) - 1)
evals, evecs = eigh_tridiagonal(diag, off_diag)
E0_eV = evals[0]
print(f"E0 = {E0_eV:.6g} eV = {E0_eV*1e3:.3g} meV")
psi0 = evecs[:, 0] / np.sqrt(dr)
plt.figure(figsize=(8, 4))
plt.plot(ri, psi0, label=f'Ground state (E0={E0_eV*1e3:.3g} meV)')
plt.xlabel('r (Å)')
plt.ylabel('y(r)')
plt.xlim(0,4)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()