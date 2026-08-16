from database.db import Database

class ProductRepo:
    def __init__(self):
        self.db = Database()

    def add_product(self,product_name,category,description,unit_price):
        self.db.cursor.execute('''INSERT INTO products(product_name,category,description,unit_price)
                                VALUES (?,?,?,?)''',(product_name,category,description,unit_price))
        self.db.conn.commit()
        return self.db.cursor.lastrowid   #return last operation row id
 
    def get_product_by_name(self, search_term):
        like_term = f"%{search_term}%"
        self.db.cursor.execute('''SELECT * FROM products WHERE product_name LIKE ?
                                OR category LIKE ? OR description LIKE ?''',(like_term, like_term, like_term))
        return self.db.cursor.fetchall() 

    def get_product_by_id(self,product_id):
        self.db.cursor.execute('''SELECT * FROM products WHERE product_id = ?''',(product_id,))
        return self.db.cursor.fetchone()
        
        
        