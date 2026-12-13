import sqlite3
from pathlib import Path
import json

DB_PATH = Path(__file__).with_name("generations.sqlite3")

def create_table():
    connection = sqlite3.connect(DB_PATH)
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS generations (
                id INTEGER PRIMARY KEY,
                prompt TEXT NOT NULL,
                ui_page TEXT NOT NULL
            )
        """)
        connection.commit()
    finally:
        connection.close()

def save_generation(prompt: str, ui_page: dict[str, object]):
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.execute(
            "INSERT INTO generations (prompt, ui_page) VALUES (?, ?)",
            (prompt, json.dumps(ui_page)),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        connection.close()

def get_generation(id: int):
    connection = sqlite3.connect(DB_PATH)
    try:
        cursor = connection.execute(
            "SELECT * FROM generations WHERE id = ?",
            (id,),
        )
        return cursor.fetchone()
    finally:
        connection.close()

if __name__ == "__main__":
    create_table()