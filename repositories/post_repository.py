
from database import engine
from schemas.post import CreatePost, UpdatePost, PatchPost
from models.post import posts
from sqlalchemy import insert, select, update, delete


class PostRepository:
    def __init__(self):
        self.engine = engine

    def create_post(self, post: CreatePost):
        query = insert(posts).values (
            topic=post.topic, 
            body=post.body).returning(posts)
        
        with self.engine.begin() as connection:
            query_result = connection.execute(query)
            created_post = query_result.mappings().one()

        return created_post


    def get_posts(self):
        with self.engine.connect() as connection:
            query = select(posts)
            query_result = connection.execute(query)
            all_posts = query_result.mappings().all()

        return all_posts


    def get_post_by_id(self, post_id: int):
        query = select(posts).where(posts.c.id == post_id)
        
        with self.engine.connect() as connection:
            query_result = connection.execute(query)
            post = query_result.mappings().one_or_none()
        
        return post

    def update_post(self, post_id: int, post: UpdatePost):
        query = update(posts).where(posts.c.id == post_id).values(
            topic = post.topic, 
            body = post.body).returning(posts)
        
        with self.engine.begin() as connection:
            query_result = connection.execute(query)
            updated_post = query_result.mappings().one_or_none()

        return updated_post


    def update_post_partially(self, post_id: int, post: PatchPost):

        updated_data = post.model_dump(exclude_unset=True)
        if not updated_data:
            return None

        query = update(posts).where(posts.c.id == post_id).values(
            **updated_data).returning(posts)

        with self.engine.begin() as connection:
            query_result = connection.execute(query)
            updated_post = query_result.mappings().one_or_none()

        return updated_post

    # def delete_post(self, post_id: int):
    #     query = delete(posts).where(posts.c.id == post_id).returning(posts)
    #     with self.engine.begin() as connection:
    #         query_result = connection.execute(query)
    #         removed_post = query_result.mappings().one_or_none()

    #     return removed_post

    # second way:
    def delete_post(self, post_id: int) -> bool:
            query = delete(posts).where(posts.c.id == post_id)
            with self.engine.begin() as connection:
                query_result = connection.execute(query)
                return query_result.rowcount > 0
