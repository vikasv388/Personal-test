
from database import get_connection

def register():
    name = input("Enter name: ")
    email = input("Enter email: ")
    password = input("Enter password: ")

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )
        conn.commit()
        print("Registration successful!")

    except:
        print("Email already registered!")

    conn.close()


def login():
    email = input("Enter email: ")
    password = input("Enter password: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id,name,role FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cur.fetchone()
    conn.close()

    if user:
        print("Welcome", user[1])
        return user

    print("Invalid email or password!")
    return None
