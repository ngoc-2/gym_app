"""Small utility to initialize and seed the SQLite database for local development."""
from services.db import init_db, execute, get_connection
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "gym_system.db"


def seed():
    init_db(DB_PATH)
    # seed a couple of rows
    with get_connection(DB_PATH) as conn:
        cur = conn.cursor()
        cur.execute("INSERT INTO Trainers (Name, Specialty, Phone, Email) VALUES (?, ?, ?, ?)",
                    ("Alice Smith", "Yoga", "555-0101", "alice@example.com"))
        trainer_id = cur.lastrowid
        cur.execute("INSERT INTO Members (Name, DateOfBirth, Phone, Email, MembershipType, StartDate) VALUES (?, ?, ?, ?, ?, ?)",
                    ("John Doe", "1990-01-01", "555-0202", "john@example.com", "Standard", "2025-01-01"))
        member_id = cur.lastrowid
        cur.execute("INSERT INTO Classes (ClassName, TrainerID, Schedule, Room) VALUES (?, ?, ?, ?)",
                    ("Morning Yoga", trainer_id, "Mon 9:00", "Room A"))
        cur.execute("INSERT INTO Payments (MemberID, Amount, PaymentDate, Method) VALUES (?, ?, ?, ?)",
                    (member_id, 49.99, "2025-11-20", "Card"))
        cur.execute("INSERT INTO Equipment (EquipmentName, Condition, LastMaintenanceDate) VALUES (?, ?, ?)",
                    ("Treadmill", "Good", "2025-06-01"))
        conn.commit()


if __name__ == '__main__':
    seed()
    print(f"Database initialized and seeded at {DB_PATH}")
