from database.db import Database

class OrderRepo:
    def __init__(self):
        self.db = Database()

    def create_order(self, order):
        self.db.cursor.execute('''INSERT INTO orders(user_id,total_amount,discount_amount,final_amount,status)
                            VALUES (?, ?, ?, ?, ?)''',(order.user_id,order.total_amount,order.discount_amount,order.final_amount,order.status))
        self.db.conn.commit()
        return self.db.cursor.lastrowid

    def add_order_item(self, order_id, item):
        self.db.cursor.execute('''INSERT INTO order_items(order_id,product_id,product_name,quantity,unit_price)
                            VALUES (?, ?, ?, ?, ?)''',(order_id,item.product_id,item.product_name,item.quantity,item.unit_price))
        self.db.conn.commit()

    def get_order(self, order_id):
        self.db.cursor.execute('''SELECT * FROM orders WHERE order_id = ?''',(order_id,))  
        return self.db.cursor.fetchone()

    def get_all_orders(self):
        self.db.cursor.execute('''SELECT * FROM orders''')
        return self.db.cursor.fetchall()

    def get_order_history(self,user_id):
        self.db.cursor.execute('''SELECT * FROM orders WHERE user_id = ?''',(user_id,))
        return self.db.cursor.fetchall()

    def get_order_item(self,order_id):
        self.db.cursor.execute('''SELECT product_id, product_name, quantity, unit_price FROM order_items WHERE order_id = ?''',(order_id,))
        return self.db.cursor.fetchall()

    def update_status(self, order_id, status):
        self.db.cursor.execute('''UPDATE orders SET status = ? WHERE order_id = ? ''',
                               (status,order_id))
        self.db.conn.commit()

    