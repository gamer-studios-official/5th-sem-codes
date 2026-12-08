import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp, trapezoid
from scipy.optimize import brentq

# Physical constants (SI units)
hbar = 1.054571817e-34      # reduced Planck constant (J s)
m_e = 9.1093837015e-31      # electron mass (kg)
q = 1.602176634e-19         # elementary charge (C)
eps0 = 8.8541878128e-12     # vacuum permittivity (F/m)

k_e = 1.0 / (4 * np.pi * eps0)   # Coulomb constant (N m^2 / C^2)
factor = 2 * m_e / hbar**2

R_MAX = 20e-10    # 20 angstrom, in m
R_MIN = 1e-15     # close to the origin, in m

def V(r):
    return -k_e * q**2 / r       # potential energy (J)

def sch(r, state, E):
    y, dydr = state
    return [dydr, -factor * (E - V(r)) * y]

def integrate(E, t_eval=None):
    # Integrate backward from R_MAX, where the solution behaves like exp(-kappa*r)
    kappa = np.sqrt(-factor * E)     # decay constant (1/m)
    y_start = 1e-10
    y0 = [y_start, -kappa * y_start]
    return solve_ivp(sch, (R_MAX, R_MIN), y0, args=(E,), t_eval=t_eval,
                     rtol=1e-8, atol=1e-12)

def shoot(E):
    return integrate(E).y[0][-1]     # boundary condition: y(0) = 0

# xtol must be far smaller than the energies (~1e-18 J); the default 2e-12 is not
E_ground = brentq(shoot, -15.0 * q, -10.0 * q, xtol=1e-30)
E_excited = brentq(shoot, -5.0 * q, -2.0 * q, xtol=1e-30)

print(f"Ground State Energy (n=1): {E_ground/q:.2f} eV")
print(f"First Excited State Energy (n=2): {E_excited/q:.2f} eV")

# Plot wavefunctions
r_eval = np.linspace(R_MAX, R_MIN, 1000)
plt.figure(figsize=(8, 5))

for E, name in [(E_ground, "Ground State"), (E_excited, "1st Excited State")]:
    sol = integrate(E, t_eval=r_eval)
    r = sol.t[::-1]
    y = sol.y[0][::-1]
    y = y / np.sqrt(trapezoid(y**2, r))    # normalize
    plt.plot(r, y, label=f"{name} (E = {E / q:.2f} eV)")
plt.title("Hydrogen Atom s-wave Radial Wavefunctions")
plt.xlabel("r (m)")
plt.ylabel(r"Normalized y(r) (m$^{-1/2}$)")
plt.axhline(0, color='black', lw=0.8, ls='--')
plt.xlim(0, 12.5e-10)
plt.legend()
plt.grid(True)
plt.show()