import pandas as pd
df1=pd.read_csv("C:\\Users\\Sanskriti\\Downloads\\car-sales.csv")
print(df1)
print(pd.options.display.max_rows) 
print(df1.head(7))
print(df1.tail())
print(df1.info())