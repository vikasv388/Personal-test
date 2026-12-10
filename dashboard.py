import tkinter as tk
from add_student import add_student
from view_student import view_students
from update_student import update_student
from delete_student import delete_student
from search_student import search_student
from attendance import attendance
from marks import marks
from login import show_login

def show_dashboard(root):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="STUDENT DASHBOARD",
             font=("Arial", 24, "bold")).pack(pady=25)

    buttons = [
        ("Add Student", add_student),
        ("View Students", view_students),
        ("Update Student", update_student),
        ("Delete Student", delete_student),
        ("Search Student", search_student),
        ("Attendance", attendance),
        ("Student Marks", marks)
    ]

    for name, function in buttons:
        tk.Button(root, text=name, width=25,
                  command=lambda f=function: f(root)).pack(pady=5)

    tk.Button(root, text="Logout",
              command=lambda: show_login(root)).pack(pady=15)