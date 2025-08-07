import pandas as pd
myvar={'car':["volvo","bmw","skyx"],'name':["first","second","third"]}
myvar1=pd.DataFrame(myvar)
print(myvar1)
print(myvar1.loc[[0,1]])#pandas use the loc to access one or more specified rows
