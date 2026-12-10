import tkinter as tk
from tkinter import messagebox
from database import connect

def attendance(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Student Attendance",
             font=("Arial", 20, "bold")).pack(pady=20)

    labels = ["Student ID", "Date (YYYY-MM-DD)", "Status"]
    entries = {}

    for label in labels:
        tk.Label(root, text=label).pack()
        entry = tk.Entry(root)
        entry.pack()
        entries[label] = entry

    def save():
        try:
            sid = int(entries["Student ID"].get())
            date = entries["Date (YYYY-MM-DD)"].get()
            status = entries["Status"].get().capitalize()

            if status not in ["Present", "Absent"]:
                raise ValueError("Status must be Present or Absent")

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
                INSERT INTO attendance(student_id,date,status)
                VALUES(?,?,?)
            """, (sid, date, status))

            con.commit()
            con.close()

            messagebox.showinfo("Success", "Attendance saved")

        except ValueError as e:
            messagebox.showerror("Error", str(e))

    tk.Button(root, text="Save Attendance",
              command=save).pack(pady=15)