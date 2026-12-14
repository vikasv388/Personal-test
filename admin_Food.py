
from database import get_connection

def admin_dashboard():
    conn = get_connection()
    cur = conn.cursor()

    print("\n====== ADMIN DASHBOARD ======")

    cur.execute("SELECT COUNT(*) FROM users WHERE role='customer'")
    print("Total Customers:", cur.fetchone()[0])

    cur.execute("SELECT COUNT(*) FROM restaurants")
    print("Total Restaurants:", cur.fetchone()[0])

    cur.execute("SELECT COUNT(*) FROM menu")
    print("Total Food Items:", cur.fetchone()[0])

    cur.execute("SELECT COUNT(*) FROM orders")
    print("Total Orders:", cur.fetchone()[0])

    cur.execute("SELECT COALESCE(SUM(total),0) FROM orders")
    print("Total Order Value: Rs.", cur.fetchone()[0])

    print("\n--- ALL ORDERS ---")

    cur.execute("""
        SELECT id,user_id,total,status FROM orders
    """)

    for order in cur.fetchall():
        print(
            f"Order: {order[0]} | Customer: {order[1]} | "
            f"Amount: Rs.{order[2]} | Status: {order[3]}"
        )

    conn.close()


def admin_menu():
    from restaurant import add_restaurant
    from menu import add_food
    from delivery import update_delivery
    from reviews import show_reviews

    while True:
        print("\n====== ADMIN MENU ======")
        print("1. Dashboard")
        print("2. Add Restaurant")
        print("3. Add Food")
        print("4. Update Delivery")
        print("5. View Reviews")
        print("6. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            admin_dashboard()
        elif choice == "2":
            add_restaurant()
        elif choice == "3":
            add_food()
        elif choice == "4":
            update_delivery()
        elif choice == "5":
            show_reviews()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")
