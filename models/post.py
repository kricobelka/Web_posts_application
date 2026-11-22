
from sqlalchemy import MetaData, Table, Column, Integer, String, Text, Identity

metadata = MetaData()

posts = Table(
        "posts",
        metadata,
        Column("id", Integer, Identity(), primary_key=True),
        Column("topic", String(50), nullable=False),
        Column("body", Text, nullable=False)
    )

users = Table(
    "users",
    metadata,
    Column("id", Integer, Identity(), primary_key=True),
    Column("username", String(100), nullable=False, unique=True),
    Column("email", String(255), nullable=False, unique=True),
    Column("hashed_password", Text, nullable=False)
)