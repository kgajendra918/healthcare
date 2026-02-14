from flask import Blueprint, request, render_template, redirect, session
import sqlite3

auth_bp = Blueprint("auth", __name__)

def get_db():
    return sqlite3.connect("healthcare.db")

# Register
@auth_bp.route("/register", methods=["GET","POST"])
def register():
    if request.method=="POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        c = conn.cursor()
        c.execute("INSERT INTO users(name,email,password) VALUES(?,?,?)",(name,email,password))
        conn.commit()
        conn.close()
        return redirect("/login")
    return render_template("register.html")

# User Login
@auth_bp.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE email=? AND password=?",(email,password))
        user = c.fetchone()
        conn.close()

        if user:
            session["user"] = email
            return redirect("/")
    return render_template("login.html")

# Admin Login
@auth_bp.route("/admin", methods=["GET","POST"])
def admin():
    if request.method=="POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        c = conn.cursor()
        c.execute("SELECT * FROM admin WHERE username=? AND password=?",(username,password))
        admin = c.fetchone()
        conn.close()

        if admin:
            return "Admin Logged In Successfully"
    return render_template("admin.html")
