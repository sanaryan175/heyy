#creating labels for the datasets on own
import pandas as pd
myvar=["sanskriti","alice","alex"]
myvar4=pd.Series(myvar,index=["x","y","z"])
print(myvar4)
print(myvar4["y"])
#in pandas, we have a set of data, a table of data is dataframe and in pandas we can also deal with data series
# dataseries through key-value objects
myvar4["y"]
calories={"day1":420,"day2":654,"day3":750}
myvas=pd.Series(calories)
print(myvas)
print(calories)