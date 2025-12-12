import tkinter as tk
from tkinter import*

w=tk.Tk()
w.title("BUTTON CREATION")
Label(w,text="FIRST NAME").grid(row=0)
Label(w,text="LAST NAME").grid(row=1)
e1=Entry(w)
e2=Entry(w)
e1.grid(row=0,column=1)
e2.grid(row=1,column=1)

mainloop()