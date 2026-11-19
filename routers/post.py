from repositories.post_repository import PostRepository
from schemas.post import CreatePost, UpdatePost, PatchPost, PostResponse,PostsResponse, PostDeleteResponse, CreatePostResponse
from fastapi import FastAPI, HTTPException

app = FastAPI()

post_repository = PostRepository()
post_not_exist_message = "Post doesn't exist"

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}

@app.post("/posts", response_model=CreatePostResponse)
def create_post(post: CreatePost):
    created_post = post_repository.create_post(post)
    return {"message": "Post has been created",
            "post": created_post}

@app.get("/posts", response_model=PostsResponse)
def get_posts():
    all_posts = post_repository.get_posts()
    return {"posts": all_posts}

@app.get("/posts/{post_id}",
         responses= {404: {"description": post_not_exist_message}},
         response_model=PostResponse)
def get_post_by_id(post_id: int):
    post = post_repository.get_post_by_id(post_id)
    if post is not None:
        return {"post": post}

    raise HTTPException(
        status_code=404,
        detail=post_not_exist_message
    )

@app.put("/posts/{post_id}",
         responses={404: {"description": post_not_exist_message}}, 
         response_model=PostResponse)
def update_post(post_id: int, post_data: UpdatePost):
    updated_post = post_repository.update_post(post_id, post_data)
    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
        )

@app.patch("/posts/{post_id}",
           responses = {404: {"description": post_not_exist_message}}, 
           response_model=PostResponse)
def update_post_partially(post_id: int, post_data: PatchPost):
    updated_post = post_repository.update_post_partially(post_id, post_data)

    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
    )

@app.delete("/posts/{post_id}",
            responses = {404: {"description": post_not_exist_message}},
            response_model=PostDeleteResponse)
def delete_post(post_id: int):
    is_deleted = post_repository.delete_post(post_id)

    # if removed_post is not None:
    #     return {"message": f"Post with {post_id} has been deleted"}

    # second way:
    if is_deleted:
        return {"message": f"Post with {post_id} has been deleted"}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
    )
