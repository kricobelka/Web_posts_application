from pydantic import BaseModel, ConfigDict, field_validator
from pydantic import EmailStr, SecretStr
import re

class User(BaseModel):
    id: int
    username: str
    email: EmailStr
    password: str

class CreateUser(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: str
    email: EmailStr
    password: SecretStr

    @field_validator("password")
    @classmethod
    def validate_password(cls, password: SecretStr):
        raw_password = password.get_secret_value()

        if len(raw_password) < 8:
            raise ValueError("Пароль должен быть не короче 8 символов")
        if not re.search(r"[A-Z]", raw_password):
            raise ValueError("Пароль должен содержать хотя бы одну заглавную букву")
        if not re.search(r"\d", raw_password):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        
        return password

    @field_validator("username")
    @classmethod
    def validate_username(cls, username):
        if not username.strip():
            raise ValueError("Username must not be empty")

        return username.strip()

class UserResponse(BaseModel):
    username: str
    email: EmailStr

class CreateUserResponse(BaseModel):
    message: str
    user: UserResponse

class VerifyUser(BaseModel):
    email: EmailStr
    password: SecretStr

class VerifyUserResponse(BaseModel):
    message: str
    id: int
    username: str
    email: EmailStr
    