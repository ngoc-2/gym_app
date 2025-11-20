from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from pathlib import Path
from config import SECRET_KEY

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "gym_system.db"

app = Flask(__name__)
app.secret_key = SECRET_KEY  # from config.py


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------
# Login (demo)
# -------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # demo credentials
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "1234":
            session["user"] = "admin"
            return redirect(url_for("dashboard"))
        return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


def login_required(fn):
    from functools import wraps
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user" not in session:
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper


# -------------------------
# Dashboard
# -------------------------
@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) AS total FROM Members")
    total_members = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM Classes")
    total_classes = cur.fetchone()["total"]
    cur.execute("SELECT COUNT(*) AS total FROM Trainers")
    total_trainers = cur.fetchone()["total"]
    return render_template("dashboard.html",
                           total_members=total_members,
                           total_classes=total_classes,
                           total_trainers=total_trainers)


# -------------------------
# Members CRUD
# -------------------------
@app.route("/members")
@login_required
def members():
    conn = get_db()
    rows = conn.execute("SELECT * FROM Members").fetchall()
    return render_template("members.html", rows=rows)


@app.route("/add_member", methods=["GET", "POST"])
@login_required
def add_member():
    if request.method == "POST":
        data = (
            request.form.get("name"),
            request.form.get("dob"),
            request.form.get("phone"),
            request.form.get("email"),
            request.form.get("membership"),
            request.form.get("start")
        )
        conn = get_db()
        conn.execute(
            "INSERT INTO Members (Name, DateOfBirth, Phone, Email, MembershipType, StartDate) VALUES (?, ?, ?, ?, ?, ?)",
            data
        )
        conn.commit()
        return redirect(url_for("members"))
    return render_template("add_member.html")


@app.route("/edit_member/<int:id>", methods=["GET", "POST"])
@login_required
def edit_member(id):
    conn = get_db()
    if request.method == "POST":
        conn.execute("""
            UPDATE Members SET Name=?, DateOfBirth=?, Phone=?, Email=?, MembershipType=?, StartDate=?
            WHERE MemberID=?
        """, (
            request.form.get("name"),
            request.form.get("dob"),
            request.form.get("phone"),
            request.form.get("email"),
            request.form.get("membership"),
            request.form.get("start"),
            id
        ))
        conn.commit()
        return redirect(url_for("members"))

    member = conn.execute("SELECT * FROM Members WHERE MemberID=?", (id,)).fetchone()
    return render_template("edit_member.html", member=member)


@app.route("/delete_member/<int:id>")
@login_required
def delete_member(id):
    conn = get_db()
    conn.execute("DELETE FROM Members WHERE MemberID=?", (id,))
    conn.commit()
    return redirect(url_for("members"))


# -------------------------
# Simple views for Trainers, Classes, Payments, Equipment
# (read-only quick views + links for CRUD extension)
# -------------------------
@app.route("/trainers")
@login_required
def trainers():
    conn = get_db()
    rows = conn.execute("SELECT * FROM Trainers").fetchall()
    return render_template("trainers.html", rows=rows)


@app.route("/classes")
@login_required
def classes():
    conn = get_db()
    rows = conn.execute("SELECT c.*, t.Name AS TrainerName FROM Classes c LEFT JOIN Trainers t ON c.TrainerID=t.TrainerID").fetchall()
    return render_template("classes.html", rows=rows)


@app.route("/payments")
@login_required
def payments():
    conn = get_db()
    rows = conn.execute("SELECT p.*, m.Name AS MemberName FROM Payments p LEFT JOIN Members m ON p.MemberID=m.MemberID").fetchall()
    return render_template("payments.html", rows=rows)


@app.route("/equipment")
@login_required
def equipment():
    conn = get_db()
    rows = conn.execute("SELECT * FROM Equipment").fetchall()
    return render_template("equipment.html", rows=rows)


# -------------------------
# Chart endpoint
# -------------------------
@app.route("/charts")
@login_required
def charts():
    conn = get_db()
    data = conn.execute("SELECT MembershipType, COUNT(*) AS total FROM Members GROUP BY MembershipType").fetchall()
    labels = [r["MembershipType"] or "Unknown" for r in data]
    counts = [r["total"] for r in data]
    return render_template("charts.html", labels=labels, counts=counts)


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == "__main__":
    app.run(debug=True)

