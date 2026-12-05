import numpy as np#減衰振動の波形 #1
import matplotlib.pyplot as plt

t = np.linspace(0, 10, 500)
x = np.exp(-0.3*t)*np.cos(2*np.pi*t)

plt.plot(t,x,label="x(t)")
plt.xlabel("t")
plt.ylabel("x")
plt.title("Waveform of Damped Oscillation")
plt.legend()
plt.grid()
plt.show()

