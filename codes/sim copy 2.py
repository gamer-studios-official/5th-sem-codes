import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
m = 1.0
k = 1.0
f = 0.1
x0 = 0
v0 = 0
t_start = 0
t_end = 200
n_points = 5000
w0 = np.sqrt(k/m)
def simulate(w):
    def equations(t, y):
        x, v = y
        F = -k*x + f*np.cos(w*t)
        dxdt = v
        dvdt = F/m
        return [dxdt, dvdt]
    t = np.linspace(t_start, t_end, n_points)
    solution = solve_ivp(
        equations,[t_start, t_end],[x0, v0],t_eval=t)
    return t, solution.y[0], solution.y[1]
w = w0
t, x, v = simulate(w)
plt.figure()
plt.plot(t, x)
plt.xlabel("Time t (s)")
plt.ylabel("Displacement x (m)")
plt.title(f"Forced Oscillation: ω = {w:.2f} rad/s")
plt.grid(True)
plt.show()
w_values = np.linspace(0.1, 2.0*w0, 100)
amplitudes = []
for w in w_values:
    t, x, v = simulate(w)
    start = int(0.75 * len(x))
    steady_x = x[start:]
    amplitude = (np.max(steady_x) - np.min(steady_x)) / 2
    amplitudes.append(amplitude)
amplitudes = np.array(amplitudes)
resonance_index = np.argmax(amplitudes)
w_resonance = w_values[resonance_index]
maximum_amplitude = amplitudes[resonance_index]
print("Natural frequency =", w0, "rad/s")
print("Resonance frequency =", w_resonance, "rad/s")
print("Maximum amplitude =", maximum_amplitude, "m")
plt.figure()
plt.plot(w_values, amplitudes)
plt.axvline(w0,linestyle="--",label=f"Natural frequency = {w0:.2f}")
plt.axvline(w_resonance,linestyle="--",label=f"Resonance = {w_resonance:.2f}")
plt.xlabel("Driving angular frequency ω (rad/s)")
plt.ylabel("Steady-state amplitude (m)")
plt.title("Resonance Curve")
plt.legend()
plt.grid(True)
plt.show()
t, x, v = simulate(w_resonance)
plt.figure()
plt.plot(t, v)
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
plt.title("Phase-Space Plot at Resonance")
plt.grid(True)
plt.show()