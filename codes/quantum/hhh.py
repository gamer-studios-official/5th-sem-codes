import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

hc = 1973.0
mc2 = 0.511e6
e2 = 3.795**2
factor = 2 * mc2 / (hc**2)

styles = ['-', '--', ':']

for i, a in enumerate([3.0, 5.0, 7.0]):
    def V(r):
        return -(e2 / r) * np.exp(-r / a)

    def schrodinger(r, state, E):
        y, dydr = state
        return [dydr, -factor * (E - V(r)) * y]

    def shoot(E):
        sol = solve_ivp(schrodinger, (20.0, 1e-5), [1e-10, -1e-10], args=(E,), rtol=1e-8, atol=1e-10)
        return sol.y[0][-1]

    energies = np.linspace(-12.0, -0.5, 50)
    vals = [shoot(E) for E in energies]
    idx = np.where(np.diff(np.sign(vals)))[0][0]
    
    E0 = brentq(shoot, energies[idx], energies[idx + 1])
    print(f"a = {a} Å -> Ground State Energy: {E0:.3g} eV")

    r_eval = np.linspace(20.0, 1e-5, 1000)
    sol = solve_ivp(schrodinger, (20.0, 1e-5), [1e-10, -1e-10], args=(E0,), t_eval=r_eval)
    r, y = sol.t[::-1], sol.y[0][::-1]
    y /= np.sqrt(np.trapezoid(y**2, r))

    plt.plot(r, y, linestyle=styles[i], lw=2, label=f"a = {a} Å (E = {E0:.3g} eV)")

plt.title("Screened Coulomb Potential Ground State Wavefunctions")
plt.xlabel("r (Å)")
plt.ylabel("Normalized y(r)")
plt.xlim(0, 6)
plt.legend()
plt.grid(True)
plt.show()