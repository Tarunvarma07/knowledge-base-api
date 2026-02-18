from fastapi import FastAPI
from app.database.db import engine,Base
from sqlalchemy import text
from app.models.users import User



app=FastAPI()

@app.get('/')
def greet():
    return{"message": "Knowledge Base API running"}

@app.on_event("startup")
def test_db_connection():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    Base.metadata.create_all(bind=engine)
    print("Database connected successfully")


