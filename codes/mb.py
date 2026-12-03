import matplotlib.pyplot as plt
import numpy as np
m = 1.67e-27
k = 1.38e-23
temp = [600,900,1100]
c=['red','cyan','brown']
v = np.linspace(0,14000,1000)
for T , c in zip(temp,c):
    f = 4*np.pi*((m/2*np.pi*k*T)**1.5)*(np.exp(-m*(v**2)/(2*k*T)))*v**2
    plt.plot(v,f, label=f"T= {T} K")
    v_mp=np.sqrt(2*k*T/m)
    i=np.argmin(abs(v-v_mp))
    plt.vlines(v_mp,0,f[i],linestyle="--",color= c, label=f"Most Probale Velocity at {T} K")
plt.xlabel("Velocity")
plt.ylabel("Distribution Function f(v)")
plt.title("Maxwell-Boltzmann Distributaion vs Temperatures")
plt.grid()
plt.legend(fontsize=7)
plt.show()