from repositories.user_repository import UserRepository
from schemas.user import CreateUser, CreateUserResponse
from fastapi import Depends, APIRouter
from database import get_connection


router = APIRouter(
    prefix="/users",
    tags=["users"]
)


def get_repository(connection = Depends(get_connection)):
    return UserRepository(connection)

@router.post("/register", response_model=CreateUserResponse)
def register_user(user: CreateUser, 
                repository: UserRepository = Depends(get_repository)):
    created_user = repository.create_user(user)