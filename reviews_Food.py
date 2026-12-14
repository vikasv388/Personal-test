
from database import get_connection

def add_review(user_id):
    from restaurant import show_restaurants
    show_restaurants()

    restaurant_id = int(input("Restaurant ID: "))
    rating = int(input("Give rating (1-5): "))
    comment = input("Write your review: ")

    if rating < 1 or rating > 5:
        print("Rating must be between 1 and 5!")
        return

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id FROM restaurants WHERE id=?",
        (restaurant_id,)
    )

    if not cur.fetchone():
        print("Restaurant not found!")
        conn.close()
        return

    cur.execute("""
        INSERT INTO reviews(user_id,restaurant_id,rating,comment)
        VALUES(?,?,?,?)
    """, (user_id, restaurant_id, rating, comment))

    conn.commit()
    conn.close()

    print("Thank you for your review!")


def show_reviews():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT users.name,restaurants.name,
        reviews.rating,reviews.comment
        FROM reviews
        JOIN users ON reviews.user_id=users.id
        JOIN restaurants ON reviews.restaurant_id=restaurants.id
    """)

    reviews = cur.fetchall()

    print("\n--- CUSTOMER REVIEWS ---")

    for review in reviews:
        print(
            f"Customer: {review[0]} | Restaurant: {review[1]} | "
            f"Rating: {review[2]}/5 | Review: {review[3]}"
        )

    conn.close()
