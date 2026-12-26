import sqlite3
from datetime import datetime

DB = "blood_pressure.db"

def connect():
    return sqlite3.connect(DB)

def create_tables():
    with connect() as con:
        con.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                systolic INTEGER,
                diastolic INTEGER,
                pulse INTEGER,
                date TEXT,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)

def add_user(name):
    with connect() as con:
        con.execute(
            "INSERT INTO users (name) VALUES (?)",
            (name,)
        )

def get_users():
    with connect() as con:
        return con.execute(
            "SELECT id, name FROM users ORDER BY name"
        ).fetchall()

def save_reading(user_id, systolic, diastolic, pulse):
    with connect() as con:
        con.execute("""
            INSERT INTO readings
            (user_id, systolic, diastolic, pulse, date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            user_id,
            systolic,
            diastolic,
            pulse,
            datetime.now().strftime("%Y-%m-%d %H:%M")
        ))

def get_readings(user_id):
    with connect() as con:
        return con.execute("""
            SELECT date, systolic, diastolic, pulse
            FROM readings
            WHERE user_id = ?
            ORDER BY id DESC
        """, (user_id,)).fetchall()

def delete_user(user_id):
    with connect() as con:
        con.execute(
            "DELETE FROM readings WHERE user_id = ?",
            (user_id,)
        )
        con.execute(
            "DELETE FROM users WHERE id = ?",
            (user_id,)
        )