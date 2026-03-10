import tkinter as tk
import random
import string

# Function to generate password
def generate_password():
    length = int(length_entry.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    result_var.set(password)

# Function to copy password
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    root.update()

# Main window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")
root.configure(bg="#e8f0f2")

# Allow window resizing
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

# Title
title = tk.Label(
    root,
    text="Secure Password Generator",
    font=("Arial", 16, "bold"),
    bg="#e8f0f2"
)
title.grid(row=0, column=0, columnspan=2, pady=10)

# Password length label
length_label = tk.Label(root, text="Password Length:", bg="#e8f0f2")
length_label.grid(row=1, column=0, padx=10, pady=5, sticky="e")

# Entry box
length_entry = tk.Entry(root)
length_entry.insert(0, "12")
length_entry.grid(row=1, column=1, padx=10, pady=5, sticky="ew")

# Generate button
generate_btn = tk.Button(
    root,
    text="Generate Password",
    bg="#4CAF50",
    fg="white",
    command=generate_password
)
generate_btn.grid(row=2, column=0, columnspan=2, pady=10, sticky="ew")

# Result variable
result_var = tk.StringVar()

# Password display
result_label = tk.Label(
    root,
    textvariable=result_var,
    font=("Arial", 12),
    bg="white",
    relief="sunken"
)
result_label.grid(row=3, column=0, columnspan=2, padx=20, pady=10, sticky="ew")

# Copy button
copy_btn = tk.Button(
    root,
    text="Copy Password",
    bg="#2196F3",
    fg="white",
    command=copy_password
)
copy_btn.grid(row=4, column=0, columnspan=2, pady=10, sticky="ew")

root.mainloop()