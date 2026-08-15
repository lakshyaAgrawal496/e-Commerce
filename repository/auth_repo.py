from database.db import Database

class AuthRepo:
    def __init__(self):
        self.db = Database()

    def add_user(self, user):
        self.db.cursor.execute('''INSERT INTO users(user_name,email,password,role)
                            VALUES (?, ?, ?, ?)''',(user.user_name,user.email,user.password,user.role))
        self.db.conn.commit()
        return self.db.cursor.lastrowid

    def get_user(self, email):
        self.db.cursor.execute('''SELECT * FROM users WHERE email = ?''',(email,))
        return self.db.cursor.fetchone()
    