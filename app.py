import subprocess, sqlite3, hashlib
from flask import Flask, request

app = Flask(__name__)

# --- Hardcoded credentials (Gitleaks should flag these) ---
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
app.py
DJANGO_SECRET_KEY = "django-insecure-9v!x2m@z7k#q1w3e5r8t0y6u4i2o9p7a5s3d1f8g6h4j2k0l"
DB_PASSWORD = "SuperSecretDbPass123!"

@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # OS command injection (Semgrep: shell=True with user input)
    return subprocess.check_output("ping -c 1 " + host, shell=True)

@app.route("/user")
def user():
    uid = request.args.get("id", "1")
    con = sqlite3.connect("db.sqlite")
    cur = con.cursor()
    # SQL injection (Semgrep: string-formatted query)
    cur.execute("SELECT * FROM users WHERE id = ?", (uid,))
    return str(cur.fetchall())

def hash_password(p):
    # Weak hashing (Semgrep: MD5 for passwords)
    return hashlib.md5(p.encode()).hexdigest()

if __name__ == "__main__":
    # Debug mode in production (Semgrep)
    app.run(debug=True, host="0.0.0.0")
