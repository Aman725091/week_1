import pandas as pd
db= pd.read_csv("sample-csv-files-sample3.csv")
# db = pd.read_csv("people-100000.csv")
x=db.head()
print(x)


percentile= [.40,.50,.90,.80]
include = ['object','float','int']
desc = db.describe(percentiles=percentile, include=include)
print(desc)

result = db.info(show_counts=True, memory_usage=True, verbose=True)
print(result)

# shallow copy
copydf = db.copy(deep=False)