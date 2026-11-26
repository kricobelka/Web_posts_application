
from database import engine

from models.post import metadata as post_metadata
from models.user import metadata as user_metadata

post_metadata.create_all(engine)
user_metadata.create_all(engine)

print("Tables created successfully!")