
from database import get_connection

def show_menu():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT menu.id, restaurants.name,
        menu.food_name, menu.price
        FROM menu
        JOIN restaurants
        ON menu.restaurant_id=restaurants.id
    """)

    items = cur.fetchall()

    print("\n--- FOOD MENU ---")

    for item in items:
        print(
            f"ID: {item[0]} | Restaurant: {item[1]} | "
            f"{item[2]} | Rs.{item[3]}"
        )

    conn.close()


def add_food():
    show_restaurants()

    restaurant_id = int(input("Restaurant ID: "))
    food_name = input("Food name: ")
    price = float(input("Food price: "))

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """INSERT INTO menu(restaurant_id,food_name,price)
        VALUES(?,?,?)""",
        (restaurant_id, food_name, price)
    )

    conn.commit()
    conn.close()

    print("Food added successfully!")
