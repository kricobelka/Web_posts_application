from sqlalchemy.exc import IntegrityError

from repositories.user_repository import UserRepository
from schemas.user import CreateUser, CreateUserResponse, VerifyUser, VerifyUserResponse
from fastapi import Depends, APIRouter, HTTPException
from database import get_connection
from exceptions.user_exceptions import UserAlreadyExistsException, EmailAlreadyExistsException
from exceptions.user_exceptions import UserNotFoundException, IncorrectPasswordException

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

def get_repository(connection = Depends(get_connection)):
    return UserRepository(connection)

@router.post("/register", response_model=CreateUserResponse,
             responses={409:{"description": "User with this email already exists"}})
def register_user(user: CreateUser, 
                repository: UserRepository = Depends(get_repository)):

    try:
        created_user = repository.register_user(user)
    except UserAlreadyExistsException:
         raise HTTPException(status_code=409, detail="User with this username already exists")
    
    except EmailAlreadyExistsException:
        raise HTTPException(status_code=409, detail="User with this email already exists")
    
    except IntegrityError:
        raise HTTPException(status_code=409, detail="User with this email or username already exists")
    
    return {
        "message": "User registered successfully", 
        "user": created_user
        }

@router.post("/login", response_model=VerifyUserResponse,
             responses={401: {"description": "Invalid email or password"}})
def login_user(user: VerifyUser,
               repository: UserRepository = Depends(get_repository)):
    
    try:
        logged_in_user = repository.verify_user(user)

    except (UserNotFoundException, IncorrectPasswordException):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    return {
        "message": "User has logged in successfully",
        "id": logged_in_user["id"],
        "username": logged_in_user["username"],
        "email": logged_in_user["email"]
    }
