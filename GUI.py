
# from tkinter import*
# root=Tk()
# root.title("welcome to the GUI library")
# root.geometry('350x200')
# m=Label(root,text="HELLO MY DREA AMAN")

# m.grid()
# txt=Entry(root,width=10)
# txt.grid(column=1,row=0)
# def clicked():
#     res="you wrote"+txt.get()
#     m.configure(text=res)
# btn=Button(root,text="clicked me",fg="red",command=clicked)
# btn.grid(column=2,row=0)

# Button=Tk.Button(root,text="stop",width=55,command=root.destroy)
from tkinter import *

master = Tk()
Label(master, text='First Name').grid(row=0)
Label(master, text='Last Name').grid(row=1)
e1 = Entry(master)
e2 = Entry(master)
e1.grid(row=0, column=1)
e2.grid(row=1, column=1)
mainloop()


# root.mainloop()
