import tkinter as tk
from tkinter import messagebox

# Sample login credentials (username:password)
user_data = [
    ["admin", "admin123"],
    ["user1", "pass1"],
    ["john", "doe123"]
]

# Function to validate login
def validate_login():
    uname = username_entry.get()
    pwd = password_entry.get()
    if [uname, pwd] in user_data:
        messagebox.showinfo("Login Status", "Login Successful")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# Create window
root = tk.Tk()
root.title("Login Frame")

# Create layout
tk.Label(root, text="Username:").grid(row=0, column=0, padx=10, pady=5)
username_entry = tk.Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Password:").grid(row=1, column=0, padx=10, pady=5)
password_entry = tk.Entry(root, show='*')
password_entry.grid(row=1, column=1, padx=10, pady=5)

# Submit button
submit_btn = tk.Button(root, text="Login", command=validate_login)
submit_btn.grid(row=2, columnspan=2, pady=10)

root.mainloop()
