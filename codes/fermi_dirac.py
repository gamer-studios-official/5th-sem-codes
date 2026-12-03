import matplotlib.pyplot as plt
import numpy as np
Ef = 5
temp = [600,900,1100]
k = 8.617e-5
E = np.linspace(0,10,1000)
for T in temp:
    f = 1/ (np.exp((E-Ef)/(k*T))+1)
    plt.plot(E,f, label=f"T= {T} K")
plt.vlines(Ef,0,0.5,linestyle="--", label="Fermi Energy")
plt.hlines(0.5,0,Ef,linestyle=":", label="f(E) at Fermi Energy")
plt.xlabel("Energy in eV")
plt.ylabel("Distribution Function f(E)")
plt.title("Fermi-Dirac Distributaion vs Temperatures")
plt.xlim(4.35,5.65)
plt.ylim(0,1.05)
plt.grid()
plt.legend()
plt.show()