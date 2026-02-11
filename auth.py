import os
import pandas as pd
from config import USERS_FILE
from utils import hash_text

# -----------------------
# Ensure users file exists
# -----------------------
def _ensure_users_file():
    if not os.path.exists(USERS_FILE):
        df = pd.DataFrame(columns=["username", "password_hash"])
        df.to_csv(USERS_FILE, index=False)


# -----------------------
# Load users table
# -----------------------
def _load_users():
    _ensure_users_file()
    try:
        return pd.read_csv(USERS_FILE)
    except:
        return pd.DataFrame(columns=["username", "password_hash"])


# -----------------------
# Save users table
# -----------------------
def _save_users(df):
    df.to_csv(USERS_FILE, index=False)


# -----------------------
# Register
# -----------------------
def register_user():
    df = _load_users()

    print("\n=== Register ===")

    username = input("Choose username: ").strip().lower()
    if not username:
        print("❌ Username cannot be empty")
        return None

    if username in df["username"].values:
        print("❌ Username already exists")
        return None

    pwd = input("Choose password: ").strip()
    if len(pwd) < 4:
        print("❌ Password too short (min 4 chars)")
        return None

    pwd_hash = hash_text(pwd)

    new_row = pd.DataFrame(
        [[username, pwd_hash]],
        columns=["username", "password_hash"]
    )

    df = pd.concat([df, new_row], ignore_index=True)
    _save_users(df)

    print("✅ Registration successful")
    return username


# -----------------------
# Login
# -----------------------
def login_user():
    df = _load_users()

    print("\n=== Login ===")

    username = input("Username: ").strip().lower()
    pwd = input("Password: ").strip()

    pwd_hash = hash_text(pwd)

    match = df[
        (df["username"] == username) &
        (df["password_hash"] == pwd_hash)
    ]

    if match.empty:
        print("❌ Invalid username or password")
        return None

    print("✅ Login successful")
    return username


# -----------------------
# Login Menu
# -----------------------
def auth_menu():
    while True:
        print("""
1 Register
2 Login
0 Exit
""")
        choice = input("Choice: ").strip()

        if choice == "1":
            user = register_user()
            if user:
                return user

        elif choice == "2":
            user = login_user()
            if user:
                return user

        elif choice == "0":
            return None

        else:
            print("Invalid choice")