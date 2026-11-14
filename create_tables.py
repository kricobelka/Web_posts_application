
from database import engine

from models.post import metadata

metadata.create_all(engine)

print("Tables created successfully!")