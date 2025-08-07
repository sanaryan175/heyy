#plot 1:
import matplotlib.pyplot as plt
import numpy as np
day =['mon','tue','wed','thurs','fri','sat','sun']
city1 = np.array([32,34,33,31,29,30,28])
plt.plot(day,city1,marker='D',label='city1')

#plot 2:
# day =['mon','tue','wed','thurs','fri','sat','sun']
city2 = np.array([30,31,32,33,34,35,36])

plt.plot(day,city2,marker='*',label='city2')
plt.title("Temperature in 2 cities")
plt.xlabel("days",)
plt.ylabel("cities")
plt.legend()
plt.show()