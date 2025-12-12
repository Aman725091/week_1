import tkinter as tk
w=tk.Tk()
w.title("calculator")
w.geometry("800x400")

def Add():
    res=float(e1.get())+float(e2.get())
    l3.config(text=res)
def Sub():
    res=float(e1.get())-float(e2.get())
    l3.config(text=res)
def div():
    res=float(e1.get())/float(e2.get())
    l3.config(text=res)
def mul():
    res=float(e1.get())*float(e2.get())
    l3.config(text=res)
def close():
    w.destroy()
def reset():
    e1.delete(0,tk.END)
    e2.delete(0,tk.END)


l1=tk.Label(w,text="ENTER FIRST NUMBER")
l2=tk.Label(w,text="ENTER 2ND NUMBER")
l3=tk.Label(w,text="Result",font=('arial','12','bold'))


e1=tk.Entry(w,bd=2)
e1.insert(0,5)
e2=tk.Entry(w,bd=2)
e2.insert(1,5)


b1=tk.Button(w,text="+",command=Add,width=3,font=('bold'),bg='red')
b2=tk.Button(w,text="-",command=Sub,width=5,font=('bold'),bg='yellow')
b3=tk.Button(w,text="/",command=div,width=5,font=('bold'),bg='blue')
b4=tk.Button(w,text="x",command=mul,width=5,font=('bold'))
b5=tk.Button(w,text="Reset",command=reset,width=5,font=('bold'),bg='pink')
b6=tk.Button(w,text="Exit",command=close,width=5,font=('bold'),bg='green')



l1.place(x=70,y=70)
l2.place(x=70,y=100)
l3.place(x=400,y=70)

e1.place(x=200,y=70)
e2.place(x=200,y=100)

b1.place(x=100,y=150)
b2.place(x=200,y=150)
b3.place(x=300,y=150)
b4.place(x=400,y=150)
b5.place(x=500,y=150)
b6.place(x=600,y=150)

w.mainloop()