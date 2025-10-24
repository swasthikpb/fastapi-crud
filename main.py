from fastapi import FastAPI
from database import get_database_connection
# from typing import List
from pydantic import BaseModel

app = FastAPI()

app.get('/')

class User (BaseModel):
    name: str
    email :str
    message:str

@app.post("/users")
async def create_user(user:User):
    Connection = get_database_connection()
    cursor = Connection.cursor()
    query = " INSERT INTO User (name,email,message) VALUES (%s, %s, %s)"
    values = (user.name, user.email, user.message)
    cursor.execute(query, values)
    Connection.commit()
    Connection.close()
    return {"mesage":"inserted into database"}


@app.get("/users")
async def read_users():
    Connection = get_database_connection()
    cursor = Connection.cursor()
    query = "SELECT * FROM USERS"
    cursor.execute(query)
    users = cursor.fetchall()
    Connection.close()
    return users

