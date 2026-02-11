import pandas as pd
from datetime import datetime
from tabulate import tabulate
import matplotlib.pyplot as plt

from storage import load_user_data
from config import MONTHLY_BUDGET_LIMIT, BUDGET_THRESHOLDS


# -----------------------
# Monthly Filter
# -----------------------
def _current_month_df(username):
    df = load_user_data(username)

    if df.empty:
        return df

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])

    m = datetime.now().strftime("%Y-%m")
    return df[df["Date"].dt.strftime("%Y-%m") == m]


# -----------------------
# Monthly Summary
# -----------------------
def monthly_summary(username):
    df = _current_month_df(username)

    if df.empty:
        print("No expenses this month")
        return

    total = df["Amount"].sum()
    avg = df["Amount"].mean()
    max_row = df.loc[df["Amount"].idxmax()]

    print("\n📅 Monthly Summary")
    print("Total:", total)
    print("Average:", round(avg, 2))
    print("Largest:", max_row["Amount"], "-", max_row["Category"])

    _budget_alert(total)


# -----------------------
# Budget Alerts
# -----------------------
def _budget_alert(total):
    pct = (total / MONTHLY_BUDGET_LIMIT) * 100

    for t in BUDGET_THRESHOLDS:
        if pct >= t:
            print(f"⚠ Budget usage crossed {t}%")
            

# -----------------------
# Category Summary
# -----------------------
def category_summary(username):
    df = _current_month_df(username)

    if df.empty:
        print("No category data")
        return

    grp = df.groupby("Category")["Amount"].sum().reset_index()

    print("\n📊 Category Breakdown")
    print(tabulate(grp, headers="keys", tablefmt="pretty"))


# -----------------------
# Export Monthly CSV
# -----------------------
def export_monthly(username):
    df = _current_month_df(username)

    if df.empty:
        print("Nothing to export")
        return

    name = f"{username}_monthly_report.csv"
    df.to_csv(name, index=False)

    print("✅ Exported:", name)

# -----------------------
# Category Pie Chart
# -----------------------
def category_pie_chart(username):
    df = _current_month_df(username)

    if df.empty:
        print("No data for chart")
        return

    grp = df.groupby("Category")["Amount"].sum()

    plt.figure()
    grp.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category Spending Share")
    plt.ylabel("")
    plt.show()


# -----------------------
# Daily Bar Chart
# -----------------------
def daily_bar_chart(username):
    df = _current_month_df(username)

    if df.empty:
        print("No data for chart")
        return

    daily = df.groupby("Date")["Amount"].sum()

    plt.figure()
    daily.plot(kind="bar")
    plt.title("Daily Spending")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.show()