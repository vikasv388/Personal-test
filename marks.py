import tkinter as tk
from tkinter import ttk, messagebox
from database import connect

def marks(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Student Marks Management",
             font=("Arial", 20, "bold")).pack(pady=20)

    fields = ["Student ID", "Subject", "Marks"]
    entries = {}

    for field in fields:
        tk.Label(root, text=field).pack()
        e = tk.Entry(root)
        e.pack()
        entries[field] = e

    def save():
        try:
            sid = int(entries["Student ID"].get())
            subject = entries["Subject"].get().strip()
            score = float(entries["Marks"].get())

            if not subject or not 0 <= score <= 100:
                raise ValueError("Enter a subject and marks from 0 to 100")

            con = connect()
            cur = con.cursor()

            student = cur.execute(
                "SELECT id FROM students WHERE id=?", (sid,)
            ).fetchone()

            if not student:
                con.close()
                messagebox.showerror("Error", "Student not found")
                return

            cur.execute("""
                INSERT INTO marks(student_id,subject,marks)
                VALUES(?,?,?)
            """, (sid, subject, score))

            con.commit()
            con.close()

            messagebox.showinfo("Success", "Marks saved successfully")

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    tk.Button(root, text="Save Marks", command=save).pack(pady=15)

    def view():
        con = connect()
        rows = con.execute("""
            SELECT student_id, subject, marks
            FROM marks ORDER BY student_id
        """).fetchall()
        con.close()

        output.delete(*output.get_children())

        for row in rows:
            output.insert("", "end", values=row)

    tk.Button(root, text="View Marks", command=view).pack()

    output = ttk.Treeview(
        root,
        columns=("Student ID", "Subject", "Marks"),
        show="headings"
    )

    for col in ("Student ID", "Subject", "Marks"):
        output.heading(col, text=col)

    output.pack(fill="both", expand=True)