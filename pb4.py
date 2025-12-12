import pandas as pd
# assign dataframe
df = pd.DataFrame({'index': [1, 2, 3, 4],'GFG': ['Mandy', 'Ron', 'Jacob', 'Bayek']})
# shallow copy
copydf = df.copy(deep=False)

# comparing shallow copied dataframe and original dataframe
print('\nBefore Operation:\n', copydf == df)

# assignment operation
copydf['index'] = [0, 0, 0, 0]

# comparing shallow copied dataframe and original dataframe
print('\nAfter Operation:\n', copydf == df)
print('\nOriginal Dataframe after operation:\n', df)

#deep copy 

