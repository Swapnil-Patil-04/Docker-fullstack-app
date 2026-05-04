from flask import Flask, request, render_template
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    init_db()
    conn = sqlite3.connect('database.db')

    if request.method == 'POST':
        name = request.form['name']
        conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
        conn.commit()

    users = conn.execute("SELECT * FROM users").fetchall()
    conn.close()

    return render_template("index.html", users=users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)