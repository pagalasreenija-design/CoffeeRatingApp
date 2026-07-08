from flask import Flask, render_template, redirect, request, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = "coffee_rating_secret_key"
@app.route("/signup", methods=["GET", "POST"])
def signup():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect("coffee.db")
        cursor = conn.cursor()

        cursor.execute(
    "INSERT INTO users(username,email,password) VALUES(?,?,?)",
    (username, email, hashed_password)
)

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("coffee.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        user = cursor.fetchone()

        conn.close()

        if user and check_password_hash(user[3], password):
            session["user"] = user[1]
            return redirect("/")

        return "Invalid Email or Password"

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("coffee.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM coffee ORDER BY votes DESC")
    coffees = [dict(coffee) for coffee in cursor.fetchall()]

    for coffee in coffees:
        cursor.execute(
            "SELECT username, review FROM reviews WHERE coffee_id = ?",
            (coffee["id"],)
        )
        coffee["reviews"] = cursor.fetchall()

    total_votes = 0
    for coffee in coffees:
        total_votes += coffee["votes"]

    for coffee in coffees:
        if total_votes > 0:
            coffee["percentage"] = round((coffee["votes"] / total_votes) * 100)
        else:
            coffee["percentage"] = 0

    conn.close()

    return render_template(
        "index.html",
        coffees=coffees,
        total_votes=total_votes
    )
@app.route("/vote/<int:id>")
def vote(id):
    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE coffee SET votes = votes + 1 WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/review/<int:id>", methods=["POST"])
def review(id):

    review = request.form["review"]
    username = session["user"]

    conn = sqlite3.connect("coffee.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reviews(coffee_id, username, review) VALUES(?,?,?)",
        (id, username, review)
    )

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)