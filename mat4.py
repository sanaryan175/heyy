import matplotlib.pyplot as plt
import numpy as np
x=np.array([80,85,90,95,100,105,110,115,120])
y=np.array([240, 250, 260, 270, 280, 290, 300, 310, 320])
font1={'family':'serif','color':'red','size':25}
font2={'family':'serif','color':'blue','size':15}
plt.plot(x,y,color="violet")
plt.title("Sports Watch Data",font1)
plt.xlabel("Heart Pulses",font2)
plt.ylabel("Calorie burnage",font2)
plt.grid(axis='y',color='green',linestyle='dashed')
plt.show()
