from repositories.post_repository import PostRepository
from schemas.post import CreatePost, UpdatePost, PatchPost, PostResponse,PostsResponse, PostDeleteResponse, CreatePostResponse
from fastapi import APIRouter, Depends, HTTPException
from database import get_connection

router = APIRouter()

post_not_exist_message = "Post doesn't exist"

# @app.get("/")
# def read_root():
#     return {"message": "Hello from FastAPI!"}

# def get_current_user():
#     return {"username": "admin", "role": "admin"}

# @app.get("/users/me")
# def get_user_info(current_user: dict = Depends(get_current_user)):
#     return current_user

def get_repository(connection = Depends(get_connection)):
    return PostRepository(connection)

@router.post("/posts", response_model=CreatePostResponse)
def create_post(post: CreatePost,
                repository: PostRepository = Depends(get_repository)):
    created_post = repository.create_post(post)
    return {"message": "Post has been created",
            "post": created_post}

@router.get("/posts", response_model=PostsResponse)
def get_posts(repository: PostRepository = Depends(get_repository)):
    all_posts = repository.get_posts()
    return {"posts": all_posts}

@router.get("/posts/{post_id}",
         responses= {404: {"description": post_not_exist_message}},
         response_model=PostResponse)
def get_post_by_id(post_id: int, repository: PostRepository = Depends(get_repository)):
    post = repository.get_post_by_id(post_id)
    if post is not None:
        return {"post": post}

    raise HTTPException(
        status_code=404,
        detail=post_not_exist_message
    )

@router.put("/posts/{post_id}",
         responses={404: {"description": post_not_exist_message}}, 
         response_model=PostResponse)
def update_post(post_id: int, post_data: UpdatePost, 
                repository: PostRepository = Depends(get_repository)):
    updated_post = repository.update_post(post_id, post_data)
    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
        )

@router.patch("/posts/{post_id}",
           responses = {404: {"description": post_not_exist_message}}, 
           response_model=PostResponse)
def update_post_partially(post_id: int, post_data: PatchPost,
                          repository: PostRepository = Depends(get_repository)):
    updated_post = repository.update_post_partially(post_id, post_data)

    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
    )

@router.delete("/posts/{post_id}",
            responses = {404: {"description": post_not_exist_message}},
            response_model=PostDeleteResponse)
def delete_post(post_id: int, repository: PostRepository = Depends(get_repository)):
    is_deleted = repository.delete_post(post_id)

    # if removed_post is not None:
    #     return {"message": f"Post with {post_id} has been deleted"}

    # second way:
    if is_deleted:
        return {"message": f"Post with {post_id} has been deleted"}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
    )
