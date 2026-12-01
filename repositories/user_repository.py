from schemas.user import CreateUser, VerifyUser
from models.user import users
from sqlalchemy import insert, select, update, delete
from utils.security import hash_password, verify_password
from exceptions.user_exceptions import UserAlreadyExistsException, EmailAlreadyExistsException, UserNotFoundException, IncorrectPasswordException

class UserRepository:
    def __init__(self, connection):
        self.connection = connection

    def get_user_by_email(self, email: str):
        query = select(users).where(users.c.email == email)
        query_result = self.connection.execute(query)
        found_user = query_result.mappings().one_or_none()
        return found_user

    def register_user(self, user: CreateUser):
        raw_password = user.password.get_secret_value()
        hashed_password = hash_password(raw_password)  # Assuming you have a function to hash the password
        
        with self.connection.begin():
            query = select(users).where(users.c.username == user.username)
            query_result = self.connection.execute(query)
            found_user_name = query_result.mappings().one_or_none()

            if found_user_name:
                raise UserAlreadyExistsException("User with this username already exists")
            
            query = select(users).where(users.c.email == user.email)
            query_result = self.connection.execute(query)
            found_user_email = query_result.mappings().one_or_none()

            if found_user_email:
                raise EmailAlreadyExistsException("User with this email already exists")
            
            query = insert(users).values(
            username=user.username, email=str(user.email), 
            hashed_password=hashed_password
            ).returning(users.c.id, users.c.username, users.c.email)
            
            query_result = self.connection.execute(query)
            registered_user = query_result.mappings().one()
        
        return registered_user

    def get_user_by_id(self, user_id: int):
        query = select(users.c.id, users.c.username, users.c.email).where(users.c.id == user_id)
        query_result = self.connection.execute(query)
        user = query_result.mappings().one_or_none()
        return user


    def verify_user(self, user: VerifyUser):
        raw_password = user.password.get_secret_value()

        query = (
            select(users.c.id, users.c.email, users.c.hashed_password)
            .where(users.c.email == user.email)
        )

        query_result = self.connection.execute(query)
        found_user = query_result.mappings().one_or_none()

        if not found_user:
            raise UserNotFoundException

        hashed_password = found_user["hashed_password"]
        is_verified = verify_password(raw_password, hashed_password)

        if not is_verified:
            raise IncorrectPasswordException

        return {
            "id": found_user["id"],
            "username": found_user["username"],
            "email": found_user["email"]         
        }

