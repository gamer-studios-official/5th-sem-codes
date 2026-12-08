import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
hc = 1973.0
mc2 = 0.511e6
e2 = 3.795**2
f = 2 * mc2 / (hc**2)
def V(r):
    return -e2 / r
def sch(r, state, E):
    y, dydr = state
    d2ydr2 = -f * (E - V(r)) * y
    return [dydr, d2ydr2]
def shoot(E, r_max=20.0):
    r_span = (r_max, 1e-5)
    y0 = [1e-10, -1e-10] 
    sol = solve_ivp(sch, r_span, y0, args=(E,), rtol=1e-8, atol=1e-10)
    return sol.y[0][-1]  # Boundary condition: y(0) = 0
E_ground = brentq(shoot, -15.0, -10.0)
E_excited = brentq(shoot, -5.0, -2.0)
print(f"Ground State Energy (n=1): {E_ground:.3f} eV")
print(f"First Excited State Energy (n=2): {E_excited:.3f} eV")
r_eval = np.linspace(20.0, 1e-5, 1000)
for E, label in [(E_ground, f"Ground State (E = {E_ground:.2f} eV)"), 
                 (E_excited, f"1st Excited State (E = {E_excited:.2f} eV)")]:
    sol = solve_ivp(sch, (20.0, 1e-5), [1e-10, -1e-10], args=(E,), t_eval=r_eval)
    r = sol.t[::-1]
    y = sol.y[0][::-1]
    norm = np.sqrt(np.trapezoid(y**2, r))
    plt.plot(r, y / norm, label=label)
plt.title("Hydrogen Atom s-wave Radial Wavefunctions")
plt.xlabel("r (Å)")
plt.ylabel("Normalized y(r)")
plt.axhline(0, color='black', lw=0.8, ls='--')
plt.xlim(0,12.5)
plt.legend()
plt.grid(True)
plt.show()