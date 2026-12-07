import numpy as np
import matplotlib.pyplot as plt

N_walkers = 10000
N_steps = 500

steps = np.random.choice([-1,1],size = (N_walkers, N_steps))
final_pos = np.sum(steps, axis=1)

plt.hist(final_pos, bins = 30, density = True, color = 'skyblue', edgecolor = 'black', label='Simulation')

plt.xlabel("Final Position")
plt.ylabel("Probability Density")
plt.title("Central_Limit_Theorem")
plt.legend(loc='upper right')
plt.grid()
plt.show()