from repository.auth_repo import AuthRepo
from models.user import User
from exceptions.exception import *
import re
import bcrypt

class AuthService:
    def __init__(self):
        self.auth_repo = AuthRepo()

    def register(self,user_name,email,password,role):
        if not user_name or not email or not password or not role:
            raise ValueError("All fields are required") 

        #hashing
        hashed_password = bcrypt.hashpw(password.encode(),bcrypt.gensalt())
        hashed_password = hashed_password.decode()

        exp = r'^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'      #abc@mail.com
        if not re.fullmatch(exp,email):
            raise EmailFormattingError("Enter Correct email format!")

        user = self.auth_repo.get_user(email)
        if user:
            raise UserAlreadyExistsError("Error : Already a registered user\n")

        if role == "1" or role.lower() =="customer":
            user = User(None,user_name,email,hashed_password,"customer")
            return self.auth_repo.add_user(user)
        elif role == "2" or role.lower() == "admin":
            secret_key = input("Secret Key: ")
            if secret_key == "1234":
                user = User(None,user_name,email,hashed_password,"admin")
                return self.auth_repo.add_user(user)
            else:
                raise InvalidCredentialsError("Invalid credentials")
        else:
            raise ValueError("Enter valid choice")

    def login(self,email,password):
        if not email or not password:
            raise ValueError("All fields are required")

        exp = r'^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'      #abc@mail.com
        if not re.fullmatch(exp,email):
            raise EmailFormattingError("Enter Correct email format!")

        user = self.auth_repo.get_user(email)
        if user is None:
            raise UserNotFoundError("User not registered")

        stored_hash = user[3]
 
        if not bcrypt.checkpw(password.encode(),stored_hash.encode()):
            raise InvalidCredentialsError("Invalid Credentials!")

        if user:
            if user[4] == 'customer':
                customer = User(*user)
                print(f"Customer logged in successfully!")
                return customer
                
            else:
                admin = User(*user)
                print(f"Admin logged in successfully!")
                return admin
        raise InvalidCredentialsError("ERROR : Invalid credentials")

        

    