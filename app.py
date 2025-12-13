from flask import Flask, render_template, request, redirect, session, flash
from db import get_db
from dotenv import load_dotenv
import hashlib
import os


app = Flask(__name__)
app.secret_key = "super_secret_key"

load_dotenv()

# Home Page
@app.route("/")
def home():
    return render_template(
        "home.html",
        weather_api_key=os.getenv("OPENWEATHER_API_KEY")
    )

# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirm = request.form.get("confirm")
        nickname = request.form.get("nickname")

        # cek password cocok
        if password != confirm:
            flash("Password dan konfirmasi tidak cocok!", "danger")
            return redirect("/register")

        conn = get_db()
        cursor = conn.cursor()

        # cek username sudah ada
        cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
        username_existing = cursor.fetchone()

        if username_existing:
            flash("Username sudah digunakan!", "danger")
            return redirect("/register")
        
        # cek nickname sudah ada
        cursor.execute("SELECT id FROM users WHERE nickname = ?", (nickname,))
        nickname_existing = cursor.fetchone()

        if nickname_existing:
            flash("Nickname sudah digunakan!", "danger")
            return redirect("/register")

        # baru insert user
        cursor.execute(
            "INSERT INTO users (username, password, nickname) VALUES (?, ?, ?)",
            (username, password, nickname)
        )
        conn.commit()

        flash("Registrasi berhasil! Silakan login.", "success")
        return redirect("/login")

    return render_template("register.html")

# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        password_hash = hashlib.sha256(password.encode()).hexdigest()

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()

        if user:
            session["user_id"] = user["id"]
            session["nickname"] = user["nickname"]
            return redirect("/")
        else:
            flash("Login gagal", "danger")

    return render_template("login.html")

# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# Quiz
@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if "user_id" not in session:
        flash("Silakan login untuk mengikuti kuis!", "danger")
        return redirect("/login")

    conn = get_db()
    cursor = conn.cursor()

    # POST → submit quiz
    if request.method == "POST":
        question_id = request.form.get("question_id")
        selected = request.form.get("answer")

        cursor.execute("SELECT correct_option FROM questions WHERE id = ?", (question_id,))
        row = cursor.fetchone()

        if row and selected == row["correct_option"]:
            cursor.execute("UPDATE users SET total_score = total_score + 1 WHERE id = ?", (session["user_id"],))
            conn.commit()
            flash("Benar! Skor kamu bertambah.", "success")
        else:
            flash("Salah!", "danger")

        return redirect("/quiz")

    # GET -> get questions
    cursor.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT 1")
    question = cursor.fetchone()

    cursor.execute("SELECT total_score FROM users WHERE id = ?", (session["user_id"],))
    score = cursor.fetchone()["total_score"]

    cursor.execute("SELECT nickname, total_score FROM users ORDER BY total_score DESC LIMIT 10")
    leaderboard_rows = cursor.fetchall()

    return render_template("quiz.html",
                           question=question,
                           score=score,
                           leaderboard=leaderboard_rows)

# Run server
if __name__ == "__main__":
    app.run(debug=True)
