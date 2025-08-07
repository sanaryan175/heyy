import pandas as pd

df=pd.read_excel("C:\\Users\\Sanskriti\\Downloads\\Copy of finance.xlsx")
print(df.isnull())
x=df["COGS"].mean()
df.fillna({'COGS':x},inplace=True)
df['Date']=pd.to_datetime(df['Date'],format='mixed')
print(df)
df.dropna(subset=['Date'],inplace=True)#to drop empty cells od=f particular columns
print(df.duplicated())#returns false for every original cell
df.drop_duplicates(inplace=True)
print(df.select_dtypes(include='number').corr())
import matplotlib.pyplot as plt

df.plot(kind = 'scatter', x = 'Discounts', y = 'Country')

plt.show()