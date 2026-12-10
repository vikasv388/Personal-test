import tkinter as tk
from tkinter import messagebox
from database import connect

def update_student(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Update Student",
             font=("Arial", 20, "bold")).pack(pady=20)

    tk.Label(root, text="Student ID").pack()
    sid = tk.Entry(root)
    sid.pack()

    fields = ["Name", "Age", "Course", "Phone"]
    entries = {}

    for field in fields:
        tk.Label(root, text=field).pack()
        e = tk.Entry(root)
        e.pack()
        entries[field] = e

    def update():
        try:
            con = connect()
            cur = con.cursor()

            cur.execute("""
                UPDATE students
                SET name=?, age=?, course=?, phone=?
                WHERE id=?
            """, (
                entries["Name"].get(),
                int(entries["Age"].get()),
                entries["Course"].get(),
                entries["Phone"].get(),
                int(sid.get())
            ))

            con.commit()
            changed = cur.rowcount
            con.close()

            if changed:
                messagebox.showinfo("Success", "Student updated")
            else:
                messagebox.showwarning("Warning", "Student ID not found")

        except ValueError:
            messagebox.showerror("Error", "Enter valid details")

    tk.Button(root, text="Update", command=update).pack(pady=15)