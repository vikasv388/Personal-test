
from database import get_connection

def view_profile(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id,name,email,role FROM users WHERE id=?",
        (user_id,)
    )

    user = cur.fetchone()
    conn.close()

    if user:
        print("\n--- USER PROFILE ---")
        print("ID:", user[0])
        print("Name:", user[1])
        print("Email:", user[2])
        print("Role:", user[3])


def update_profile(user_id):
    name = input("Enter new name: ")
    email = input("Enter new email: ")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "UPDATE users SET name=?,email=? WHERE id=?",
            (name, email, user_id)
        )
        conn.commit()
        print("Profile updated!")

    except:
        print("Email already exists!")

    conn.close()
