

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8b05915409854ae3ae1e1c6f4b7668e5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NjE1ODYsInAiOnsicm9hIjp7Im5zIjpbImMyNzE3N2U2LTQ4OTUtNDg4Yi1iMzVkLWI2NTQ3ZWU4NTZiYyJdfSwicnciOnsibnMiOlsiYzI3MTc3ZTYtNDg5NS00ODhiLWIzNWQtYjY1NDdlZTg1NmJjIl19fSwicmlkIjoiYjgzNzY1ZGItMmRlZi00N2YzLWJiYWQtZTE4MTlhNGI2ZTgyIn0.d6AOkwSiNEIYhzJ8HlPxeKek9JBwoVJLUqlbo_FrqJmLN6lGUqTPnTMOeb11AtXMS4fpFQ1ZlOxyfkXQjxajBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

