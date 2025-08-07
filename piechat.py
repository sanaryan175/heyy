import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])
mylabels=["section1","section2","section3","section4"]
mycolors=["red","pink","violet","black"]
myexplode=[0.2,0,0.2,0]
plt.pie(y,labels=mylabels,startangle=90,explode=myexplode,shadow=True)
plt.legend(title="section types")
plt.show() 
