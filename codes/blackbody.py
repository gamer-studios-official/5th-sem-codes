import numpy as np
import matplotlib.pyplot as plt

h = 6.626e-34
c = 3.0e8
k = 1.38e-23

def planck(l, T):
    return (8 * np.pi * h * c / l**5) / (np.exp((h * c) / (l * k * T)) - 1)

def wien(l, T):
    return (8 * np.pi * h * c / l**5) * np.exp(-(h * c) / (l * k * T))

def rj(l, T):
    return (8 * np.pi * k * T) / l**4


l = np.linspace(1e-6, 1e-4, 1000)

T_low = 220
T_high = 300

plt.plot(l, planck(l, T_low), color='b', linestyle='-', lw=2.0, label=f"Planck's Distribution at T = {T_low} K")
plt.plot(l, rj(l, T_low), color='g', linestyle=':', lw=1.8, label=f"RJ Distribution at T = {T_low} K")
plt.plot(l, wien(l, T_low), color='r', linestyle='--', lw=1.8, label=f"Wien's Distribution at T = {T_low} K")

plt.plot(l, planck(l, T_high), color='c', linestyle='-', lw=2.0, label=f"Planck's Distribution at T = {T_high} K")
plt.plot(l, rj(l, T_high), color='m', linestyle=':', lw=1.8, label=f"RJ Distribution at T = {T_high} K")
plt.plot(l, wien(l, T_high), color='y', linestyle='--', lw=1.8, label=f"Wien's Distribution at T = {T_high} K")

plt.ylim(0, np.max(planck(l, T_high)) * 1.05)
plt.xlim(0, 1e-4)

plt.title("Blackbody Radiation ($220$ K vs $300$ K)")
plt.xlabel("Wavelength (m)")
plt.ylabel("Energy Density ($\\text{J/m}^4$)")
plt.legend()
plt.grid(True)
plt.show()