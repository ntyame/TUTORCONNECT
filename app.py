import os
import sqlite3
from datetime import date, datetime

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename
from werkzeug.security import check_password_hash, generate_password_hash
from urllib.parse import quote

try:
    import mysql.connector
except ImportError:
    mysql = None


app = Flask(__name__, template_folder="template", static_folder="statistic")
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "tutorconnect-dev-key")
app.config["UPLOAD_FOLDER"] = os.path.join(os.path.dirname(__file__), "uploads")

DEMO_TUTORS = [
    {"id": 1, "name": "Amara Ndlovu", "subject": "Mathematics", "level": "University", "location": "Yaounde", "availability": "Weekday evenings", "rating": 4.9, "reviews": 28, "rate": 18, "phone": "237690123456", "bio": "Patient, exam-focused mathematics tutor with 6 years of experience."},
    {"id": 2, "name": "Daniel Moyo", "subject": "Physics", "level": "A Level", "location": "Douala", "availability": "Weekends", "rating": 4.8, "reviews": 21, "rate": 20, "phone": "237691234567", "bio": "I turn difficult concepts into practical, memorable lessons."},
    {"id": 3, "name": "Rudo Chikore", "subject": "English", "level": "O Level", "location": "Bamenda", "availability": "Afternoons", "rating": 5.0, "reviews": 17, "rate": 15, "phone": "237692345678", "bio": "Build confidence in writing, comprehension and spoken English."},
    {"id": 4, "name": "Tafadzwa Ncube", "subject": "Chemistry", "level": "University", "location": "Buea", "availability": "Flexible", "rating": 4.7, "reviews": 14, "rate": 22, "phone": "237693456789", "bio": "Chemistry made clear through structured practice and feedback."},
]

DEMO_USERS = {}
LOCAL_DATABASE = os.getenv("LOCAL_DATABASE", os.path.join(os.path.dirname(__file__), "tutorconnect.db"))
CAMEROON_SUBJECTS = ["Mathematics", "French", "English", "Physics", "Chemistry", "Biology", "Computer Science", "Economics", "Geography", "History", "Literature", "Accounting", "Civic Education", "Religious Studies", "Agricultural Science", "Technical Drawing"]
CAMEROON_EXAMS = [
    {"name": "GCE Ordinary Level", "body": "Cameroon GCE Board", "date": "June 2026", "level": "Secondary"},
    {"name": "GCE Advanced Level", "body": "Cameroon GCE Board", "date": "June 2026", "level": "Secondary"},
    {"name": "Probatoire", "body": "Ministry of Secondary Education", "date": "June 2026", "level": "Secondary"},
    {"name": "Baccalaureat", "body": "Office du Baccalaureat", "date": "June 2026", "level": "Secondary"},
    {"name": "BEPC", "body": "Ministry of Secondary Education", "date": "June 2026", "level": "Secondary"},
    {"name": "BTS / HND", "body": "Ministry of Higher Education", "date": "May 2026", "level": "Higher education"},
]


def db_connection():
    if mysql is None or not os.getenv("MYSQL_HOST"):
        return None
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "tutorconnect"),
    )


def database_is_configured():
    return mysql is not None and bool(os.getenv("MYSQL_HOST"))


def local_db_connection():
    connection = sqlite3.connect(LOCAL_DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_local_database():
    connection = local_db_connection()
    connection.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL,
            verified INTEGER NOT NULL DEFAULT 1,
            banned INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS tutors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT,
            subject TEXT NOT NULL,
            level TEXT NOT NULL,
            location TEXT NOT NULL,
            availability TEXT NOT NULL,
            bio TEXT,
            rating REAL DEFAULT 0.0,
            reviews INTEGER DEFAULT 0,
            rate REAL DEFAULT 0.0,
            verified INTEGER NOT NULL DEFAULT 1,
            user_id INTEGER,
            radius_km REAL DEFAULT 5,
            languages TEXT DEFAULT 'English',
            id_photo TEXT,
            phone_verified INTEGER NOT NULL DEFAULT 0,
            lessons_completed INTEGER NOT NULL DEFAULT 0,
            response_minutes INTEGER DEFAULT 60,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS availability (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tutor_id INTEGER NOT NULL,
            slot_date TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tutor_id INTEGER NOT NULL,
            student_email TEXT NOT NULL,
            student_name TEXT NOT NULL,
            booking_date TEXT NOT NULL,
            start_time TEXT,
            note TEXT,
            status TEXT NOT NULL DEFAULT 'pending',
            cancellation_reason TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_id INTEGER NOT NULL UNIQUE,
            tutor_id INTEGER NOT NULL,
            student_email TEXT NOT NULL,
            rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
            comment TEXT,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender_email TEXT NOT NULL,
            recipient_email TEXT NOT NULL,
            body TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE TABLE IF NOT EXISTS disputes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_id INTEGER NOT NULL,
            reporter_email TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)
    user_definition = connection.execute("SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'users'").fetchone()
    if user_definition and "CHECK (role IN ('student', 'lecturer'))" in user_definition[0]:
        connection.execute("ALTER TABLE users RENAME TO users_legacy")
        connection.execute("""CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL, role TEXT NOT NULL, verified INTEGER NOT NULL DEFAULT 1,
            banned INTEGER NOT NULL DEFAULT 0, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )""")
        connection.execute("INSERT INTO users (id, name, email, password_hash, role, verified, created_at) SELECT id, name, email, password_hash, role, verified, created_at FROM users_legacy")
        connection.execute("DROP TABLE users_legacy")
    columns = {row[1] for row in connection.execute("PRAGMA table_info(users)")}
    for column, definition in (("banned", "INTEGER NOT NULL DEFAULT 0"),):
        if column not in columns:
            connection.execute(f"ALTER TABLE users ADD COLUMN {column} {definition}")
    tutor_columns = {row[1] for row in connection.execute("PRAGMA table_info(tutors)")}
    for column, definition in (("user_id", "INTEGER"), ("radius_km", "REAL DEFAULT 5"), ("languages", "TEXT DEFAULT 'English'"), ("id_photo", "TEXT"), ("phone_verified", "INTEGER NOT NULL DEFAULT 0"), ("lessons_completed", "INTEGER NOT NULL DEFAULT 0"), ("response_minutes", "INTEGER DEFAULT 60")):
        if column not in tutor_columns:
            connection.execute(f"ALTER TABLE tutors ADD COLUMN {column} {definition}")
    admin_email = os.getenv("ADMIN_EMAIL", "admin@tutorconnect.local")
    admin_password = os.getenv("ADMIN_PASSWORD", "admin12345")
    connection.execute("INSERT OR IGNORE INTO users (name, email, password_hash, role) VALUES (?, ?, ?, 'admin')", ("TutorConnect Admin", admin_email, generate_password_hash(admin_password)))
    for tutor in DEMO_TUTORS:
        connection.execute("INSERT OR IGNORE INTO tutors (name, email, phone, subject, level, location, availability, bio, rating, reviews, rate, verified, languages, phone_verified, lessons_completed, response_minutes) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, 'English', 1, 0, 30)", (tutor["name"], f"{tutor['name'].lower().replace(' ', '.')}@demo.local", tutor["phone"], tutor["subject"], tutor["level"], tutor["location"], tutor["availability"], tutor["bio"], tutor["rating"], tutor["reviews"], tutor["rate"]))
    connection.commit()
    return connection


def user_by_email(email):
    if database_is_configured():
        connection = db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT name, email, password_hash, role FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        cursor.close()
        connection.close()
        return user
    connection = initialize_local_database()
    user = connection.execute("SELECT name, email, password_hash, role FROM users WHERE email = ?", (email,)).fetchone()
    connection.close()
    return dict(user) if user else None


def create_user(name, email, password, role):
    password_hash = generate_password_hash(password)
    if database_is_configured():
        connection = db_connection()
        try:
            cursor = connection.cursor()
            cursor.execute("INSERT INTO users (name, email, password_hash, role) VALUES (%s, %s, %s, %s)", (name, email, password_hash, role))
            connection.commit()
        finally:
            cursor.close()
            connection.close()
        return
    connection = initialize_local_database()
    try:
        connection.execute("INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)", (name, email, password_hash, role))
        connection.commit()
    finally:
        connection.close()


def current_user():
    return session.get("user")


def require_role(*roles):
    user = current_user()
    return user if user and user.get("role") in roles else None


def save_upload(field_name):
    uploaded = request.files.get(field_name)
    if not uploaded or not uploaded.filename:
        return None
    filename = secure_filename(uploaded.filename)
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    uploaded.save(path)
    return filename


def update_tutor_metrics(connection, tutor_id):
    row = connection.execute("SELECT AVG(rating) AS rating, COUNT(*) AS reviews FROM reviews WHERE tutor_id = ?", (tutor_id,)).fetchone()
    connection.execute("UPDATE tutors SET rating = COALESCE(?, 0), reviews = ? WHERE id = ?", (row["rating"], row["reviews"], tutor_id))


def initialize_database():
    if mysql is None:
        raise RuntimeError("Install mysql-connector-python first")

    schema_path = os.path.join(os.path.dirname(__file__), "schema.sql")
    with open(schema_path, encoding="utf-8") as schema_file:
        statements = [statement.strip() for statement in schema_file.read().split(";") if statement.strip()]

    server_connection = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        user=os.getenv("MYSQL_USER", "root"),
        password=os.getenv("MYSQL_PASSWORD", ""),
    )
    cursor = server_connection.cursor()
    cursor.execute(statements[0])
    server_connection.commit()
    cursor.close()
    server_connection.close()

    connection = db_connection()
    if connection is None:
        raise RuntimeError("Set MYSQL_HOST before initializing the database")
    cursor = connection.cursor()
    for statement in statements[2:]:
        cursor.execute(statement)
    connection.commit()
    cursor.close()
    connection.close()


@app.cli.command("init-db")
def init_db_command():
    """Create the TutorConnect database tables and demo tutors."""
    initialize_database()
    print("TutorConnect database initialized.")


def find_tutor(tutor_id):
    tutor = next((item for item in DEMO_TUTORS if item["id"] == tutor_id), None)
    connection = db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tutors WHERE id = %s AND verified = 1", (tutor_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
    else:
        connection = initialize_local_database()
        result = connection.execute("SELECT * FROM tutors WHERE id = ? AND verified = 1", (tutor_id,)).fetchone()
        connection.close()
        result = dict(result) if result else None
    return result or tutor


def tutor_slots(tutor_id):
    connection = initialize_local_database()
    slots = [dict(row) for row in connection.execute("SELECT * FROM availability WHERE tutor_id = ? AND available = 1 AND slot_date >= ? ORDER BY slot_date, start_time", (tutor_id, date.today().isoformat())).fetchall()]
    connection.close()
    return slots


def all_tutors():
    connection = db_connection()
    if connection:
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM tutors WHERE verified = 1 ORDER BY rating DESC, reviews DESC")
        results = cursor.fetchall()
        cursor.close()
        connection.close()
    else:
        connection = initialize_local_database()
        results = [dict(tutor) for tutor in connection.execute("SELECT * FROM tutors WHERE verified = 1 ORDER BY rating DESC, reviews DESC").fetchall()]
        connection.close()
    return results or DEMO_TUTORS


def whatsapp_url(tutor, booking_date=None):
    message = f"Hello {tutor['name']}, I would like to book a {tutor['subject']} session"
    if booking_date:
        message += f" for {booking_date}."
    else:
        message += "."
    return f"https://wa.me/{tutor.get('phone', '')}?text={quote(message)}"


@app.route("/")
def index():
    if "user" not in session:
        return redirect(url_for("welcome"))
    return render_template("index.html", tutors=all_tutors()[:3], subjects=CAMEROON_SUBJECTS, exams=CAMEROON_EXAMS)


@app.route("/welcome")
def welcome():
    return render_template("welcome.html")


@app.route("/tutors")
def tutors():
    filters = {key: request.args.get(key, "").strip() for key in ("subject", "level", "location", "max_price", "min_rating")}
    results = [tutor for tutor in all_tutors() if all((not value or value.lower() in str(tutor.get(key, "")).lower()) for key, value in filters.items() if key in ("subject", "level", "location"))]
    if filters["max_price"]:
        results = [tutor for tutor in results if float(tutor.get("rate", 0) or 0) <= float(filters["max_price"])]
    if filters["min_rating"]:
        results = [tutor for tutor in results if float(tutor.get("rating", 0) or 0) >= float(filters["min_rating"])]
    return render_template("tutors.html", tutors=results, filters=filters)


@app.route("/resources")
def resources():
    return render_template("resources.html", subjects=CAMEROON_SUBJECTS, exams=CAMEROON_EXAMS)


@app.route("/register/student", methods=["GET", "POST"])
def register_student():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        try:
            create_user(request.form.get("name", "").strip(), email, request.form.get("password", ""), "student")
            flash("Student account created. You can now log in.", "success")
            return redirect(url_for("login"))
        except Exception:
            flash("That email is already registered.", "error")
    return render_template("register_student.html")


@app.route("/register/lecturer", methods=["GET", "POST"])
def register_lecturer():
    if request.method == "POST":
        fields = ("name", "email", "phone", "subject", "level", "location", "availability")
        values = tuple(request.form.get(field, "").strip() for field in fields)
        id_photo = save_upload("id_photo")
        connection = db_connection()
        if connection:
            try:
                create_user(values[0], values[1].lower(), request.form.get("password", ""), "lecturer")
                cursor = connection.cursor()
                cursor.execute("INSERT INTO tutors (name, email, phone, subject, level, location, availability, verified) VALUES (%s, %s, %s, %s, %s, %s, %s, 1)", values)
                connection.commit()
                flash("Profile saved successfully. Your tutor profile is now visible in the tutor directory.", "success")
            except mysql.Error:
                connection.rollback()
                flash("That email is already registered, or the database rejected the profile.", "error")
            finally:
                cursor.close()
                connection.close()
        else:
            try:
                create_user(values[0], values[1].lower(), request.form.get("password", ""), "lecturer")
                local_connection = initialize_local_database()
                local_connection.execute("INSERT INTO tutors (name, email, phone, subject, level, location, availability, languages, id_photo, phone_verified, verified, user_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, 1, (SELECT id FROM users WHERE email = ?))", values + (request.form.get("languages", "English").strip(), id_photo, values[1].lower()))
                local_connection.commit()
                local_connection.close()
                flash("Profile saved successfully. Your tutor profile is now visible in the tutor directory.", "success")
            except Exception:
                flash("That email is already registered.", "error")
        return redirect(url_for("register_lecturer"))
    return render_template("register_lecturer.html", subjects=CAMEROON_SUBJECTS)


@app.route("/register/parent", methods=["GET", "POST"])
def register_parent():
    if request.method == "POST":
        try:
            create_user(request.form.get("name", "").strip(), request.form.get("email", "").strip().lower(), request.form.get("password", ""), "parent")
            flash("Parent account created. You can now log in.", "success")
            return redirect(url_for("login"))
        except Exception:
            flash("That email is already registered.", "error")
    return render_template("register_parent.html")


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        user = user_by_email(request.form.get("email", "").strip().lower())
        if user and user["role"] == "admin" and check_password_hash(user["password_hash"], request.form.get("password", "")):
            session["user"] = {"name": user["name"], "email": user["email"], "role": "admin"}
            return redirect(url_for("admin_dashboard"))
        flash("Admin email or password is incorrect.", "error")
    return render_template("admin_login.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        user = user_by_email(email)
        if user and not user.get("banned", 0) and check_password_hash(user["password_hash"], request.form.get("password", "")):
            session["user"] = {"name": user["name"], "email": email, "role": user["role"]}
            return redirect(url_for("index"))
        flash("Email or password is incorrect.", "error")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("welcome"))


@app.route("/register", methods=["GET", "POST"])
def register():
    return redirect(url_for("register_lecturer"))


@app.route("/book/<int:tutor_id>", methods=["GET", "POST"])
def book(tutor_id):
    tutor = find_tutor(tutor_id)
    if tutor is None:
        return "Tutor not found", 404
    if request.method == "POST":
        try:
            booking_date = datetime.strptime(request.form.get("booking_date", ""), "%Y-%m-%d").date()
        except ValueError:
            flash("Please choose a valid booking date.", "error")
            return render_template("book.html", tutor=tutor, today=date.today().isoformat(), whatsapp_url=whatsapp_url(tutor))
        if booking_date < date.today():
            flash("Please choose today or a future date.", "error")
            return render_template("book.html", tutor=tutor, today=date.today().isoformat(), whatsapp_url=whatsapp_url(tutor))

        connection = db_connection()
        if connection:
            try:
                cursor = connection.cursor()
                cursor.execute("INSERT INTO bookings (tutor_id, student_name, student_email, booking_date, note) VALUES (%s, %s, %s, %s, %s)", (tutor_id, request.form.get("student_name", "").strip(), request.form.get("student_email", "").strip(), booking_date, request.form.get("note", "").strip()))
                connection.commit()
                flash("Booking request sent. The tutor will confirm your session shortly.", "success")
            except mysql.Error:
                connection.rollback()
                flash("We could not save that booking. Please try again.", "error")
            finally:
                cursor.close()
                connection.close()
        else:
            connection = initialize_local_database()
            connection.execute("INSERT INTO bookings (tutor_id, student_name, student_email, booking_date, start_time, note) VALUES (?, ?, ?, ?, ?, ?)", (tutor_id, request.form.get("student_name", "").strip(), request.form.get("student_email", "").strip(), booking_date.isoformat(), request.form.get("start_time", "").strip(), request.form.get("note", "").strip()))
            connection.commit()
            connection.close()
            flash("Booking request sent. The tutor will confirm your session shortly.", "success")
        return redirect(url_for("book", tutor_id=tutor_id))
    return render_template("book.html", tutor=tutor, today=date.today().isoformat(), whatsapp_url=whatsapp_url(tutor), slots=tutor_slots(tutor_id))


@app.route("/tutor/availability", methods=["GET", "POST"])
def manage_availability():
    if not require_role("lecturer"):
        return redirect(url_for("login"))
    connection = initialize_local_database()
    tutor = connection.execute("SELECT * FROM tutors WHERE email = ?", (current_user()["email"],)).fetchone()
    if not tutor:
        connection.close(); return "Tutor profile unavailable", 404
    if request.method == "POST":
        connection.execute("INSERT INTO availability (tutor_id, slot_date, start_time, end_time) VALUES (?, ?, ?, ?)", (tutor["id"], request.form["slot_date"], request.form["start_time"], request.form["end_time"]))
        connection.commit(); flash("Availability slot added.", "success")
    slots = [dict(row) for row in connection.execute("SELECT * FROM availability WHERE tutor_id = ? ORDER BY slot_date, start_time", (tutor["id"],)).fetchall()]
    connection.close()
    return render_template("availability.html", slots=slots, today=date.today().isoformat())


@app.route("/messages/<int:tutor_id>", methods=["GET", "POST"])
def messages(tutor_id):
    if not current_user():
        return redirect(url_for("login"))
    tutor = find_tutor(tutor_id)
    if not tutor:
        return "Tutor not found", 404
    connection = initialize_local_database()
    if request.method == "POST":
        connection.execute("INSERT INTO messages (sender_email, recipient_email, body) VALUES (?, ?, ?)", (current_user()["email"], tutor["email"], request.form["body"].strip()))
        connection.commit()
    rows = connection.execute("SELECT * FROM messages WHERE (sender_email = ? AND recipient_email = ?) OR (sender_email = ? AND recipient_email = ?) ORDER BY created_at", (current_user()["email"], tutor["email"], tutor["email"], current_user()["email"])).fetchall()
    connection.close()
    return render_template("messages.html", tutor=tutor, messages=[dict(row) for row in rows])


@app.route("/booking/<int:booking_id>/dispute", methods=["POST"])
def create_dispute(booking_id):
    if not current_user():
        return redirect(url_for("login"))
    connection = initialize_local_database()
    connection.execute("INSERT INTO disputes (booking_id, reporter_email, description) VALUES (?, ?, ?)", (booking_id, current_user()["email"], request.form["description"].strip()))
    connection.commit(); connection.close()
    flash("Your dispute was sent to the admin team.", "success")
    return redirect(url_for("index"))


@app.route("/admin")
def admin_dashboard():
    if not require_role("admin"):
        return redirect(url_for("admin_login"))
    connection = initialize_local_database()
    tutors = [dict(row) for row in connection.execute("SELECT tutors.*, users.id AS account_id FROM tutors LEFT JOIN users ON users.email = tutors.email ORDER BY verified, created_at DESC").fetchall()]
    users = [dict(row) for row in connection.execute("SELECT id, name, email, role, banned FROM users ORDER BY created_at DESC").fetchall()]
    bookings = [dict(row) for row in connection.execute("SELECT bookings.*, tutors.name AS tutor_name FROM bookings JOIN tutors ON tutors.id = bookings.tutor_id ORDER BY bookings.created_at DESC").fetchall()]
    disputes = [dict(row) for row in connection.execute("SELECT * FROM disputes ORDER BY created_at DESC").fetchall()]
    stats = {"users": connection.execute("SELECT COUNT(*) FROM users").fetchone()[0], "tutors": len(tutors), "bookings": len(bookings), "revenue": connection.execute("SELECT COALESCE(SUM(tutors.rate), 0) FROM bookings JOIN tutors ON tutors.id = bookings.tutor_id WHERE bookings.status = 'completed'").fetchone()[0]}
    connection.close()
    return render_template("admin.html", tutors=tutors, users=users, bookings=bookings, disputes=disputes, stats=stats)


@app.route("/admin/tutors/<int:tutor_id>/<action>", methods=["POST"])
def moderate_tutor(tutor_id, action):
    if not require_role("admin") or action not in ("approve", "reject"):
        return "Forbidden", 403
    connection = initialize_local_database()
    connection.execute("UPDATE tutors SET verified = ? WHERE id = ?", (1 if action == "approve" else 0, tutor_id))
    connection.commit(); connection.close()
    flash(f"Tutor {action}d.", "success")
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/bookings/<int:booking_id>/<action>", methods=["POST"])
def update_booking(booking_id, action):
    if not require_role("admin") or action not in ("confirmed", "declined", "completed", "cancelled"):
        return "Forbidden", 403
    connection = initialize_local_database()
    connection.execute("UPDATE bookings SET status = ? WHERE id = ?", (action, booking_id))
    if action == "completed":
        connection.execute("UPDATE tutors SET lessons_completed = lessons_completed + 1 WHERE id = (SELECT tutor_id FROM bookings WHERE id = ?)", (booking_id,))
    connection.commit(); connection.close()
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/users/<int:user_id>/ban", methods=["POST"])
def ban_user(user_id):
    if not require_role("admin"):
        return "Forbidden", 403
    connection = initialize_local_database()
    connection.execute("UPDATE users SET banned = 1 WHERE id = ?", (user_id,))
    connection.commit(); connection.close()
    return redirect(url_for("admin_dashboard"))


@app.route("/admin/disputes/<int:dispute_id>/resolve", methods=["POST"])
def resolve_dispute(dispute_id):
    if not require_role("admin"):
        return "Forbidden", 403
    connection = initialize_local_database()
    connection.execute("UPDATE disputes SET status = 'resolved' WHERE id = ?", (dispute_id,))
    connection.commit(); connection.close()
    return redirect(url_for("admin_dashboard"))


@app.route("/booking/<int:booking_id>/review", methods=["GET", "POST"])
def review_booking(booking_id):
    if not current_user():
        return redirect(url_for("login"))
    connection = initialize_local_database()
    booking = connection.execute("SELECT * FROM bookings WHERE id = ?", (booking_id,)).fetchone()
    if not booking or booking["student_email"] != current_user()["email"] or booking["status"] != "completed":
        connection.close(); return "Review unavailable", 403
    if request.method == "POST":
        connection.execute("INSERT INTO reviews (booking_id, tutor_id, student_email, rating, comment) VALUES (?, ?, ?, ?, ?)", (booking_id, booking["tutor_id"], current_user()["email"], request.form.get("rating", 5), request.form.get("comment", "").strip()))
        update_tutor_metrics(connection, booking["tutor_id"]); connection.commit(); connection.close()
        flash("Thank you for your review.", "success")
        return redirect(url_for("index"))
    connection.close()
    return render_template("review.html", booking=dict(booking))


if __name__ == "__main__":
    app.run(debug=True)