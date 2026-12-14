
from database import get_connection

def place_order(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT menu.food_name,menu.price,cart.quantity
        FROM cart
        JOIN menu ON cart.food_id=menu.id
        WHERE cart.user_id=?
    """, (user_id,))

    items = cur.fetchall()

    if not items:
        print("Your cart is empty!")
        conn.close()
        return None

    total = sum(price * qty for name, price, qty in items)

    cur.execute(
        "INSERT INTO orders(user_id,total) VALUES(?,?)",
        (user_id, total)
    )

    order_id = cur.lastrowid

    for name, price, qty in items:
        cur.execute("""
            INSERT INTO order_items(order_id,food_name,price,quantity)
            VALUES(?,?,?,?)
        """, (order_id, name, price, qty))

    cur.execute("DELETE FROM cart WHERE user_id=?", (user_id,))

    conn.commit()
    conn.close()

    print("Order placed successfully!")
    print("Order ID:", order_id)
    print("Total: Rs.", total)

    return order_id


def order_history(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id,total,status FROM orders
        WHERE user_id=?
    """, (user_id,))

    orders = cur.fetchall()

    print("\n--- ORDER HISTORY ---")

    for order in orders:
        print(
            f"Order ID: {order[0]} | "
            f"Amount: Rs.{order[1]} | Status: {order[2]}"
        )

    conn.close()
