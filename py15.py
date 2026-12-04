import numpy as np #20×20の2次元イジング模型,メトロポリス法
import matplotlib.pyplot as plt

N = 20      
T = 2.0     
steps = 100 

spin = np.random.choice([1, -1], size=(N, N))

def metro(spin, T):
    for _ in range(N * N): 
        
        i = np.random.randint(0, N)
        j = np.random.randint(0, N)
        
        S = spin[i, j]
        
        up = spin[(i-1)%N, j]
        down = spin[(i+1)%N, j]
        left = spin[i, (j-1)%N]
        right = spin[i, (j+1)%N]
        nb_sum = up + down + left + right
        
        dE = 2*S*nb_sum
        
        if dE <= 0:
            spin[i, j] *= -1 
        elif np.random.rand() < np.exp(-dE / T):
            spin[i, j] *= -1 
            
    return spin


for step in range(steps):
    spin = metro(spin, T)

plt.imshow(spin, cmap='gray')
plt.title(f"Ising Model (T={T})")
plt.colorbar()
plt.show()