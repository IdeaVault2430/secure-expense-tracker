import os

# -----------------------
# Project Paths
# -----------------------
BASE_DIR = os.path.dirname(__file__)
DATA_DIR = os.path.join(BASE_DIR, "data")
USERS_FILE = os.path.join(DATA_DIR, "users.csv")

# auto create data folder
os.makedirs(DATA_DIR, exist_ok=True)

# -----------------------
# Expense File Columns
# -----------------------
EXPENSE_COLUMNS = [
    "Date",
    "Amount",
    "Category",
    "Description"
]

# -----------------------
# Budget Settings
# -----------------------
MONTHLY_BUDGET_LIMIT = 10000

BUDGET_THRESHOLDS = [50, 75, 100]

# -----------------------
# Session Settings
# -----------------------
SESSION_REMINDER_MIN = 30
IDLE_TIMEOUT_MIN = 10
EXIT_COUNTDOWN_SEC = 10

# -----------------------
# Notification Settings
# -----------------------
ENABLE_DESKTOP_NOTIFY = True