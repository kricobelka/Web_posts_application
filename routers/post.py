
from fastapi import FastAPI
from repositories.post_repository import PostRepository
from schemas.post import CreatePost, Post, UpdatePost, PatchPost
from fastapi import FastAPI, HTTPException

app = FastAPI()

post_repository = PostRepository()
post_not_exist_message = "Post doesn't exist"

@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI!"}


@app.post("/posts")
def create_post(post: CreatePost):
    created_post = post_repository.create_post(post)
    return {"message": f"Post has been created: {created_post['id']}, {created_post['topic']}"}

@app.get("/posts")
def get_posts():
    all_posts = post_repository.get_posts()
    return {"posts": all_posts}

@app.get("/posts/{post_id}",
         responses= {404: {"description": post_not_exist_message}})
def get_post_by_id(post_id: int):
    post = post_repository.get_post_by_id(post_id)
    if post is not None:
        return {f"post with id {post_id}": post}

    raise HTTPException(
        status_code=404,
        detail=post_not_exist_message
    )

@app.put("/posts/{post_id}",
         responses={404: {"description": post_not_exist_message}})
def update_post(post_id: int, post_data: UpdatePost):
    updated_post = post_repository.update_post(post_id, post_data)
    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
        )

@app.patch("/posts/{post_id}",
           responses = {404: {"description": post_not_exist_message}})
def update_post_partially(post_id: int, post_data: PatchPost):
    updated_post = post_repository.update_post_partially(post_id, post_data)

    if updated_post is not None:
        return {"post": updated_post}

    raise HTTPException (
        status_code=404,
        detail=post_not_exist_message
    )


# @app.delete("/posts/{post_id}",
#             responses = {404: {"description": post_not_exist_message}})
# def delete_post(post_id: int):
#     # for post in posts:
#     #     if post.id == post_id:
#     #         posts.remove(post)
#     #         return {"message": "Post has been removed"}
        
#     raise HTTPException (
#                 status_code=404,
#                 detail=post_not_exist_message
#             )