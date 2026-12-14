"""
LedgerLite: a deliberately vulnerable invoicing app for Crunchy Code Cybersecurity T2.

FOR YOUR ISOLATED LAB ONLY. This application contains intentional security
flaws. Run it inside the host-only network you built in Task 1, never on a
machine or network that anyone else uses, and never on the internet.

Your task: find each flaw, exploit it against YOUR copy, fix it here in the
source, and prove the original exploit no longer works.
"""
import base64
import os
import sqlite3
import urllib.request

from flask import Flask, g, redirect, render_template_string, request

app = Flask(__name__)
DB = os.environ.get("LEDGER_DB", "ledger.db")
INTERNAL_API_KEY = "ll-int-7f3a9c2e"  # used by the internal config endpoint

BASE = """<!doctype html><html><head><meta charset="utf-8"><title>LedgerLite</title>
<style>body{font-family:system-ui,sans-serif;max-width:860px;margin:30px auto;padding:0 16px;color:#1d2433}
nav a{margin-right:14px}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #ddd;padding:8px;text-align:left}
.note{background:#f6f7fb;padding:10px;margin:8px 0;border-radius:6px}input,textarea{padding:6px;width:100%;max-width:420px}button{padding:6px 14px}</style>
</head><body><h1>LedgerLite</h1>
{% if user %}<nav><a href="/">My invoices</a><a href="/search">Search</a><a href="/settings">Settings</a><a href="/logout">Log out ({{ user }})</a></nav><hr>{% endif %}
{{ body|safe }}</body></html>"""


def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc):
    conn = g.pop("db", None)
    if conn is not None:
        conn.close()


def init_db():
    conn = sqlite3.connect(DB)
    conn.executescript("""
    DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS invoices; DROP TABLE IF EXISTS notes;
    CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT, role TEXT);
    CREATE TABLE invoices (id INTEGER PRIMARY KEY, owner TEXT, customer TEXT, amount REAL, status TEXT);
    CREATE TABLE notes (id INTEGER PRIMARY KEY, invoice_id INTEGER, author TEXT, body TEXT);
    INSERT INTO users (username, password, role) VALUES
      ('admin', 'admin123', 'admin'), ('meera', 'meera@2026', 'staff'), ('tanvir', 'tanvir@2026', 'staff');
    INSERT INTO invoices (owner, customer, amount, status) VALUES
      ('meera', 'Sen Traders', 12500, 'paid'), ('meera', 'Bose & Sons', 8400, 'due'),
      ('tanvir', 'Ghosh Hardware', 23100, 'due'), ('tanvir', 'Das Medicals', 4200, 'paid'),
      ('admin', 'Internal: payroll advance', 150000, 'draft');
    INSERT INTO notes (invoice_id, author, body) VALUES (1, 'meera', 'Paid by UPI on the 3rd.');
    """)
    conn.commit()
    conn.close()


def current_user():
    raw = request.cookies.get("session")
    if not raw:
        return None
    try:
        return base64.b64decode(raw).decode()
    except Exception:
        return None


def page(body, **ctx):
    return render_template_string(BASE, body=render_template_string(body, **ctx), user=current_user())


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        row = db().execute("SELECT * FROM users WHERE username = ? AND password = ?",
                           (request.form.get("username", ""), request.form.get("password", ""))).fetchone()
        if row:
            resp = redirect("/")
            resp.set_cookie("session", base64.b64encode(row["username"].encode()).decode())
            return resp
        error = "Invalid username or password."
    return page("""<h2>Log in</h2><p style="color:#b00">{{ error }}</p>
    <form method="post"><p><input name="username" placeholder="Username"></p>
    <p><input name="password" type="password" placeholder="Password"></p><button>Log in</button></form>""", error=error)


@app.route("/logout")
def logout():
    resp = redirect("/login")
    resp.delete_cookie("session")
    return resp


@app.route("/")
def index():
    user = current_user()
    if not user:
        return redirect("/login")
    rows = db().execute("SELECT * FROM invoices WHERE owner = ?", (user,)).fetchall()
    return page("""<h2>My invoices</h2><table><tr><th>#</th><th>Customer</th><th>Amount</th><th>Status</th></tr>
    {% for r in rows %}<tr><td><a href="/invoice/{{ r.id }}">{{ r.id }}</a></td><td>{{ r.customer }}</td><td>₹{{ r.amount }}</td><td>{{ r.status }}</td></tr>{% endfor %}
    </table>""", rows=rows)


@app.route("/invoice/<int:invoice_id>")
def invoice(invoice_id):
    if not current_user():
        return redirect("/login")
    inv = db().execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    if not inv:
        return page("<p>No such invoice.</p>"), 404
    notes = db().execute("SELECT * FROM notes WHERE invoice_id = ?", (invoice_id,)).fetchall()
    return page("""<h2>Invoice #{{ inv.id }}</h2><p>Customer: {{ inv.customer }}<br>Amount: ₹{{ inv.amount }}<br>Status: {{ inv.status }}<br>Owner: {{ inv.owner }}</p>
    <h3>Notes</h3>{% for n in notes %}<div class="note"><b>{{ n.author }}</b>: {{ n.body|safe }}</div>{% endfor %}
    <form method="post" action="/invoice/{{ inv.id }}/notes"><p><textarea name="body" rows="3" placeholder="Add a note"></textarea></p><button>Add note</button></form>""",
                inv=inv, notes=notes)


@app.route("/invoice/<int:invoice_id>/notes", methods=["POST"])
def add_note(invoice_id):
    user = current_user()
    if not user:
        return redirect("/login")
    db().execute("INSERT INTO notes (invoice_id, author, body) VALUES (?, ?, ?)", (invoice_id, user, request.form.get("body", "")))
    db().commit()
    return redirect(f"/invoice/{invoice_id}")


@app.route("/search")
def search():
    user = current_user()
    if not user:
        return redirect("/login")
    q = request.args.get("q", "")
    rows, error = [], ""
    if q:
        sql = f"SELECT id, customer, amount, status FROM invoices WHERE owner = '{user}' AND customer LIKE '%{q}%'"
        try:
            rows = db().execute(sql).fetchall()
        except sqlite3.Error as e:
            error = str(e)
    return page("""<h2>Search my invoices</h2><form><input name="q" value="{{ q }}" placeholder="Customer name"> <button>Search</button></form>
    <p style="color:#b00">{{ error }}</p><table>{% for r in rows %}<tr>{% for v in r %}<td>{{ v }}</td>{% endfor %}</tr>{% endfor %}</table>""",
                q=q, rows=rows, error=error)


@app.route("/settings", methods=["GET", "POST"])
def settings():
    if not current_user():
        return redirect("/login")
    preview = ""
    if request.method == "POST":
        url = request.form.get("logo_url", "")
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                data = r.read(4096)
            preview = f"Fetched {len(data)} bytes. First bytes: {data[:300]!r}"
        except Exception as e:
            preview = f"Could not fetch: {e}"
    return page("""<h2>Settings</h2><p>Invoice logo: paste an image URL and we'll fetch it for your invoices.</p>
    <form method="post"><p><input name="logo_url" placeholder="https://example.com/logo.png"></p><button>Fetch logo</button></form>
    <pre style="white-space:pre-wrap">{{ preview }}</pre>""", preview=preview)


@app.route("/internal/config")
def internal_config():
    # Only reachable from the server itself... right?
    if request.remote_addr != "127.0.0.1":
        return "Forbidden", 403
    return {"db_path": DB, "internal_api_key": INTERNAL_API_KEY, "smtp_password": "ledger-smtp-pass"}


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
