
from sqlalchemy import MetaData, Table, Column, Integer, String, Text, Identity

metadata = MetaData()

posts = Table(
        "posts",
        metadata,
        Column("id", Integer, Identity(), primary_key=True),
        Column("topic", String(50), nullable=False),
        Column("body", Text, nullable=False)
    )

