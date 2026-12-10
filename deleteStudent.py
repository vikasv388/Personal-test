import tkinter as tk
from tkinter import messagebox
from database import connect

def delete_student(root):
    for w in root.winfo_children():
        w.destroy()

    tk.Label(root, text="Delete Student",
             font=("Arial", 20, "bold")).pack(pady=30)

    tk.Label(root, text="Enter Student ID").pack()
    sid = tk.Entry(root)
    sid.pack()

    def delete():
        try:
            con = connect()
            cur = con.cursor()

            cur.execute(
                "DELETE FROM students WHERE id=?",
                (int(sid.get()),)
            )

            con.commit()
            deleted = cur.rowcount

            if deleted:
                cur.execute(
                    "DELETE FROM attendance WHERE student_id=?",
                    (int(sid.get()),)
                )
                cur.execute(
                    "DELETE FROM marks WHERE student_id=?",
                    (int(sid.get()),)
                )
                con.commit()

            con.close()

            if deleted:
                messagebox.showinfo("Success", "Student deleted")
            else:
                messagebox.showwarning("Warning", "Student not found")

        except ValueError:
            messagebox.showerror("Error", "Enter a valid ID")

    tk.Button(root, text="Delete Student",
              command=delete).pack(pady=15)