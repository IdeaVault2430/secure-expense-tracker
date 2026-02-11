import pandas as pd
from tabulate import tabulate

from storage import load_user_data, save_user_data
from utils import today_str


# -----------------------
# Add Expense
# -----------------------
def add_expense(username):
    try:
        amount = float(input("Amount: "))
        if amount <= 0:
            print("❌ Amount must be positive")
            return

        category = input("Category: ").title()
        desc = input("Description: ")

        df = load_user_data(username)

        new_row = pd.DataFrame(
            [[today_str(), amount, category, desc]],
            columns=df.columns
        )

        df = pd.concat([df, new_row], ignore_index=True)
        save_user_data(username, df)

        print("✅ Expense added")

    except:
        print("❌ Invalid input")


# -----------------------
# View Expenses
# -----------------------
def view_expenses(username):
    df = load_user_data(username)

    if df.empty:
        print("No expenses yet")
        return

    print(tabulate(df.reset_index(), headers="keys", tablefmt="pretty"))


# -----------------------
# Search
# -----------------------
def search_expenses(username):
    df = load_user_data(username)

    key = input("Keyword: ").lower()

    res = df[
        df["Category"].str.lower().str.contains(key, na=False) |
        df["Description"].str.lower().str.contains(key, na=False)
    ]

    if res.empty:
        print("No matches")
    else:
        print(tabulate(res.reset_index(), headers="keys", tablefmt="pretty"))


# -----------------------
# Delete
# -----------------------
def delete_expense(username):
    df = load_user_data(username)

    if df.empty:
        print("Nothing to delete")
        return

    print(tabulate(df.reset_index(), headers="keys", tablefmt="pretty"))

    try:
        idx = int(input("Row index to delete: "))

        if idx not in df.index:
            print("Invalid index")
            return

        df = df.drop(idx)
        save_user_data(username, df)
        print("✅ Deleted")

    except:
        print("Invalid input")


# -----------------------
# Edit
# -----------------------
def edit_expense(username):
    df = load_user_data(username)

    if df.empty:
        print("Nothing to edit")
        return

    print(tabulate(df.reset_index(), headers="keys", tablefmt="pretty"))

    try:
        idx = int(input("Row index to edit: "))
        if idx not in df.index:
            print("Invalid index")
            return

        amt = input("New amount (blank skip): ")
        cat = input("New category: ")
        desc = input("New description: ")

        if amt:
            df.at[idx, "Amount"] = float(amt)
        if cat:
            df.at[idx, "Category"] = cat.title()
        if desc:
            df.at[idx, "Description"] = desc

        save_user_data(username, df)
        print("✅ Updated")

    except:
        print("Invalid input")