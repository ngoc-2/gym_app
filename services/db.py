import sqlite3
from pathlib import Path
from typing import Any, List, Dict

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "gym_system.db"


def get_connection(path: Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.row_factory = sqlite3.Row
    return conn


def fetch_all(query: str, params: tuple = ()) -> List[Dict[str, Any]]:
    with get_connection() as conn:
        cur = conn.execute(query, params)
        rows = cur.fetchall()
        return [dict(r) for r in rows]


def execute(query: str, params: tuple = ()):  # returns lastrowid
    with get_connection() as conn:
        cur = conn.execute(query, params)
        conn.commit()
        return cur.lastrowid


def init_db(path: Path = DB_PATH):
    """Create basic tables if they don't exist."""
    schema = [
        """
        CREATE TABLE IF NOT EXISTS Members (
            MemberID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT,
            DateOfBirth TEXT,
            Phone TEXT,
            Email TEXT,
            MembershipType TEXT,
            StartDate TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS Trainers (
            TrainerID INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT,
            Specialty TEXT,
            Phone TEXT,
            Email TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS Classes (
            ClassID INTEGER PRIMARY KEY AUTOINCREMENT,
            ClassName TEXT,
            TrainerID INTEGER,
            Schedule TEXT,
            Room TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS Payments (
            PaymentID INTEGER PRIMARY KEY AUTOINCREMENT,
            MemberID INTEGER,
            Amount REAL,
            PaymentDate TEXT,
            Method TEXT
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS Equipment (
            EquipmentID INTEGER PRIMARY KEY AUTOINCREMENT,
            EquipmentName TEXT,
            Condition TEXT,
            LastMaintenanceDate TEXT
        )
        """,
    ]
    conn = sqlite3.connect(str(path))
    try:
        cur = conn.cursor()
        for s in schema:
            cur.executescript(s)
        conn.commit()
    finally:
        conn.close()
