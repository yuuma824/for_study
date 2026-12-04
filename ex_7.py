import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,2*np.pi,100)#(a,b,n)aからbをn個に割った配列作成
t = np.arange(0,10,100)#(a,b,n)aからbに向けてnずつ足した配列作成


y = np.sin(x)

plt.plot(x,y,label = "sin(x)")
plt.legend()#label表示
plt.xlabel("x")
plt.ylabel("y")
plt.title("Sin wave")
plt.grid(axis='x')#xに垂直な方向にのみ軸線
plt.show()