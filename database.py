
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

load_dotenv()


database_url = URL.create(
    drivername="postgresql+psycopg",
    database=os.getenv("DB_NAME"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

engine = create_engine(database_url)


def get_connection():
    with engine.connect() as connection:
        yield connection