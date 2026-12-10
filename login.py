import tkinter as tk
from tkinter import messagebox
from database import connect
from dashboard import show_dashboard
from register import show_register

def show_login(root):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Student Management System",
             font=("Arial", 22, "bold")).pack(pady=30)

    tk.Label(root, text="Username").pack()
    username = tk.Entry(root)
    username.pack()

    tk.Label(root, text="Password").pack()
    password = tk.Entry(root, show="*")
    password.pack()

    def login():
        con = connect()
        cur = con.cursor()
        cur.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username.get(), password.get())
        )
        user = cur.fetchone()
        con.close()

        if user:
            show_dashboard(root)
        else:
            messagebox.showerror("Error", "Invalid username or password")

    tk.Button(root, text="Login", command=login,
              width=20).pack(pady=15)

    tk.Button(root, text="Register",
              command=lambda: show_register(root)).pack()