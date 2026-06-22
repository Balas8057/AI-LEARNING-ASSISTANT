import sqlite3
import os

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

DATA_DIR = os.path.join(
    PROJECT_ROOT,
    "data"
)

os.makedirs(DATA_DIR, exist_ok=True)

DB_NAME = os.path.join(
    DATA_DIR,
    "chat.db"
)

def init_db():

    conn = sqlite3.connect(DB_NAME)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS chats(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        role TEXT,
        message TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_message(role, message):

    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        "INSERT INTO chats(role,message) VALUES (?,?)",
        (role, message)
    )

    conn.commit()
    conn.close()


def load_messages():

    conn = sqlite3.connect(DB_NAME)

    rows = conn.execute(
        "SELECT role,message FROM chats"
    ).fetchall()

    conn.close()

    return rows