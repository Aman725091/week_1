import pandas as pd

# Given dictionary
data = {'A': [1, 3, 5, 6, 3, 5], 'B': ['a', 'b', 'b', 'a', 'd', 'c']}

# Create DataFrame
df = pd.DataFrame(data)

# Extract unique elements from each column
unique_A = df['A'].unique()
unique_B = df['B'].unique()

print("Unique elements in column A:", unique_A)
print("Unique elements in column B:", unique_B)
