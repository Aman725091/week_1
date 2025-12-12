import tkinter as tk

root = tk.Tk()
root.title("Canvas Example")

# Create a canvas
canvas = tk.Canvas(root, width=400, height=400)
canvas.pack()

# Draw a line
canvas.create_line(50, 50, 350, 50, width=2, fill="blue")

# Draw a rectangle
canvas.create_rectangle(50, 100, 350, 200, outline="green", width=2)

# Draw an oval
canvas.create_oval(50, 250, 350, 350, outline="red", width=2)

root.mainloop()
