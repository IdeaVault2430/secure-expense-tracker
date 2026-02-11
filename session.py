import threading
import time
from config import SESSION_REMINDER_MIN
from utils import beep
from config import EXIT_COUNTDOWN_SEC
from plyer import notification


# -----------------------
# Reminder Thread
# -----------------------
def _reminder_loop(stop_event):
    while not stop_event.is_set():
        time.sleep(SESSION_REMINDER_MIN * 60)

        if not stop_event.is_set():
            print("\n⏰ Reminder: Log your expenses!\n")


# -----------------------
# Start Reminder Thread
# -----------------------
def start_reminder_thread():
    stop_event = threading.Event()

    t = threading.Thread(
        target=_reminder_loop,
        args=(stop_event,),
        daemon=True
    )

    t.start()
    return stop_event

# -----------------------
# Idle Timer Class
# -----------------------
class IdleTimer:

    def __init__(self, timeout_min):
        self.timeout_sec = timeout_min * 60
        self.last_activity = time.time()

    def reset(self):
        self.last_activity = time.time()

    def expired(self):
        return (time.time() - self.last_activity) > self.timeout_sec

# -----------------------
# Countdown Exit
# -----------------------
def countdown_exit():
    print("\n⚠ Idle timeout reached")
    print("Session closing soon...\n")

    for i in range(EXIT_COUNTDOWN_SEC, 0, -1):
        print(f"Closing in {i} sec...")
        beep(1)
        time.sleep(1)

    print("\n👋 Session terminated")

# -----------------------
# Desktop Notification
# -----------------------
def send_desktop_notification(title, message):
    try:
        notification.notify(
            title=title,
            message=message,
            timeout=8
        )
    except:
        print("⚠ Notification failed (not supported on this system)")