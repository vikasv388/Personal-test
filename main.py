import tkinter as tk
from database import create_tables
from login import show_login

create_tables()

root = tk.Tk()
root.title("Student Management System")
root.geometry("700x500")

show_login(root)

root.mainloop()