from database.db import Database

class InventoryRepo:
    def __init__(self):
        self.db = Database()

    def add_inventory(self,product_id,quantity):
        self.db.cursor.execute('''INSERT INTO inventory(product_id, quantity) VALUES (?, ?)''',
            (product_id,quantity)
        )
        self.db.conn.commit()

    def get_inventory(self, product_id):
        self.db.cursor.execute('''SELECT * FROM inventory WHERE product_id = ?''',(product_id,))
        return self.db.cursor.fetchone()

    def adjust_inventory(self, product_id, delta):
        self.db.cursor.execute('''UPDATE inventory SET quantity = quantity+? WHERE product_id=?''',(delta, product_id))
        self.db.conn.commit()

    def set_inventory(self, product_id, quantity):
        self.db.cursor.execute('''UPDATE inventory SET quantity = ? WHERE product_id=?''',(quantity, product_id))
        self.db.conn.commit()
