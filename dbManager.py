# Logica de sqlite y weas cosmicas todo en uno con POO
import sqlite3
from pydantic import BaseModel


class User(BaseModel):
    nombre: str


class DbManager:
    def __init__(self):
        self.createDb()

    def get_db(self):

        self.conection: sqlite3.Connection = sqlite3.connect("./db.db")
        conn = self.conection
        conn.row_factory = sqlite3.Row

        try:
            yield conn
        finally:
            conn.close()

    def createDb(self) -> None:
        conection: sqlite3.Connection = sqlite3.connect("./db.db")
        cursor = conection.cursor()
        cursor.execute(
            "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, nombre TEXT)")
        conection.commit()

    def insertValue(self, user: User, connection: sqlite3.Connection):
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO users (nombre) VALUES (?)", (user.nombre,))
        connection.commit()
        print("Agregando user...")
        return "Agregando user..."

    def getAllValues(self, conection: sqlite3.Connection):
        cursor = conection.cursor()
        responseDatabase = cursor.execute(
            "SELECT * FROM users").fetchall()
        return [dict(user) for user in responseDatabase]
