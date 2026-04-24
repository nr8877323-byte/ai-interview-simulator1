import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).with_name("interview_simulator.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            file_name TEXT NOT NULL,
            extracted_text TEXT NOT NULL,
            skills TEXT NOT NULL,
            projects TEXT NOT NULL,
            suggested_role TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS interview_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            interview_type TEXT NOT NULL,
            total_score INTEGER NOT NULL,
            average_score REAL NOT NULL,
            strongest_area TEXT NOT NULL,
            weakest_area TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def create_user(name, email, password):
    conn = get_connection()
    conn.execute(
        "INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
        (name, email, password),
    )
    conn.commit()
    conn.close()


def get_user_by_email(email):
    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()
    return user


def save_resume(user_id, file_name, extracted_text, skills, projects, suggested_role):
    conn = get_connection()
    conn.execute("""
        INSERT INTO resumes (user_id, file_name, extracted_text, skills, projects, suggested_role, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        file_name,
        extracted_text,
        ", ".join(skills),
        " | ".join(projects),
        suggested_role,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))
    conn.commit()
    conn.close()


def get_latest_resume(user_id):
    conn = get_connection()
    row = conn.execute("""
        SELECT * FROM resumes WHERE user_id = ? ORDER BY id DESC LIMIT 1
    """, (user_id,)).fetchone()
    conn.close()
    return row


def save_interview_record(user_id, interview_type, total_score, average_score, strongest_area, weakest_area):
    conn = get_connection()
    conn.execute("""
        INSERT INTO interview_history
        (user_id, interview_type, total_score, average_score, strongest_area, weakest_area, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        interview_type,
        total_score,
        average_score,
        strongest_area,
        weakest_area,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    ))
    conn.commit()
    conn.close()


def get_history_by_user(user_id):
    conn = get_connection()
    rows = conn.execute("""
        SELECT * FROM interview_history WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,)).fetchall()
    conn.close()
    return rows
def get_total_users():
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    conn.close()
    return count


def get_total_resumes():
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM resumes").fetchone()[0]
    conn.close()
    return count


def get_total_interviews():
    conn = get_connection()
    count = conn.execute("SELECT COUNT(*) FROM interview_history").fetchone()[0]
    conn.close()
    return count


def get_average_score():
    conn = get_connection()
    row = conn.execute("SELECT AVG(average_score) FROM interview_history").fetchone()[0]
    conn.close()
    return round(row, 2) if row else 0


def get_recent_interviews(limit=10):
    conn = get_connection()
    rows = conn.execute("""
        SELECT u.name, i.interview_type, i.total_score, i.average_score, i.strongest_area, i.weakest_area, i.created_at
        FROM interview_history i
        JOIN users u ON i.user_id = u.id
        ORDER BY i.id DESC
        LIMIT ?
    """, (limit,)).fetchall()
    conn.close()
    return rows
