
from database import get_connection

def make_payment(order_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT total FROM orders WHERE id=?",
        (order_id,)
    )

    order = cur.fetchone()

    if not order:
        print("Order not found!")
        conn.close()
        return

    print("\n--- PAYMENT OPTIONS ---")
    print("1. Cash on Delivery")
    print("2. UPI (Demo)")

    choice = input("Choose payment method: ")

    if choice == "1":
        method = "Cash on Delivery"
        status = "Pending"

    elif choice == "2":
        method = "UPI Demo"
        status = "Demo Successful"

    else:
        print("Invalid choice!")
        conn.close()
        return

    cur.execute("""
        INSERT INTO payments(order_id,amount,method,status)
        VALUES(?,?,?,?)
    """, (order_id, order[0], method, status))

    conn.commit()
    conn.close()

    print("Payment record saved!")
    print("Amount: Rs.", order[0])
    print("Method:", method)
    print("Status:", status)
