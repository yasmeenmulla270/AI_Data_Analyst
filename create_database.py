import sqlite3

#create dummy db
conn=sqlite3.connect("amazon.db")
cursor=conn.cursor()


#create table
#tables: customers, orders, products,order_items
cursor.execute("""
    CREATE TABLE IF NOT EXISTS  customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
         name TEXT,
         email TEXT,
         city TEXT,
         join_date TEXT
               )      
               
           """  )

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        category TEXT ,
        price REAL 
          )
               """)

cursor.execute("""

    CREATE TABLE IF NOT EXISTS  orders (
        order_id INTEGER PRIMARY KEY AUTOINCREMENT,  
        customer_id INTEGER,
        order_date TEXT,
        total_amount REAL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                 )
               """)

cursor.execute("""
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    subtotal REAL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
""")

#Enter dummy data into above tables


# Insert dummy customers
customers = [
    ("John Doe", "john.doe@example.com", "New York", "2023-01-10"),
    ("Sarah Johnson", "sarah.j@example.com", "Los Angeles", "2023-02-18"),
    ("Michael Smith", "m.smith@example.com", "Chicago", "2023-03-12"),
    ("Emily Davis", "emily.d@example.com", "Houston", "2023-04-05"),
    ("David Wilson", "davidw@example.com", "Phoenix", "2023-05-20"),
    ("Sophia Martinez", "sophia.m@example.com", "Philadelphia", "2023-06-07"),
    ("Daniel Anderson", "daniel.and@example.com", "San Antonio", "2023-07-15"),
    ("Olivia Brown", "olivia.b@example.com", "San Diego", "2023-08-21"),
    ("James Taylor", "james.taylor@example.com", "Dallas", "2023-09-03"),
    ("Emma Thomas", "emma.thomas@example.com", "San Jose", "2023-10-11")
]

cursor.executemany("""
    INSERT INTO customers (name, email, city, join_date)
    VALUES (?, ?, ?, ?)
""", customers)



# Insert dummy products
products = [
    ("Wireless Mouse", "Electronics", 19.99),
    ("USB-C Cable", "Electronics", 9.99),
    ("Coffee Maker", "Home", 49.99),
    ("Yoga Mat", "Fitness", 24.99),
    ("Blender", "Home", 39.99),
    ("Bluetooth Speaker", "Electronics", 29.99),
    ("LED Desk Lamp", "Office", 17.99),
    ("Backpack", "Travel", 34.99),
    ("Water Bottle", "Fitness", 12.99),
    ("Notebook Set", "Office", 8.49)
]

cursor.executemany("""
    INSERT INTO products (name, category, price)
    VALUES (?, ?, ?)
""", products)



# Insert dummy orders (assumes customer_id from 1 to 10 exist)
orders = [
    (1, "2023-12-01", 59.99),
    (2, "2023-12-02", 19.99),
    (3, "2023-12-03", 89.99),
    (4, "2023-12-04", 24.99),
    (5, "2023-12-05", 49.99),
    (6, "2023-12-06", 39.99),
    (7, "2023-12-07", 29.99),
    (8, "2023-12-08", 12.99),
    (9, "2023-12-09", 74.50),
    (10, "2023-12-10", 95.20)
]

cursor.executemany("""
    INSERT INTO orders (customer_id, order_date, total_amount)
    VALUES (?, ?, ?)
""", orders)


order_items_data = [
    (1, 1, 2, 19.98),   # order_id, product_id, quantity, subtotal
    (1, 3, 1, 49.99),
    (2, 1, 1, 19.99),
    (3, 4, 2, 49.98),
    (4, 5, 1, 39.99),
    (5, 2, 2, 19.98),
    (6, 6, 1, 29.99),
    (7, 9, 3, 38.97),
    (8, 10, 1, 8.49),
    (9, 7, 2, 35.98),
    (10, 8, 1, 34.99)
]

cursor.executemany("""
    INSERT INTO order_items (order_id, product_id, quantity, subtotal)
    VALUES (?, ?, ?, ?)
""", order_items_data)

#commit changes and close connection
conn.commit()
conn.close()
print("Data inserted successfully into Amazon.db database.") 

