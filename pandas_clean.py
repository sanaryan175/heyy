import pandas as pd
df=pd.read_excel("C:\\Users\\Sanskriti\\Downloads\\Copy of finance.xlsx")
print(df.isnull())
# print(df.to_string())
df.dropna(inplace=True)#after dropna, 53 rows removed coz it had missing values
#by default, dropna returns a new dataframe, and does not alter the original one
print(df.isnull())
#the fillna helps to fill each empty call with anything
df.fillna({'Price':130},inplace=True)
print(df.isnull())