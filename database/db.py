import sqlite3

class Database:
    instance = None

    def __new__(cls):
        if cls.instance is None:
            cls.instance = super().__new__(cls)
        return cls.instance

    def __init__(self):
        if hasattr(self, 'conn'):
            try:
                self.conn.execute("SELECT 1")
                return
            except sqlite3.ProgrammingError:
                pass 

        self.conn = sqlite3.connect("database.db")
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()

    def create_table(self):
        with self.conn:
            self.cursor.executescript('''
                CREATE TABLE IF NOT EXISTS users(
                    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS products(
                    product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    product_name TEXT NOT NULL,
                    category TEXT,
                    description TEXT,
                    unit_price REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS inventory(
                    product_id INTEGER PRIMARY KEY,
                    quantity INTEGER NOT NULL DEFAULT 0,
                    FOREIGN KEY(product_id) REFERENCES products(product_id)
                );

                CREATE TABLE IF NOT EXISTS carts(
                    cart_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL UNIQUE,
                    FOREIGN KEY(user_id) REFERENCES users(user_id)
                );

                CREATE TABLE IF NOT EXISTS cart_items(
                    cart_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    cart_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    quantity INTEGER NOT NULL,
                    FOREIGN KEY(cart_id) REFERENCES carts(cart_id),
                    FOREIGN KEY(product_id) REFERENCES products(product_id)
                );

                CREATE TABLE IF NOT EXISTS orders(
                    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    total_amount REAL NOT NULL,
                    discount_amount REAL DEFAULT 0,
                    final_amount REAL NOT NULL,
                    status TEXT NOT NULL,
                    ordered_at TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(user_id)
                );

                CREATE TABLE IF NOT EXISTS order_items(
                    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    product_name TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    unit_price REAL NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id),
                    FOREIGN KEY (product_id) REFERENCES products(product_id)
                );

                CREATE TABLE IF NOT EXISTS payments(
                    payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    amount REAL NOT NULL,
                    method TEXT NOT NULL,
                    status TEXT NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id)
                );

                CREATE TABLE IF NOT EXISTS return_requests(
                    return_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    reason TEXT,
                    status TEXT NOT NULL,
                    FOREIGN KEY (order_id) REFERENCES orders(order_id)
                )''')

    def close(self):
        self.cursor.close()
        self.conn.close()
