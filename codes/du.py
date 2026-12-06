import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

R = 8.314          # Universal gas constant (J/mol·K)
theta_E = 240.0    # Einstein temperature (K) - typical for Copper/Aluminum
theta_D = 315.0    # Debye temperature (K) - typical for Copper

def dulong_petit(T):
    return np.full_like(T, 3 * R)

def einstein_cv(T, theta_E):
    x = theta_E / T
    return 3 * R * (x**2) * np.exp(x) / ((np.exp(x) - 1)**2)

def debye_integrand(x):
    return (x**4 * np.exp(x)) / ((np.exp(x) - 1)**2)

def debye_cv(T, theta_D):
    cv = []
    for temp in T:
        upper_limit = theta_D / temp
        integral, _ = quad(debye_integrand, 0, upper_limit)
        cv.append(9 * R * ((temp / theta_D)**3) * integral)
    return np.array(cv)

# Temperature grids: Low T (5–60 K) and Room/High T (150–500 K)
T_low = np.linspace(5, 60, 200)
T_high = np.linspace(150, 500, 200)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

for idx, (T_grid, title) in enumerate([(T_low, "Low Temperature Regime (5 K – 60 K)"),
                                       (T_high, "High / Room Temperature Regime (150 K – 500 K)")]):
    ax = axes[idx]
    ax.plot(T_grid, dulong_petit(T_grid), 'k--', linewidth=2, label="Dulong-Petit Law ($3R$)")
    ax.plot(T_grid, einstein_cv(T_grid, theta_E), 'r-', linewidth=2, label=f"Einstein Model ($\\Theta_E={theta_E}$ K)")
    ax.plot(T_grid, debye_cv(T_grid, theta_D), 'b-', linewidth=2.5, label=f"Debye Model ($\\Theta_D={theta_D}$ K)")
    
    ax.set_title(title)
    ax.set_xlabel("Temperature $T$ (K)")
    ax.set_ylabel("Molar Specific Heat $C_V$ ($\\text{J/mol}\\cdot\\text{K}$)")
    ax.legend()
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()