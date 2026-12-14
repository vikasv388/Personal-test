
from database import get_connection

def show_restaurants():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM restaurants")
    restaurants = cur.fetchall()

    print("\n--- RESTAURANTS ---")

    for r in restaurants:
        print(f"{r[0]}. {r[1]} - {r[2]}")

    conn.close()


def add_restaurant():
    name = input("Restaurant name: ")
    address = input("Restaurant address: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO restaurants(name,address) VALUES(?,?)",
        (name, address)
    )

    conn.commit()
    conn.close()

    print("Restaurant added successfully!")
