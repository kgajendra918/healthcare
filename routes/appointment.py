from flask import Blueprint

appointment_bp = Blueprint("appointment", __name__)

@appointment_bp.route("/")
def appointment_home():
    return "Appointment Module Working"
from flask import Blueprint, request, jsonify
import sqlite3

appointment_bp = Blueprint("appointment", __name__)

def get_db():
    return sqlite3.connect("healthcare.db")

@appointment_bp.route("/book", methods=["POST"])
def book():
    data = request.json
    patient = data["patient"]
    doctor = data["doctor"]
    date = data["date"]

    conn = get_db()
    c = conn.cursor()
    c.execute("INSERT INTO appointments(patient,doctor,date) VALUES(?,?,?)",(patient,doctor,date))
    conn.commit()
    conn.close()

    return jsonify({"message":"Appointment Booked"})
