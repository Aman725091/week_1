# import tkinter as tk
# root = tk.Tk()
# # take the data
# L = [('RollNo','Name','Branch','CGPA'),
# (1,'Jyoti Kumari','CSIT-2',8.2),
# (2,'Rashmi Sahoo','CSIT',9.1),
# (3,'Sapan Singh','CSIT-1',8.9),
# (4,'Debasish Rout','CSIT-1',9.03),
# (5,'Deepika Pusty','CST',8.79)]
# # find total number of rows and columns in list
# total_rows = len(L)
# total_columns = len(L[0])
# for i in range(total_rows):
#   for j in range(total_columns):
# E= tk.Entry(root, width=10, fg='blue',
# font=('Arial',30,'bold'))
# E.grid(row=i, column=j)
# E.insert(tk.END, L[i][j])