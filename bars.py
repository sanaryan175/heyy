import matplotlib.pyplot as plt
import numpy as np

x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])
myexplode=[0.2,0,0.2,0]
plt.barh(x,y,height=0.5,color="red",explode=myexplode)#color and width can be customised
plt.show()