
import sqlite3

DB_NAME = "food_ordering.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def initialize_database():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        role TEXT DEFAULT 'customer'
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS restaurants(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        address TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS menu(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurant_id INTEGER,
        food_name TEXT,
        price REAL,
        FOREIGN KEY(restaurant_id) REFERENCES restaurants(id)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS cart(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        food_id INTEGER,
        quantity INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        total REAL,
        status TEXT DEFAULT 'Placed'
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS order_items(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        food_name TEXT,
        price REAL,
        quantity INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS payments(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        amount REAL,
        method TEXT,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS deliveries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        order_id INTEGER,
        address TEXT,
        status TEXT DEFAULT 'Preparing'
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS reviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        restaurant_id INTEGER,
        rating INTEGER,
        comment TEXT
    )
    """)

    cur.execute("""
    INSERT OR IGNORE INTO users(name,email,password,role)
    VALUES('Admin','admin@gmail.com','admin123','admin')
    """)

    cur.execute("""
    INSERT OR IGNORE INTO restaurants(id,name,address)
    VALUES(1,'Food Corner','Main Market')
    """)

    cur.execute("""
    INSERT OR IGNORE INTO menu(id,restaurant_id,food_name,price)
    VALUES
    (1,1,'Pizza',250),
    (2,1,'Burger',120),
    (3,1,'Pasta',180),
    (4,1,'Sandwich',100),
    (5,1,'French Fries',90)
    """)

    conn.commit()
    conn.close()
