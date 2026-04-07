import random
import string
import tkinter as tk
from tkinter import messagebox

# Function to check strength
def check_strength(password):
    strength = 0
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    if strength <= 2:
        return "Weak ❌"
    elif strength == 3:
        return "Medium ⚠️"
    else:
        return "Strong ✅"

# Generate password
def generate_password():
    try:
        length = int(length_entry.get())
    except:
        messagebox.showerror("Error", "Enter valid length")
        return

    characters = ""
    selected_types = []

    if var_letters.get():
        characters += string.ascii_letters
        selected_types.append(string.ascii_letters)

    if var_digits.get():
        characters += string.digits
        selected_types.append(string.digits)

    if var_symbols.get():
        characters += string.punctuation
        selected_types.append(string.punctuation)

    if characters == "":
        messagebox.showerror("Error", "Select at least one option!")
        return

    if length < len(selected_types):
        messagebox.showerror("Error", "Length too short!")
        return

    password = []

    for char_type in selected_types:
        password.append(random.choice(char_type))

    for _ in range(length - len(password)):
        password.append(random.choice(characters))

    random.shuffle(password)
    final_password = "".join(password)

    result_var.set(final_password)
    strength_var.set("Strength: " + check_strength(final_password))

# Copy password
def copy_password():
    if result_var.get() == "":
        return
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    copy_btn.config(text="Copied ✔")
    root.after(1500, lambda: copy_btn.config(text="Copy"))

# Show/Hide password
def toggle_password():
    if show_var.get():
        result_entry.config(show="")
    else:
        result_entry.config(show="*")

# App window
root = tk.Tk()
root.title("🔐 Password Generator Pro")
root.geometry("420x400")
root.configure(bg="#1e1e2f")
root.resizable(False, False)

# Title
tk.Label(root, text="Password Generator", font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

# Frame
frame = tk.Frame(root, bg="#2c2c3e", padx=10, pady=10)
frame.pack(pady=10)

# Length
tk.Label(frame, text="Password Length", bg="#2c2c3e", fg="white").grid(row=0, column=0)
length_entry = tk.Entry(frame)
length_entry.grid(row=0, column=1, pady=5)

# Options
var_letters = tk.IntVar()
var_digits = tk.IntVar()
var_symbols = tk.IntVar()

tk.Checkbutton(frame, text="Letters", variable=var_letters,
               bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").grid(row=1, column=0, sticky="w")
tk.Checkbutton(frame, text="Numbers", variable=var_digits,
               bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").grid(row=2, column=0, sticky="w")
tk.Checkbutton(frame, text="Symbols", variable=var_symbols,
               bg="#2c2c3e", fg="white", selectcolor="#2c2c3e").grid(row=3, column=0, sticky="w")

# Generate button
tk.Button(root, text="Generate", command=generate_password,
          bg="#4CAF50", fg="white", width=20).pack(pady=10)

# Result
result_var = tk.StringVar()
result_entry = tk.Entry(root, textvariable=result_var, font=("Arial", 12),
                        justify="center", width=25)
result_entry.pack(pady=5)

# Strength label
strength_var = tk.StringVar()
tk.Label(root, textvariable=strength_var, bg="#1e1e2f",
         fg="lightgreen").pack()

# Show password toggle
show_var = tk.IntVar()
tk.Checkbutton(root, text="Show Password", variable=show_var,
               command=toggle_password,
               bg="#1e1e2f", fg="white", selectcolor="#1e1e2f").pack()

# Copy button
copy_btn = tk.Button(root, text="Copy", command=copy_password,
                     bg="#2196F3", fg="white", width=15)
copy_btn.pack(pady=10)

root.mainloop()


