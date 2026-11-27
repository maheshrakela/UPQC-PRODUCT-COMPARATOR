import os
import secrets
import sqlite3

from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.security import generate_password_hash, check_password_hash

from modules.amazon_scraper import scrape_amazon
from modules.comparator import sort_by_price, sort_by_rating
from modules.database import save_search_result

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

# ---------------- USER DATABASE ---------------- #

def get_user_db():
    return sqlite3.connect("users.db")

def init_user_db():
    conn = get_user_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_user_db()

# ---------------- AUTH ROUTES ---------------- #

@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")
    return render_template("index.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = generate_password_hash(request.form["password"])

        conn = get_user_db()
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, password)
            )
            conn.commit()
        except sqlite3.IntegrityError:
            return "Username already exists"
        finally:
            conn.close()

        return redirect("/login")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_user_db()
        cur = conn.cursor()
        cur.execute("SELECT password FROM users WHERE username=?", (username,))
        user = cur.fetchone()
        conn.close()

        if user and check_password_hash(user[0], password):
            session["user"] = username
            return redirect("/")
        else:
            return "Invalid login details"

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")

# ---------------- SEARCH / RESULT ROUTE ---------------- #

@app.route("/search", methods=["POST"])
def search():
    if "user" not in session:
        return redirect("/login")

    product = request.form.get("product")
    sort_option = request.form.get("sort")

    if not product:
        return "No product entered"

    amazon_results = scrape_amazon(product)

    # Safety check
    if not amazon_results:
        amazon_results = []

    # Sorting
    if sort_option == "price":
        amazon_results = sort_by_price(amazon_results)
    elif sort_option == "rating":
        amazon_results = sort_by_rating(amazon_results)

    # Save search
    save_search_result(product, amazon_results)

    return render_template(
        "results.html",
        product=product,
        results=amazon_results
    )

# ---------------- COMPARE ROUTE (OPTIONAL) ---------------- #

@app.route("/compare", methods=["POST"])
def compare():
    if "user" not in session:
        return redirect("/login")

    product = request.form.get("product")
    amazon_results = scrape_amazon(product)

    return render_template(
        "index.html",
        amazon=amazon_results,
        product=product
    )

# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    debug = os.environ.get("FLASK_DEBUG", "").lower() in {"1", "true", "yes"}
    app.run(debug=debug)