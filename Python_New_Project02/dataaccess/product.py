import sqlite3

DB_FILE = "products.db"

# ایجاد جدول در صورت نبود
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            ID INTEGER PRIMARY KEY,
            title TEXT,
            brand TEXT,
            price INTEGER,
            expire_date TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_product(product):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO products (ID, title, brand, price, expire_date) VALUES (?, ?, ?, ?, ?)",
                   (product["ID"], product["title"], product["brand"], product["price"], product["expire_date"]))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE ID=?", (product_id,))
    conn.commit()
    conn.close()

def get_products():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    rows = cursor.fetchall()
    conn.close()
    products = []
    for row in rows:
        products.append({
            "ID": row[0],
            "title": row[1],
            "brand": row[2],
            "price": row[3],
            "expire_date": row[4]
        })
    return products
