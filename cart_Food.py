
from database import get_connection

def add_to_cart(user_id):
    from menu import show_menu
    show_menu()

    food_id = int(input("Enter food ID: "))
    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Invalid quantity!")
        return

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id FROM menu WHERE id=?", (food_id,))
    if not cur.fetchone():
        print("Food not found!")
        conn.close()
        return

    cur.execute("""
        SELECT id,quantity FROM cart
        WHERE user_id=? AND food_id=?
    """, (user_id, food_id))

    existing = cur.fetchone()

    if existing:
        cur.execute(
            "UPDATE cart SET quantity=? WHERE id=?",
            (existing[1] + quantity, existing[0])
        )
    else:
        cur.execute(
            "INSERT INTO cart(user_id,food_id,quantity) VALUES(?,?,?)",
            (user_id, food_id, quantity)
        )

    conn.commit()
    conn.close()

    print("Food added to cart!")


def view_cart(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT cart.food_id,menu.food_name,
        menu.price,cart.quantity,
        menu.price*cart.quantity
        FROM cart
        JOIN menu ON cart.food_id=menu.id
        WHERE cart.user_id=?
    """, (user_id,))

    items = cur.fetchall()
    total = 0

    print("\n--- YOUR CART ---")

    for item in items:
        print(
            f"{item[1]} x {item[3]} = Rs.{item[4]}"
        )
        total += item[4]

    print("Total Amount: Rs.", total)
    conn.close()


def remove_from_cart(user_id):
    view_cart(user_id)

    food_id = int(input("Enter food ID to remove: "))

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM cart WHERE user_id=? AND food_id=?",
        (user_id, food_id)
    )

    conn.commit()
    conn.close()

    print("Item removed from cart!")
