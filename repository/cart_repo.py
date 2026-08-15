from database.db import Database

class CartRepo:
    def __init__(self):
        self.db = Database()

    def create_cart(self, user_id):
        self.db.cursor.execute('''INSERT INTO carts(user_id) VALUES (?)''',(user_id,))
        self.db.conn.commit()
        return self.db.cursor.lastrowid

    def add_to_cart(self, cart_id, product_id,product_name, quantity):
        self.db.cursor.execute('''SELECT quantity FROM cart_items WHERE cart_id = ? AND product_id=?''',(cart_id, product_id))
        row = self.db.cursor.fetchone()

        if row is None:
            self.db.cursor.execute('''INSERT INTO cart_items(cart_id, product_id, product_name, quantity) VALUES (?, ?, ?, ?)''',
                                   (cart_id,product_id,product_name,quantity))
        else:
            self.db.cursor.execute('''UPDATE cart_items SET quantity = quantity+? WHERE cart_id = ? AND product_id = ?''',
                                    (quantity,cart_id,product_id))
        self.db.conn.commit()

    def remove_from_cart(self, cart_id, product_id):
        self.db.cursor.execute('''DELETE FROM cart_items WHERE cart_id = ? AND product_id = ?''',(cart_id, product_id))
        self.db.conn.commit()

    def cart_exist(self, user_id):
        self.db.cursor.execute('''SELECT cart_id FROM carts WHERE user_id = ?''',(user_id,))
        row = self.db.cursor.fetchone()
        return row[0] if row else None

    def get_cart(self,cart_id):
        self.db.cursor.execute('''SELECT product_id, product_name, quantity FROM cart_items WHERE cart_id = ?''',(cart_id,))
        return self.db.cursor.fetchall()

    def clear_cart(self, cart_id):
        self.db.cursor.execute('''DELETE FROM cart_items WHERE cart_id = ?''',(cart_id,))
        self.db.conn.commit()

       
        
