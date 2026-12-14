
from database import get_connection

def create_delivery(order_id):
    address = input("Enter delivery address: ")

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO deliveries(order_id,address)
        VALUES(?,?)
    """, (order_id, address))

    conn.commit()
    conn.close()

    print("Delivery registered!")


def track_delivery(order_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT address,status FROM deliveries
        WHERE order_id=?
    """, (order_id,))

    delivery = cur.fetchone()

    if delivery:
        print("\n--- DELIVERY DETAILS ---")
        print("Address:", delivery[0])
        print("Status:", delivery[1])
    else:
        print("Delivery not found!")

    conn.close()


def update_delivery():
    order_id = int(input("Enter order ID: "))

    print("1. Preparing")
    print("2. Out for Delivery")
    print("3. Delivered")

    choice = input("Choose status: ")

    statuses = {
        "1": "Preparing",
        "2": "Out for Delivery",
        "3": "Delivered"
    }

    if choice not in statuses:
        print("Invalid choice!")
        return

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE deliveries SET status=?
        WHERE order_id=?
    """, (statuses[choice], order_id))

    cur.execute("""
        UPDATE orders SET status=?
        WHERE id=?
    """, (statuses[choice], order_id))

    conn.commit()
    conn.close()

    print("Delivery status updated!")
