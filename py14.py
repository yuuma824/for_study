import numpy as np #1次元ランダムウォーク
import matplotlib.pyplot as plt

N = 1000
M = 5

for i in range(M):
    steps = np.random.choice([1, -1], size=N)
    x = np.cumsum(steps)
    
    plt.plot(x, label=f"Particle {i+1}")

plt.xlabel("Step")
plt.ylabel("X Position")
plt.title("1D Random Walk")
plt.legend()
plt.grid()
plt.show()