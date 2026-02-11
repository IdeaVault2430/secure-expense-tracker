from auth import auth_menu
from expense import (
    add_expense,
    view_expenses,
    search_expenses,
    edit_expense,
    delete_expense
)

from reports import (
    monthly_summary,
    category_summary,
    export_monthly,
    category_pie_chart,
    daily_bar_chart
)

from session import (
    start_reminder_thread,
    IdleTimer,
    countdown_exit,
    send_desktop_notification
)

from config import IDLE_TIMEOUT_MIN


# -----------------------
# Main Menu Loop
# -----------------------
def run_app(username):

    print(f"\n👋 Welcome, {username}")

    reminder_stop = start_reminder_thread()
    idle = IdleTimer(IDLE_TIMEOUT_MIN)

    while True:

        # idle check before menu
        if idle.expired():
            reminder_stop.set()
            countdown_exit()
            break

        print("""
======== 💼 Secure Expense Tracker ========

1 Add Expense
2 View Expenses
3 Search
4 Edit
5 Delete

6 Monthly Summary
7 Category Summary
8 Export Monthly CSV

9 Category Pie Chart
10 Daily Bar Chart

11 Send Test Notification

0 Logout
""")

        choice = input("Choice: ").strip()

        # idle check after input wait
        if idle.expired():
            reminder_stop.set()
            countdown_exit()
            break
        
        idle.reset()

        if choice == "1":
            add_expense(username)

        elif choice == "2":
            view_expenses(username)

        elif choice == "3":
            search_expenses(username)

        elif choice == "4":
            edit_expense(username)

        elif choice == "5":
            delete_expense(username)

        elif choice == "6":
            monthly_summary(username)

        elif choice == "7":
            category_summary(username)

        elif choice == "8":
            export_monthly(username)

        elif choice == "9":
            category_pie_chart(username)

        elif choice == "10":
            daily_bar_chart(username)

        elif choice == "11":
            send_desktop_notification(
                "Expense Tracker",
                "Manual test notification"
            )

        elif choice == "0":
            reminder_stop.set()
            print("Logged out")
            break

        else:
            print("Invalid choice")


# -----------------------
# Entry Point
# -----------------------
def main():

    print("\n🔐 Secure Expense Tracker\n")

    user = auth_menu()

    if not user:
        print("Goodbye")
        return

    run_app(user)


if __name__ == "__main__":
    main()