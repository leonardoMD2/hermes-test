from fastapi import Depends, FastAPI
from dbManager import User, DbManager
import sqlite3

db = DbManager()

app = FastAPI()


@app.get("/")
def root():
    return "Andando en local cambiecito jej"


@app.get("/users")
def getAllUsers(Connection: sqlite3.Connection = Depends(db.get_db)):
    return db.getAllValues(Connection)


@app.post("/user")
def inserUser(user: User, Connection: sqlite3.Connection = Depends(db.get_db)):
    return db.insertValue(user, Connection)
