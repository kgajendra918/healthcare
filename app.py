from datetime import date
from time import time
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import sqlite3, random
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "secret123"

otp_store = {}

# ======================================================
# DATABASE SETUP
# ======================================================

def create_tables():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # USERS TABLE
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phone TEXT UNIQUE
    )
    """)

    # DOCTORS TABLE
    cur.execute("""
    CREATE TABLE IF NOT EXISTS doctors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        specialization TEXT,
        image TEXT
    )
    """)

    # APPOINTMENTS TABLE (create once)
    cur.execute("""
CREATE TABLE IF NOT EXISTS appointments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT,
    mobile TEXT,
    doctor_id INTEGER,
    date TEXT,
    time TEXT,
    status TEXT DEFAULT 'Pending'
)
""")
        # ✅ Add status column if table already exists (one-time fix)
    cur.execute("PRAGMA table_info(appointments)")
    cols = [c[1] for c in cur.fetchall()]
    if "status" not in cols:
        cur.execute("ALTER TABLE appointments ADD COLUMN status TEXT DEFAULT 'Pending'")



    conn.commit()
    conn.close()

create_tables()

# ======================================================
# ADD DEFAULT DOCTORS (run once at start)
# ======================================================

def insert_doctors():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # If already inserted, don't insert again
    cur.execute("SELECT COUNT(*) FROM doctors")
    count = cur.fetchone()[0]

    if count == 0:
        data = [
            ("Dr Ravi","r@mail.com","123","Cardiologist","static/doc1.jpg"),
            ("Dr Sneha","s@mail.com","123","Neurologist","static/doc2.jpg"),
            ("Dr Arjun","a@mail.com","123","Dermatologist","static/doc3.jpg"),
            ("Dr Meera","m@mail.com","123","Pediatrician","static/doc4.jpg"),
            ("Dr Kiran","k@mail.com","123","Ophthalmologist","static/doc5.jpg"),
            ("Dr Rohit","r2@mail.com","123","Orthopedic","static/doc6.jpg"),
            ("Dr Anjali","a2@mail.com","123","Dentist","static/doc7.jpg"),
            ("Dr Vikram","v@mail.com","123","General Physician","static/doc8.jpg")
        ]

        cur.executemany(
            "INSERT INTO doctors(name,email,password,specialization,image) VALUES (?,?,?,?,?)",
            data
        )
        conn.commit()

    conn.close()

# ======================================================
# HOME PAGE
# ======================================================
@app.route("/")
def home():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM doctors")
    doctors = cur.fetchall()

    last_appt = None

    if "user" in session:
        phone = session["user"]
        cur.execute("""
            SELECT a.date, a.time, a.status, d.name, d.specialization
            FROM appointments a
            JOIN doctors d ON a.doctor_id = d.id
            WHERE a.mobile = ?
            ORDER BY a.id DESC
            LIMIT 1
        """, (phone,))
        last_appt = cur.fetchone()

    conn.close()
    return render_template("index.html", doctors=doctors, last_appt=last_appt)




# ======================================================
# USER OTP LOGIN
# ======================================================

@app.route("/user_login")
def user_login():
    return render_template("user_login.html")

@app.route("/send_otp", methods=["POST"])
def send_otp():
    phone = request.form["phone"]

    otp = str(random.randint(100000, 999999))
    otp_store[phone] = otp

    print("OTP:", otp)  # console OTP
    return jsonify({"status": "sent"})

@app.route("/verify_otp", methods=["POST"])
def verify_otp():
    phone = request.form["phone"]
    otp = request.form["otp"]

    if phone in otp_store and otp_store[phone] == otp:
        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("INSERT OR IGNORE INTO users(phone) VALUES (?)", (phone,))
        conn.commit()
        conn.close()
        session.pop("doctor", None)
        session["user"] = phone
        return jsonify({"status": "success"})

    return jsonify({"status": "fail"})

# ======================================================
# DOCTOR REGISTER
# ======================================================

@app.route("/doctor_register")
def doctor_register():
    return render_template("doctor_register.html")

@app.route("/register_doctor", methods=["POST"])
def register_doctor():
    name = request.form["name"]
    email = request.form["email"]
    password = generate_password_hash(request.form["password"])
    specialization = request.form["specialization"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO doctors(name,email,password,specialization,image) VALUES (?,?,?,?,?)",
            (name, email, password, specialization, "static/default.jpg")
        )
        conn.commit()
        flash("Doctor Registered Successfully")
    except:
        flash("Email already exists")

    conn.close()
    return redirect(url_for("doctor_login"))

# ======================================================
# DOCTOR LOGIN
# ======================================================

@app.route("/doctor_login")
def doctor_login():
    return render_template("doctor_login.html")

@app.route("/login_doctor", methods=["POST"])
def login_doctor():
    email = request.form["email"]
    password = request.form["password"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM doctors WHERE email=?", (email,))
    doctor = cur.fetchone()
    conn.close()

    if doctor and check_password_hash(doctor[3], password):
        session.pop("user", None)
        session["doctor"] = doctor[1]
        return redirect(url_for("dashboard"))

    flash("Invalid login")
    return redirect(url_for("doctor_login"))

# ======================================================
# DASHBOARD
# ======================================================

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html", name=session["user"])

    if "doctor" in session:
        return render_template("dashboard.html", name=session["doctor"])

    return redirect("/")
# ======================================================
# DOCTOR: VIEW APPOINTMENTS + CONFIRM
# ======================================================

@app.route("/doctor_appointments")
def doctor_appointments():
    if "doctor" not in session:
        return redirect(url_for("doctor_login"))

    doctor_name = session["doctor"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # find logged-in doctor's id
    cur.execute("SELECT id, specialization FROM doctors WHERE name=?", (doctor_name,))
    doc_row = cur.fetchone()

    if not doc_row:
        conn.close()
        flash("Doctor not found")
        return redirect(url_for("dashboard"))

    doctor_id = doc_row[0]

    # get appointments for this doctor
    cur.execute("""
        SELECT a.id, a.patient_name, a.mobile, a.date, a.time, a.status
        FROM appointments a
        WHERE a.doctor_id = ?
        ORDER BY a.date DESC, a.time DESC
    """, (doctor_id,))

    appts = cur.fetchall()
    conn.close()

    return render_template("doctor_appointments.html", doctor_name=doctor_name, appointments=appts)


@app.route("/confirm_appointment/<int:appt_id>", methods=["POST"])
def confirm_appointment(appt_id):
    if "doctor" not in session:
        return redirect(url_for("doctor_login"))

    doctor_name = session["doctor"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # get doctor id
    cur.execute("SELECT id FROM doctors WHERE name=?", (doctor_name,))
    doc = cur.fetchone()
    if not doc:
        conn.close()
        flash("Doctor not found")
        return redirect(url_for("dashboard"))

    doctor_id = doc[0]

    # confirm only if appointment belongs to this doctor
    cur.execute("""
        UPDATE appointments
        SET status='Confirmed'
        WHERE id=? AND doctor_id=? AND status!='Cancelled'
    """, (appt_id, doctor_id))

    conn.commit()
    conn.close()

    flash("Appointment Confirmed ✅")
    return redirect(url_for("doctor_appointments"))


# ======================================================
# DOCTORS LIST PAGE
# ======================================================

@app.route("/doctors")
def doctors():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM doctors")
    data = cur.fetchall()
    conn.close()

    return render_template("doctors.html", doctors=data)

# ======================================================
# CONSULT PAGE
# ======================================================

@app.route("/consult/<int:doctor_id>")
def consult_page(doctor_id):

    # ✅ If not logged in, go login and come back to consult page automatically
    if "user" not in session:
        return redirect(url_for("user_login", next=request.path))

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM doctors WHERE id=?", (doctor_id,))
    doctor = cur.fetchone()
    conn.close()

    return render_template("consult.html", doctor=doctor)

# ======================================================
# BOOK APPOINTMENT
# =====================================================
@app.route("/book_appointment", methods=["POST"])
def book_appointment():
    if "user" not in session:
        return redirect(url_for("user_login"))

    patient_name = request.form["patient_name"]
    mobile = session["user"]
    date = request.form["date"]
    time = request.form["time"]
    doctor_id = request.form["doctor_id"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # ✅ SLOT CHECK: same doctor + same date + same time AND not cancelled
    cur.execute("""
        SELECT COUNT(*)
        FROM appointments
        WHERE doctor_id=? AND date=? AND time=? AND status != 'Cancelled'
    """, (doctor_id, date, time))

    already = cur.fetchone()[0]

    if already > 0:
        conn.close()
        flash("❌ This slot is already booked. Please choose another time.")
        return redirect(url_for("consult_page", doctor_id=doctor_id))

    # ✅ If slot free, insert booking
    cur.execute(
        "INSERT INTO appointments(patient_name,mobile,doctor_id,date,time,status) VALUES (?,?,?,?,?,?)",
        (patient_name, mobile, doctor_id, date, time, "Pending")
    )
    conn.commit()
    conn.close()

    flash("Appointment Booked Successfully ✅")
    return redirect(url_for("dashboard"))


# ======================================================
# MY APPOINTMENTS (USER)
# ======================================================

@app.route("/my_appointments")
def my_appointments():
    if "user" not in session:
        return redirect(url_for("user_login"))

    user_phone = session["user"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # appointments + doctor name/specialization join
    cur.execute("""
    SELECT a.id, a.patient_name, a.mobile, a.date, a.time, a.status,
           d.name, d.specialization
    FROM appointments a
    JOIN doctors d ON a.doctor_id = d.id
    WHERE a.mobile = ?
    ORDER BY a.date DESC, a.time DESC
""", (user_phone,))


    rows = cur.fetchall()
    conn.close()

    return render_template("my_appointments.html", appointments=rows)


# ======================================================
# CANCEL APPOINTMENT (OPTIONAL)
# ======================================================

@app.route("/cancel_appointment/<int:appt_id>", methods=["POST"])
def cancel_appointment(appt_id):
    if "user" not in session:
        return redirect(url_for("user_login"))

    user_phone = session["user"]

    conn = sqlite3.connect("database.db")
    cur = conn.cursor()

    # security: only delete user's appointment
    cur.execute("UPDATE appointments SET status='Cancelled' WHERE id=? AND mobile=?", (appt_id, user_phone))

    conn.commit()
    conn.close()

    flash("Appointment Cancelled ✅")
    return redirect(url_for("home"))



# ======================================================
# LOGOUT
# ======================================================

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ======================================================
# RUN APP
# ======================================================

if __name__ == "__main__":
    insert_doctors()   # ✅ Important: inserts doctors once if table is empty
    app.run(debug=True)
