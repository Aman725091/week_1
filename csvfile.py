
import csv

# Field names
fields = ['Name', 'Branch', 'Year', 'CGPA']

# Data rows
rows = [
    ['Nikhil', 'COE', '2', '9.0'],
    ['Sanchit', 'COE', '2', '9.1'],
    ['Aditya', 'IT', '2', '9.3'],
    ['Sagar', 'SE', '1', '9.5'],
    ['Prateek', 'MCE', '3', '7.8'],
    ['Sahil', 'EP', '2', '9.1']
]

# CSV filename
filename = "university_records.csv"

# Writing to CSV file
with open(filename, 'w', newline="") as csvfile:  # 'newline=""' avoids extra blank lines
    csvwriter = csv.writer(csvfile)  # Create a writer object
    
    csvwriter.writerow(fields)  # Writing the header row
    csvwriter.writerows(rows)   # Writing multiple rows

print(f"CSV file '{filename}' created successfully!")  
