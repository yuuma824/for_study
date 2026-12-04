from scipy.integrate import solve_ivp #速度選択器
import numpy as np
import matplotlib.pyplot as plt

m = 1.0
q = 1.0
B = np.array([0.0, 0.0, 1.0]) 
E = np.array([0.0, 1.0, 0.0])
r0 = [0.0, 0.0, 0.0]

v_list = [
    [0.5, 0.0, 0.0],
    [1.0, 0.0, 0.0],
    [2.0, 0.0, 0.0]
]

labels = ["Speed low", "Speed normal", "Speed fast"]

dt = 0.05
t_max = 10.0
t = np.arange(0, t_max, dt)

def fil(t, state):
    v = state[3:6]
    a = (q/m) * (np.cross(v, B) + E) 
    return [*v, *a]


for i in range(len(v_list)):
    initial = r0 + v_list[i]
    sol = solve_ivp(fil, [0, t_max], initial, t_eval=t)
    plt.plot(sol.y[0], sol.y[1], label=labels[i])

plt.xlabel("X Position [m]")
plt.ylabel("Y Position [m]")
plt.title("Wien Filter (Velocity Selector)")
plt.gca().set_aspect('equal')
plt.legend()
plt.grid()
plt.show()