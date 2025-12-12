import tkinter as tk

root = tk.Tk()
root.title("Student Entry Form")

frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

# Labels and Entries
tk.Label(frame, text="Name:").grid(row=0, column=0, padx=5, pady=5)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Roll Number:").grid(row=1, column=0, padx=5, pady=5)
roll_entry = tk.Entry(frame)
roll_entry.grid(row=1, column=1, padx=5, pady=5)

root.mainloop()
