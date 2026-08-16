from database.db import Database

class ReturnRepo:
    def __init__(self):
        self.db = Database()

    def create_return(self, return_request):
        self.db.cursor.execute('''INSERT INTO return_requests(order_id,reason,status)
                            VALUES (?, ?, ?)''', (return_request.order_id,return_request.reason,return_request.status))
        self.db.conn.commit()
        return self.db.cursor.lastrowid

    def get_return(self, return_id):
        self.db.cursor.execute('''SELECT * FROM return_requests WHERE return_id = ?''', (return_id,))
        return self.db.cursor.fetchone()

    