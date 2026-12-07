
import sqlite3
import hashlib

# Create database
conn = sqlite3.connect("secure_users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)
""")

# Secure password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Register user securely
def register_user(username, password):
    try:
        cursor.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hash_password(password))
        )
        conn.commit()
        print("Registration successful!")
    except sqlite3.IntegrityError:
        print("Username already exists.")

# Secure login
def login_user(username, password):
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password_hash = ?",
        (username, hash_password(password))
    )

    user = cursor.fetchone()

    if user:
        print("Login successful!")
    else:
        print("Invalid username or password.")

print("SECURE CODING DEMO")
print("1. Register")
print("2. Login")

choice = input("Enter choice: ")

if choice == "1":
    username = input("Enter username: ")
    password = input("Enter password: ")
    register_user(username, password)

elif choice == "2":
    username = input("Enter username: ")
    password = input("Enter password: ")
    login_user(username, password)

else:
    print("Invalid choice.")

conn.close()
