import pandas as pd

# Define a dictionary containing employee data
data = {'Name':['aman', 'ashis', 'Gaurav', 'Anuj'],
		'Age':[27, 24, 22, 32],
		'Address':['jharkhand', 'Kanpur', 'Allahabad', 'Kannauj'],
		'Qualification':['b.tech', 'b.tech', 'MCA', 'Phd']}

# Convert the dictionary into DataFrame 
df = pd.DataFrame(data)

# select two columns
print(df[['Name', 'Qualification']])


