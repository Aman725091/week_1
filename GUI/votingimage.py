
import tkinter as tk
from tkinter import messagebox

def vote(party):
    messagebox.showinfo("Vote Cast", f"You voted for {party}")

root = tk.Tk()
root.title("Smart Voting System")
root.geometry("600x400")
root.configure(bg="#f0f8ff")

# Title - CENTERED
title = tk.Label(root, text="SMART VOTING SYSTEM", font=("Helvetica", 16, "bold"), bg="#f0f8ff", fg="#00cccc")
title.pack(pady=20)
heading_label = tk.Label(
    title,
    text="SMART VOTING SYSTEM",
    font=("Helvetica", 20, "bold"),
    bg="orange",
    fg="#00cccc",
    padx=20,
    pady=10
)

# Frame for buttons (RIGHT side)
button_frame = tk.Frame(root, bg="#f0f8ff")
button_frame.pack(anchor="e", padx=20)  # Align frame to the RIGHT

# Party button data
parties = [
    ("BJP", "1", "#ff9933"),
    ("CONGRESS", "2", "#3399ff"),
    ("AAP", "3", "#66ccff"),
    ("NOTA", "4", "#ff6666")
]

for party, number, color in parties:
    btn = tk.Button(button_frame,
                    text=f'Press "{number}" for "{party}"',
                    font=("Helvetica", 14),
                    width=30,
                    bg=color,
                    fg="white",
                    anchor="e",  # Text aligned to right
                    justify="right",
                    command=lambda p=party: vote(p))
    btn.pack(pady=10)
    heading_label.pack()

root.mainloop()
