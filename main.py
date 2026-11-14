
from fastapi import FastAPI
from schemas.post import Post, CreatePost
import uvicorn
from routers.post import app

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)


# @app.patch("/posts/{post_id}",
#            responses = {404: {"description": post_not_exist_message}})
# def update_topic_post(post_id: int, post_data: PatchPost):
#     for post in posts:
#         if post.id == post_id:
#             updated_data = post_data.model_dump(exclude_unset=True)

#             if not updated_data:
#                 raise HTTPException(
#                     status_code=400,
#                     detail="No fields for update"
#                 )
            
#             # same:
#             # if "topic" not in updated_data and "body" not in updated_data:
#             #     raise HTTPException(
#             #         status_code=400,
#             #         detail="No fields for update"
#             #     )
            
#             # first way:
#             # if "topic" in updated_data:
#             #     post.topic = updated_data["topic"]

#             # if "body" in updated_data:
#             #     post.body = updated_data["body"]

#             # 2nd way:
#             for key, value in updated_data.items():
#                 setattr(post, key, value)
                
#             return {"message": "Post has been updated",
#                     "updated_post": {
#                         "id": post.id,
#                         "topic": post.topic,
#                         "body": post.body
#                     }
#             }

#     raise HTTPException (
#             status_code=404,
#             detail=post_not_exist_message
#         )

# @app.delete("/posts/{post_id}",
#             responses = {404: {"description": post_not_exist_message}})
# def delete_post(post_id: int):
#     for post in posts:
#         if post.id == post_id:
#             posts.remove(post)
#             return {"message": "Post has been removed"}
        
#     raise HTTPException (
#                 status_code=404,
#                 detail=post_not_exist_message
#             )