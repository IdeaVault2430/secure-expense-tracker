import os
import pandas as pd
from config import DATA_DIR, EXPENSE_COLUMNS


# -----------------------
# Build user file path
# -----------------------
def user_file(username):
    return os.path.join(DATA_DIR, f"{username}_expenses.csv")


# -----------------------
# Create file if missing
# -----------------------
def ensure_user_file(username):
    path = user_file(username)

    if not os.path.exists(path):
        df = pd.DataFrame(columns=EXPENSE_COLUMNS)
        df.to_csv(path, index=False)


# -----------------------
# Load data safely
# -----------------------
def load_user_data(username):
    ensure_user_file(username)
    path = user_file(username)

    try:
        df = pd.read_csv(path)

        # enforce required columns
        for col in EXPENSE_COLUMNS:
            if col not in df.columns:
                df[col] = ""

        return df[EXPENSE_COLUMNS]

    except:
        # fallback if corrupted
        return pd.DataFrame(columns=EXPENSE_COLUMNS)


# -----------------------
# Save data safely
# -----------------------
def save_user_data(username, df):
    path = user_file(username)
    df.to_csv(path, index=False)