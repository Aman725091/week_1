import tkinter as tk

root = tk.Tk()
root.title("Smart Voting System")
root.geometry("600x400")
root.configure(bg="#dbefff")  # light blue bg for contrast

# Simulated rounded box effect using a Frame
heading_box = tk.Frame(root, bg="white", highlightbackground="#00cccc", highlightthickness=2, bd=0)
heading_box.pack(pady=20, padx=20)

# Heading Label inside the box
heading_label = tk.Label(
    heading_box,
    text="SMART VOTING SYSTEM",
    font=("Helvetica", 20, "bold"),
    bg="white",
    fg="#00cccc",
    padx=20,
    pady=10
)
heading_label.pack()

root.mainloop()
