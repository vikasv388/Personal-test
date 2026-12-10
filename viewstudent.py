import tkinter as tk
from tkinter import ttk
from database import connect

def view_students(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="All Students",
             font=("Arial", 20, "bold")).pack(pady=20)

    table = ttk.Treeview(
        root,
        columns=("ID", "Name", "Age", "Course", "Phone"),
        show="headings"
    )

    for col in ("ID", "Name", "Age", "Course", "Phone"):
        table.heading(col, text=col)
        table.column(col, width=120)

    table.pack(fill="both", expand=True)

    con = connect()
    rows = con.execute("SELECT * FROM students").fetchall()
    con.close()

    for row in rows:
        table.insert("", "end", values=row)