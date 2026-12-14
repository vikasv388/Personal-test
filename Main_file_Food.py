
from database import initialize_database
from authentication import register, login
from user import view_profile, update_profile
from restaurant import show_restaurants
from menu import show_menu
from cart import add_to_cart, view_cart, remove_from_cart
from orders import place_order, order_history
from payment import make_payment
from delivery import create_delivery, track_delivery
from reviews import add_review
from admin import admin_menu


def customer_menu(user_id):

    while True:
        print("\n====== FOOD ORDERING SYSTEM ======")
        print("1. View Profile")
        print("2. Update Profile")
        print("3. View Restaurants")
        print("4. View Food Menu")
        print("5. Add Food to Cart")
        print("6. View Cart")
        print("7. Remove Food from Cart")
        print("8. Place Order")
        print("9. Order History")
        print("10. Make Payment")
        print("11. Create Delivery")
        print("12. Track Delivery")
        print("13. Give Review")
        print("14. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_profile(user_id)

        elif choice == "2":
            update_profile(user_id)

        elif choice == "3":
            show_restaurants()

        elif choice == "4":
            show_menu()

        elif choice == "5":
            add_to_cart(user_id)

        elif choice == "6":
            view_cart(user_id)

        elif choice == "7":
            remove_from_cart(user_id)

        elif choice == "8":
            order_id = place_order(user_id)

            if order_id:
                make_payment(order_id)
                create_delivery(order_id)

        elif choice == "9":
            order_history(user_id)

        elif choice == "10":
            order_id = int(input("Enter order ID: "))
            make_payment(order_id)

        elif choice == "11":
            order_id = int(input("Enter order ID: "))
            create_delivery(order_id)

        elif choice == "12":
            order_id = int(input("Enter order ID: "))
            track_delivery(order_id)

        elif choice == "13":
            add_review(user_id)

        elif choice == "14":
            print("Logged out successfully!")
            break

        else:
            print("Invalid choice!")


def main():

    initialize_database()

    while True:

        print("\n================================")
        print("     ONLINE FOOD ORDERING")
        print("================================")

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            user = login()

            if user:
                user_id = user[0]
                role = user[2]

                if role == "admin":
                    admin_menu()
                else:
                    customer_menu(user_id)

        elif choice == "3":
            print("Thank you for using our system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
