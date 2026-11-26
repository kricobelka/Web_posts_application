from schemas.user import CreateUser
from models.user import users
from sqlalchemy import insert, select, update, delete


class UserRepository:
    def __init__(self, connection):
        self.connection = connection

    # def hash_password(self, raw_password):
    #     return hashed_password # Implement your password hashing logic here

    def create_user(self, user: CreateUser):
        raw_password = user.password.get_secret_value()
        hashed_password = hash_password(raw_password)  # Assuming you have a function to hash the password
        query = insert(users).values(
            username=user.username, email=str(user.email), hashed_password=hashed_password
            )

        