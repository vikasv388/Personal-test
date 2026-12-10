import tkinter as tk
from tkinter import messagebox
from database import connect
from login import show_login

def show_register(root):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="New User Registration",
             font=("Arial", 20, "bold")).pack(pady=25)

    tk.Label(root, text="Username").pack()
    username = tk.Entry(root)
    username.pack()

    tk.Label(root, text="Password").pack()
    password = tk.Entry(root, show="*")
    password.pack()

    def register():
        if not username.get() or not password.get():
            messagebox.showwarning("Warning", "Fill all fields")
            return

        try:
            con = connect()
            con.execute(
                "INSERT INTO users VALUES (?, ?)",
                (username.get(), password.get())
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Registration successful")
            show_login(root)

        except Exception:
            messagebox.showerror("Error", "Username already exists")

    tk.Button(root, text="Register",
              command=register).pack(pady=15)

    tk.Button(root, text="Back to Login",
              command=lambda: show_login(root)).pack()