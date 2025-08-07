import pandas as pd
mydataset={'cars':["BMW","Volvo","wolk"],'passings':[1,2,3],'pass2':[4,5,6]}
myvar=pd.DataFrame(mydataset)#DataFrame
print(myvar)
print(pd.__version__)
#series of data
a = [1, 7, 2]#this is just a series of values, the dataset will be printed along with the indexes
myvar = pd.Series(a)
print(myvar)
b=[4,3,21]
myvar2=pd.Series(b,index=["x","y","z"])
print(myvar2)