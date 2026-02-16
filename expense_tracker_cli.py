import json
import os
import getpass
from datetime import datetime

USER_FILE = "users.json"
EXPENSE_FILE = "expenses.json"


# -----------------------------
# Utility Functions
# -----------------------------

def load_data(file):
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return {}

def save_data(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)

def print_header(title):
    print("\n" + "="*60)
    print(f"💰 {title}")
    print("="*60)


# -----------------------------
# Authentication System
# -----------------------------

def register():
    users = load_data(USER_FILE)

    print_header("USER REGISTRATION")

    username = input("Create Username: ")

    if username in users:
        print("❌ Username already exists!")
        return

    password = getpass.getpass("Create Password: ")

    users[username] = {
        "password": password,
        "created_at": str(datetime.now())
    }

    save_data(USER_FILE, users)
    print("✅ Registration successful!")


def login():
    users = load_data(USER_FILE)

    print_header("USER LOGIN")

    username = input("Username: ")
    password = getpass.getpass("Password: ")

    if username in users and users[username]["password"] == password:
        print("✅ Login successful!")
        return username
    else:
        print("❌ Invalid credentials!")
        return None


# -----------------------------
# Expense Management
# -----------------------------

def add_expense(current_user):
    expenses = load_data(EXPENSE_FILE)

    if current_user not in expenses:
        expenses[current_user] = []

    try:
        amount = float(input("Enter Expense Amount: "))
    except:
        print("❌ Invalid amount!")
        return

    category = input("Enter Category: ")
    description = input("Enter Description: ")
    date = input("Enter Date (YYYY-MM-DD) or press Enter for today: ")

    if not date:
        date = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "amount": amount,
        "category": category,
        "description": description,
        "date": date
    }

    expenses[current_user].append(expense)
    save_data(EXPENSE_FILE, expenses)

    print("✅ Expense added successfully!")


def view_expenses(current_user):
    expenses = load_data(EXPENSE_FILE)

    if current_user not in expenses or not expenses[current_user]:
        print("No expenses recorded.")
        return

    print("\n📄 Your Expenses:")
    for i, expense in enumerate(expenses[current_user], 1):
        print(f"{i}. ₹{expense['amount']} | {expense['category']} | {expense['date']} | {expense['description']}")


def monthly_total(current_user):
    expenses = load_data(EXPENSE_FILE)

    if current_user not in expenses:
        print("No expenses available.")
        return

    month = input("Enter month (YYYY-MM): ")
    total = 0

    for expense in expenses[current_user]:
        if expense["date"].startswith(month):
            total += expense["amount"]

    print(f"📊 Total Expenses for {month}: ₹{total:.2f}")


def category_summary(current_user):
    expenses = load_data(EXPENSE_FILE)

    if current_user not in expenses:
        print("No expenses available.")
        return

    summary = {}

    for expense in expenses[current_user]:
        category = expense["category"]
        summary[category] = summary.get(category, 0) + expense["amount"]

    print("\n📊 Category-wise Summary:")
    for category, total in summary.items():
        print(f"{category}: ₹{total:.2f}")


# -----------------------------
# User Menu
# -----------------------------

def user_menu(username):
    while True:
        print_header(f"EXPENSE TRACKER - Logged in as {username}")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Total")
        print("4. Category Summary")
        print("5. Logout")

        choice = input("\nChoose option: ")

        if choice == "1":
            add_expense(username)
        elif choice == "2":
            view_expenses(username)
        elif choice == "3":
            monthly_total(username)
        elif choice == "4":
            category_summary(username)
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice!")

        input("\nPress Enter to continue...")


# -----------------------------
# Main Menu
# -----------------------------

def main():
    while True:
        print_header("WELCOME TO SMART EXPENSE TRACKER")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user:
                user_menu(user)
        elif choice == "3":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()