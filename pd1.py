import pandas as pd
import numpy as np
data =[21,31,34,23,12]
result=pd.Series(data)
list=['aman','raj','prajapati']
print(pd.Series(list))
print(pd.Series(['aa','nn','uj']))


print(result)

# Creating an Empty Pandas Series
ser=pd.Series()
print(ser)

# Creating a Series from a Dictionary
dict={"name":"aman","age":21,"branch":"CSIT"}
print(pd.Series(dict))

# Creating a Series from a NumPy Array
data2=np.array([2,345,21,4,52])
print(pd.Series(data2))

# Creating a Series Using NumPy Functions
print(pd.Series(np.linspace(1, 10, 5)))

# Creating a Series Using range()
print(pd.Series(range(4,20)))

# pandas dataframe
print(pd.DataFrame())

# Creating a DataFrame from Lists or Arrays
val=[['aman',21],['rohit',20],['bivek',22],['ashis',20]]
print(pd.DataFrame(val,columns=['name','age']))

# Create DataFrame from List of Dictionaries
val2=[{'a':2,'b':3,'d':4},{'a':23,'b':32,'d':33}]
print(pd.DataFrame(val2))

val3=pd.DataFrame({'A':[2,3,4,2,34,4,5,4],'B':[5,6,7,5,3,2,5,7]})
print(val3)

# print(pd.DataFrame({'A':pd.Series([2,3,4,5,6]),'B':pd.series([3,4,5,3,1])}))

