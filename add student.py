import tkinter as tk
from tkinter import messagebox
from database import connect

def add_student(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Add New Student",
             font=("Arial", 20, "bold")).pack(pady=20)

    fields = ["Name", "Age", "Course", "Phone"]
    entries = {}

    for field in fields:
        tk.Label(root, text=field).pack()
        entry = tk.Entry(root)
        entry.pack()
        entries[field] = entry

    def save():
        try:
            name = entries["Name"].get().strip()
            age = int(entries["Age"].get())
            course = entries["Course"].get().strip()
            phone = entries["Phone"].get().strip()

            if not name or not course or not phone:
                raise ValueError()

            con = connect()
            con.execute(
                "INSERT INTO students(name,age,course,phone) VALUES(?,?,?,?)",
                (name, age, course, phone)
            )
            con.commit()
            con.close()

            messagebox.showinfo("Success", "Student added successfully")

        except ValueError:
            messagebox.showerror("Error", "Enter valid student details")

    tk.Button(root, text="Save Student", command=save).pack(pady=15)