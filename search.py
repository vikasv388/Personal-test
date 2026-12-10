import tkinter as tk
from tkinter import ttk
from database import connect

def search_student(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Search Student",
             font=("Arial", 20, "bold")).pack(pady=20)

    tk.Label(root, text="Enter Student Name").pack()
    search = tk.Entry(root)
    search.pack()

    result = ttk.Treeview(
        root,
        columns=("ID", "Name", "Age", "Course", "Phone"),
        show="headings"
    )

    for col in ("ID", "Name", "Age", "Course", "Phone"):
        result.heading(col, text=col)
        result.column(col, width=120)

    result.pack(fill="both", expand=True)

    def find():
        for item in result.get_children():
            result.delete(item)

        con = connect()
        rows = con.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + search.get() + '%',)
        ).fetchall()
        con.close()

        for row in rows:
            result.insert("", "end", values=row)

    tk.Button(root, text="Search",
              command=find).pack(pady=10)