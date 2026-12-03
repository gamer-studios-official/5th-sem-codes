import matplotlib.pyplot as plt
import numpy as np
u = 0
temp = [800,1000,1300]
k =8.617e-5
E = np.linspace(0.01,0.5,1000)
for T in temp:
    f = 1/(np.exp((E-u)/(k*T))-1)
    plt.plot(E,f, label=f"T= {T} K")
plt.xlabel("Energy in eV")
plt.ylabel("Distribution Function f(E)")
plt.title("Bose-Einstein Distributaion vs Temperatures")
plt.ylim(0,8)
plt.xlim(0,0.6)
plt.grid()
plt.legend()
plt.show()