from tkinter import *

def add():
    result.set(int(entry1.get()) + int(entry2.get()))

def subtract():
    result.set(int(entry1.get()) - int(entry2.get()))

def reset():
    entry1.delete(0, END)
    entry2.delete(0, END)
    result.set("")

root = Tk()
root.title("Calculator")

# Entry fields
entry1 = Entry(root)
entry2 = Entry(root)
entry1.grid(row=0, column=0)
entry2.grid(row=0, column=1)

# Result label
result = StringVar()
Label(root, text="Result:").grid(row=1, column=0)
Label(root, textvariable=result).grid(row=1, column=1)

# Buttons
Button(root, text="+", command=add).grid(row=2, column=0)
Button(root, text="-", command=subtract).grid(row=2, column=1)
Button(root, text="Reset", command=reset).grid(row=3, column=0, columnspan=2)

root.mainloop()
