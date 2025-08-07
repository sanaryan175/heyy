import matplotlib.pyplot as plt
import numpy as np

#plot 1:
day =['mon','tue','wed','thurs','fri','sat','sun']
city1 = np.array([32,34,33,31,29,30,28])

plt.subplot(2, 1, 1)
plt.plot(day,city1)

#plot 2:
# day =['mon','tue','wed','thurs','fri','sat','sun']
city2 = np.array([30,31,32,33,34,35,36])

plt.subplot(2, 1, 2)
plt.plot(day,city2)

plt.show()