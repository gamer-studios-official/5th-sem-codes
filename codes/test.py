import numpy as np
import matplotlib.pyplot as plt
h, c, k = 6.626e-34, 3e8, 1.38e-23
l = np.linspace(1e-6, 1e-4, 1000)
P = lambda l, T: (8*np.pi*h*c/l**5) / (np.exp(h*c/(l*k*T)) - 1)
W = lambda l, T: (8*np.pi*h*c/l**5) * np.exp(-h*c/(l*k*T))
R = lambda l, T: (8*np.pi*k*T) / l**4
for T, col in [(220, ['b','g','r']), (300, ['c', 'm', 'y'])]:
    plt.plot(l, P(l, T), color=col[0], ls='-', label=f'Planck {T}K')
    plt.plot(l, W(l, T), color=col[1], ls='--', label=f'Wien {T}K')
    plt.plot(l, R(l, T), color=col[2], ls=':', label=f'RJ {T}K')
plt.ylim(0, max(P(l, 300)) * 1.05)
plt.xlabel('Wavelength (m)')
plt.ylabel('Energy Density (${J/m}^4$)')
plt.legend()
plt.grid()
plt.show()