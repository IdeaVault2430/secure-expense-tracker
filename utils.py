import hashlib
from datetime import datetime

# -----------------------
# Hashing
# -----------------------
def hash_text(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


# -----------------------
# Date Helper
# -----------------------
def today_str():
    return datetime.now().strftime("%Y-%m-%d")


# -----------------------
# Safe Float Input
# -----------------------
def safe_float_input(prompt):
    try:
        return float(input(prompt))
    except:
        return None


# -----------------------
# Safe Int Input
# -----------------------
def safe_int_input(prompt):
    try:
        return int(input(prompt))
    except:
        return None


# -----------------------
# Beep Alarm
# -----------------------
import winsound
import time

def beep(times=3):
    for _ in range(times):
        try:
            winsound.Beep(1000, 300)  # freq, duration(ms)
        except:
            print('\a')
        time.sleep(0.1)