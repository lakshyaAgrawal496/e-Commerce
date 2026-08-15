from database.db import Database

class PaymentRepo:
    def __init__(self):
        self.db = Database()

    def create_payment(self, payment):
        self.db.cursor.execute('''INSERT INTO payments(order_id,amount,method,status)
                            VALUES (?, ?, ?, ?)''',(payment.order_id,payment.amount,payment.method,payment.status))
        self.db.conn.commit()
        return self.db.cursor.lastrowid
 
    def get_payment_by_order(self, order_id):
        self.db.cursor.execute('''SELECT * FROM payments WHERE order_id = ?''',(order_id,))
        return self.db.cursor.fetchone()
    
    def update_status(self, payment_id, status):
        self.db.cursor.execute('''UPDATE payments SET status = ? WHERE payment_id = ?''',(status, payment_id))
        self.db.conn.commit()

    
    