import tkinter as tk
w=tk.Tk()
w.title("my first program")
w.geometry("450x370")
# l1=tk.Label(w,text="delhi",font="33",bg="red")
# l2=tk.Label(w,text="mp",font="33",bg="blue")
# l3=tk.Label(w,text="delhi",font="33",bg="yellow")
# l4=tk.Label(w,text="delhi",font="33",bg="green")
# l1.grid(row=0,column=0)
# l2.grid(row=2,column=1)
# l3.grid(row=3,column=0)
# l4.grid(row=4,column=1)
l1=tk.Label(w,text="MUNBAI",font="30",bg="red")
l2=tk.Label(w,text="JAPAN",font="30",bg="yellow")
l3=tk.Label(w,text="DELHI",font="30",bg="white")
l4=tk.Label(w,text="RANCHI",font="30",bg="blue")
l5=tk.Label(w,text="JHARKHAND",font="30",bg="green")

l1.place(x=20,y=30,height=100,width=200)
l2.place(x=20,y=30,height=100,width=200)
l3.place(x=20,y=30,height=100,width=200)
l4.place(x=20,y=30,height=100,width=200)
l5.place(x=20,y=30,height=100,width=200)



w.mainloop()