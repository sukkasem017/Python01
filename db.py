import secrets
import sqlite3
from contextlib import closing

import config

SCHEMA = """
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    code TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    national_id TEXT UNIQUE NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    program TEXT NOT NULL,
    gpa REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TEXT NOT NULL DEFAULT (datetime('now', '+7 hours'))
)
"""


def query(path, sql, args=()):
    """รันคำสั่ง SQL หนึ่งคำสั่ง บันทึก แล้วคืนผลลัพธ์ทั้งหมด"""
    with closing(sqlite3.connect(path)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            return conn.execute(sql, args).fetchall()


def init(path):
    query(path, SCHEMA)


def add_application(path, data):
    """บันทึกใบสมัคร คืนรหัสใบสมัคร (เกิด IntegrityError ถ้าเลขบัตรซ้ำ)"""
    code = "AP" + secrets.token_hex(4).upper()
    gpa = float(data["gpa"])
    status = "approved" if gpa >= config.MIN_GPA[data["program"]] else "rejected"
    query(
        path,
        "INSERT INTO applications (code, full_name, national_id, email, phone, program, gpa, status)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (code, data["full_name"], data["national_id"], data["email"],
         data["phone"], data["program"], gpa, status),
    )
    return code
