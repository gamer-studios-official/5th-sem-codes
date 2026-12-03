import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
m = 1
g = 9.81
b =7e-2
x0 = 0
v0 = 0
t_start = 0
t_end = 300
def F(x, v, t):
    return m*g - b*v
def equations(t, y):
    x, v = y
    dxdt = v
    dvdt = F(x, v, t) / m
    return [dxdt, dvdt]
t = np.linspace(t_start, t_end, 1000)
solution = solve_ivp(
    equations,
    [t_start, t_end],[x0, v0],t_eval=t)
x = solution.y[0]
v = solution.y[1]
v_t = m*g/b
print("Terminal velocity =", v_t, "m/s")
plt.figure()
plt.plot(t, x)
plt.xlabel("Time t (s)")
plt.ylabel("Position x (m)")
plt.title("Position vs Time")
plt.grid(True)
plt.show()
plt.figure()
plt.plot(t, v)
plt.axhline(v_t, linestyle="--",label=f"Terminal velocity = {v_t:.2e} m/s")
plt.xlabel("Time t (s)")
plt.ylabel("Velocity v (m/s)")
plt.title("Velocity vs Time")
plt.legend()
plt.grid(True)
plt.show()
plt.figure()
plt.plot(x, v)
plt.xlabel("Position x (m)")
plt.ylabel("Velocity v (m/s)")
plt.title("Phase-Space Plot: v vs x")
plt.grid(True)
plt.show()